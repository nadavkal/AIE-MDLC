"""Core spine checks: persistence, gates, budgets, reviews, testsets, tracking."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from mdlc import core, store, tracking


class SpineTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.project = Path(self._tmp.name)
        store.init(self.project, "spine-test")
        self.addCleanup(self._tmp.cleanup)

    def _testset_file(self, content="id,churn\n1,0\n2,1\n"):
        path = self.project / "data" / "test.csv"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content)
        return path

    def _pass_stage(self, stage: int):
        run = core.start_run(
            self.project,
            stage,
            f"stage-{stage}-step",
            f"agent:stage{stage}-producer",
            budget_limit=1.0,
        )
        core.finish_run(self.project, run["id"], "completed", cost=1.0)
        if stage == 11:
            self._testset_file()
            core.designate_testset(
                self.project, "protected-test", "data/test.csv", 11, "frozen"
            )
        if stage == 12:
            core.approve(
                self.project, "stage12_release", "approved", "human:alice",
                "v1", "stage 12 release", "canary safeguards and fallback verified",
            )
        if stage == 14:
            core.approve(
                self.project, "stage14_decision", "approved", "human:alice",
                "v1", "stage 14 candidate decision", "human reviewed candidate/no-change",
            )
        core.request_review(self.project, stage, {"stage": stage, "kit": "evidence"})
        core.record_review(
            self.project,
            stage,
            f"reviewer:stage-{stage}",
            "pass",
            f"stage {stage} scope",
            f"stage {stage} inputs",
            f"stage {stage} checks",
            notes="independent review",
        )
        core.complete_gate(self.project, stage)

    def _request_and_pass_review(self, stage: int, reviewer: str):
        core.request_review(self.project, stage, {"stage": stage, "kit": "evidence"})
        return core.record_review(
            self.project,
            stage,
            reviewer,
            "pass",
            f"stage {stage} scope",
            f"stage {stage} inputs",
            f"stage {stage} checks",
        )

    def test_init_persistence_and_state_transitions(self):
        conn = store.connect(self.project)
        try:
            self.assertEqual(conn.execute("SELECT name FROM project WHERE id = 1").fetchone()["name"], "spine-test")
            self.assertEqual(len(store.rows(conn, "SELECT * FROM stage_state")), 15)
        finally:
            conn.close()
        st = core.status(self.project)
        self.assertTrue(all(s["status"] == "pending" for s in st["stages"]))
        self.assertFalse(core.gate_check(self.project, 1)["ok"])
        self.assertFalse(core.gate_check(self.project, 2)["ok"])
        with self.assertRaises(core.MdlcError):
            core.complete_gate(self.project, 1)
        core.request_review(self.project, 1, {"kit": "stage1"})
        core.record_review(self.project, 1, "reviewer:one", "pass", "s", "i", "c")
        self.assertTrue(core.gate_check(self.project, 1)["ok"])
        self.assertEqual(core.complete_gate(self.project, 1)["status"], "passed")
        # Fresh connection sees persisted passed state; stage 2 still pending.
        st = core.status(self.project)
        by_stage = {s["stage"]: s for s in st["stages"]}
        self.assertEqual(by_stage[1]["status"], "passed")
        self.assertEqual(by_stage[2]["status"], "pending")
        self.assertEqual(by_stage[1]["latest_review"], "pass")
        self.assertEqual(len(st["reviews"]), 1)

    def test_budget_enforcement(self):
        core.set_budget(self.project, 1, 10.0)
        stuck = core.start_run(self.project, 1, "start", "agent:a", budget_limit=10.0)
        with self.assertRaises(core.MdlcError) as ctx:
            core.finish_run(self.project, stuck["id"], "completed", cost=11.0)
        self.assertIn("budget_exceeded", str(ctx.exception))
        core.finish_run(self.project, stuck["id"], "completed", cost=10.0)
        st = core.status(self.project)
        self.assertEqual({s["stage"]: s for s in st["stages"]}[1]["spent"], 10.0)
        with self.assertRaises(core.MdlcError) as ctx:
            core.start_run(self.project, 1, "more", "agent:a", budget_limit=1.0)
        self.assertIn("budget_exceeded", str(ctx.exception))
        # Budget exhaustion never waives the review gate.
        check = core.gate_check(self.project, 1)
        self.assertFalse(check["ok"])
        self.assertTrue(any("review" in r for r in check["reasons"]))
        with self.assertRaises(core.MdlcError):
            core.complete_gate(self.project, 1)

    def test_review_handoff_and_outcomes(self):
        run = core.start_run(self.project, 1, "work", "reviewer:same", budget_limit=1.0)
        core.finish_run(self.project, run["id"], "completed", cost=1.0)
        req = core.request_review(self.project, 1, {"kit": "k"})
        self.assertEqual(req["status"], "pending")
        for bad in ("hal", "agent:reviewer", "reviewer:same"):
            with self.assertRaises(core.MdlcError):
                core.record_review(self.project, 1, bad, "pass", "s", "i", "c")
        with self.assertRaises(core.MdlcError):
            core.record_review(self.project, 1, "reviewer:ok", "pass", "", "i", "c")
        core.record_review(self.project, 1, "reviewer:ok", "changes_requested", "s", "i", "c")
        self.assertFalse(core.gate_check(self.project, 1)["ok"])
        core.record_review(self.project, 1, "reviewer:ok", "blocked", "s", "i", "c")
        self.assertFalse(core.gate_check(self.project, 1)["ok"])
        with self.assertRaises(core.MdlcError):
            core.complete_gate(self.project, 1)
        second = core.request_review(self.project, 1, {"kit": "k2"})
        core.record_review(self.project, 1, "reviewer:ok", "pass", "s", "i", "c")
        self.assertTrue(core.gate_check(self.project, 1)["ok"])
        self.assertEqual(core.complete_gate(self.project, 1)["status"], "passed")
        conn = store.connect(self.project)
        try:
            row = conn.execute("SELECT status FROM review_requests WHERE id = ?", (req["request"],)).fetchone()
            self.assertEqual(row["status"], "changes_requested")
            row = conn.execute("SELECT status FROM review_requests WHERE id = ?", (second["request"],)).fetchone()
            self.assertEqual(row["status"], "pass")
            events = store.rows(conn, "SELECT action FROM events WHERE action = 'review_requested'")
            self.assertEqual(len(events), 2)
        finally:
            conn.close()

    def test_resume_from_state(self):
        run = core.start_run(self.project, 1, "fit", "agent:worker", budget_limit=2.0, env="local", inputs={"x": 1})
        running = core.running_runs(self.project)
        self.assertEqual([r["id"] for r in running], [run["id"]])
        with self.assertRaises(core.MdlcError):
            core.resume_note(self.project, run["id"], "agent:orch", "   ")
        note = core.resume_note(self.project, run["id"], "agent:orch", "checked queue: no external side effects")
        self.assertEqual(note["status"], "running")
        # Resume only records verification; it does not duplicate or finish the run.
        self.assertEqual([r["id"] for r in core.running_runs(self.project)], [run["id"]])
        conn = store.connect(self.project)
        try:
            rows = store.rows(conn, "SELECT action, detail FROM events WHERE action = 'resume_checked'")
            self.assertEqual(len(rows), 1)
            self.assertIn("checked queue", json.loads(rows[0]["detail"])["note"])
            self.assertEqual(len(store.rows(conn, "SELECT * FROM runs")), 1)
        finally:
            conn.close()
        core.finish_run(self.project, run["id"], "completed", cost=0.5)
        self.assertEqual(core.running_runs(self.project), [])

    def test_stage12_and_stage15_human_approval_gates(self):
        for stage in range(1, 12):
            self._pass_stage(stage)
        run = core.start_run(self.project, 12, "release", "agent:stage12-producer", budget_limit=1.0)
        core.finish_run(self.project, run["id"], "completed", cost=1.0)
        core.request_review(self.project, 12, {"kit": "release"})
        core.record_review(self.project, 12, "reviewer:stage12", "pass", "s", "i", "c")
        self.assertFalse(core.gate_check(self.project, 12)["ok"])
        self.assertTrue(any("stage12_release" in r for r in core.gate_check(self.project, 12)["reasons"]))
        for actor in ("agent:bot", "alice", "human:"):
            with self.assertRaises(core.MdlcError):
                core.approve(self.project, "stage12_release", "approved", actor, "v1", "s", "conds")
        with self.assertRaises(core.MdlcError):
            core.approve(self.project, "stage12_release", "approved", "human:alice", None, "s", "conds")
        with self.assertRaises(core.MdlcError):
            core.approve(self.project, "stage12_release", "approved", "human:alice", "v1", "s", None)
        with self.assertRaises(core.MdlcError):
            core.approve(self.project, "stage12_release", "approved", "human:alice", "v1", " ", "conds")
        core.approve(self.project, "stage12_release", "approved", "human:alice", "v1", "release", "canary safeguards")
        self.assertTrue(core.gate_check(self.project, 12)["ok"])
        core.complete_gate(self.project, 12)
        self._pass_stage(13)
        self._pass_stage(14)
        run = core.start_run(self.project, 15, "retire", "agent:stage15-producer", budget_limit=1.0)
        core.finish_run(self.project, run["id"], "completed", cost=1.0)
        core.request_review(self.project, 15, {"kit": "retire"})
        core.record_review(self.project, 15, "reviewer:stage15", "pass", "s", "i", "c")
        self.assertFalse(core.gate_check(self.project, 15)["ok"])
        with self.assertRaises(core.MdlcError):
            core.approve(self.project, "stage15_decommission", "approved", "human:bob", "v1", "s", "conds")
        with self.assertRaises(core.MdlcError):
            core.approve(self.project, "stage15_withdrawal", "approved", "agent:bot", "v1", "s", "conds")
        core.approve(self.project, "stage15_withdrawal", "approved", "human:alice", "v1", "withdraw", "reversible")
        with self.assertRaises(core.MdlcError) as ctx:
            core.approve(self.project, "stage15_decommission", "approved", "human:alice", "v1", "decom", "permanent")
        self.assertIn("distinct", str(ctx.exception))
        core.approve(self.project, "stage15_decommission", "approved", "human:bob", "v1", "decom", "permanent")
        self.assertTrue(core.gate_check(self.project, 15)["ok"])
        self.assertEqual(core.complete_gate(self.project, 15)["status"], "passed")
        st = core.status(self.project)
        self.assertTrue(all(s["status"] == "passed" for s in st["stages"]))
        self.assertEqual(len(st["approvals"]), 4)

    def test_stale_invalidation_preserves_history_and_blocks_downstream(self):
        core.register_artifact(self.project, "rulebook", 1, "docs/rulebook.md")
        core.register_artifact(self.project, "features", 2, "data/features.csv")
        self._pass_stage(1)
        run = core.start_run(self.project, 2, "features", "agent:stage2-producer", budget_limit=1.0)
        core.finish_run(self.project, run["id"], "completed", cost=1.0)
        self._request_and_pass_review(2, "reviewer:stage2")
        self.assertTrue(core.gate_check(self.project, 2)["ok"])
        core.register_artifact(self.project, "rulebook", 1, "docs/rulebook.md", meta={"rev": 2}, update=True)
        check = core.gate_check(self.project, 2)
        self.assertFalse(check["ok"])
        self.assertTrue(any("stale" in r for r in check["reasons"]))
        with self.assertRaises(core.MdlcError):
            core.complete_gate(self.project, 2)
        conn = store.connect(self.project)
        try:
            down = conn.execute("SELECT version, state FROM artifacts WHERE id = 'features'").fetchone()
            self.assertEqual((down["version"], down["state"]), (1, "stale"))
            hist = store.rows(conn, "SELECT version, state FROM artifact_versions WHERE artifact_id = 'rulebook' ORDER BY version")
            self.assertEqual([h["version"] for h in hist], [1, 2])
            feats_hist = store.rows(conn, "SELECT version FROM artifact_versions WHERE artifact_id = 'features' ORDER BY version")
            self.assertEqual([h["version"] for h in feats_hist], [1])
        finally:
            conn.close()
        core.register_artifact(self.project, "features", 2, "data/features.csv", update=True)
        conn = store.connect(self.project)
        try:
            row = conn.execute("SELECT version, state FROM artifacts WHERE id = 'features'").fetchone()
            self.assertEqual((row["version"], row["state"]), (2, "valid"))
            self.assertEqual(
                [r["version"] for r in store.rows(conn, "SELECT version FROM artifact_versions WHERE artifact_id = 'features' ORDER BY version")],
                [1, 2],
            )
            self.assertEqual(
                [r["version"] for r in store.rows(conn, "SELECT version FROM artifact_versions WHERE artifact_id = 'rulebook' ORDER BY version")],
                [1, 2],
            )
        finally:
            conn.close()
        # Revalidation changed the stage artifact after the old review; new review required.
        self.assertFalse(core.gate_check(self.project, 2)["ok"])
        self._request_and_pass_review(2, "reviewer:stage2-revalidate")
        self.assertTrue(core.gate_check(self.project, 2)["ok"])
        core.complete_gate(self.project, 2)

    def test_protected_testset_isolation_and_exposure(self):
        with self.assertRaises(core.MdlcError):
            core.designate_testset(self.project, "too-late", "data/t.csv", 12, "frozen")
        with self.assertRaises(core.MdlcError):
            core.start_run(self.project, 5, "peek", "agent:x", uses_testset=True)
        for stage in range(1, 11):
            self._pass_stage(stage)
        run = core.start_run(self.project, 11, "evaluate", "agent:stage11-producer", budget_limit=1.0)
        core.finish_run(self.project, run["id"], "completed", cost=1.0)
        self._request_and_pass_review(11, "reviewer:stage11")
        check = core.gate_check(self.project, 11)
        self.assertFalse(check["ok"])
        self.assertTrue(any("no protected test set" in r for r in check["reasons"]))
        with self.assertRaises(core.MdlcError):
            core.start_run(self.project, 11, "peek", "agent:x", uses_testset=True)
        self._testset_file()
        core.designate_testset(self.project, "protected-test", "data/test.csv", 11, "frozen")
        with self.assertRaises(core.MdlcError) as ctx:
            core.start_run(self.project, 11, "peek", "agent:x", uses_testset=True)
        self.assertIn("testset_exposure", str(ctx.exception))
        self.assertFalse(core.gate_check(self.project, 11)["ok"])
        core.approve(
            self.project, "testset_exposure", "approved", "human:alice",
            "v1", "single evaluation", "frozen no tuning",
        )
        # Protected file changed after designation -> access refused and gate blocked.
        self._testset_file("id,churn\n999,0\n")
        with self.assertRaises(core.MdlcError) as ctx:
            core.start_run(self.project, 11, "independent-eval", "agent:stage11-evaluator", budget_limit=1.0, uses_testset=True)
        self.assertIn("hash changed", str(ctx.exception))
        self._testset_file()
        core.designate_testset(self.project, "protected-test", "data/test.csv", 11, "frozen")
        exp = core.start_run(self.project, 11, "independent-eval", "agent:stage11-evaluator", budget_limit=1.0, uses_testset=True)
        core.finish_run(self.project, exp["id"], "completed", cost=1.0)
        self._request_and_pass_review(11, "reviewer:stage11-post-testset")
        self.assertTrue(core.gate_check(self.project, 11)["ok"])
        self.assertEqual(core.complete_gate(self.project, 11)["status"], "passed")

    def test_decision_hypothesis_ledgers_and_tracking_promotion(self):
        core.add_decision(self.project, "d1", 1, "optimize churn metric", "proposed", None, "e1")
        with self.assertRaises(core.MdlcError):
            core.add_decision(self.project, "d2", 1, "bad", "approved", "agent:bot", None)
        core.add_decision(self.project, "d2", 1, "approved rule", "approved", "human:owner", "e2")
        core.add_hypothesis(self.project, "h1", 1, "usage drop predicts churn", "eda", "open")
        core.add_hypothesis(self.project, "h1", 2, "updated", "eda2", "supported")
        st = core.status(self.project)
        self.assertEqual({d["id"]: d["status"] for d in st["decisions"]}, {"d1": "proposed", "d2": "approved"})
        self.assertEqual(st["hypotheses"][0]["status"], "supported")

        logged = tracking.log_run(
            self.project,
            "exp",
            "baseline",
            {"seed": 7},
            {"accuracy": 0.75},
            ["report.md"],
        )
        self.assertIn(logged["backend"], {"local-json", "mlflow"})
        run_id = logged["run_id"]
        with self.assertRaises(core.MdlcError):
            tracking.register_model(self.project, "m", "missing-run")
        reg = tracking.register_model(self.project, "m", run_id, "candidate")
        self.assertEqual(reg["version"], 1)
        with self.assertRaises(core.MdlcError) as ctx:
            tracking.promote(self.project, "m", 1, "champion")
        self.assertIn("human_approval_required", str(ctx.exception))
        with self.assertRaises(core.MdlcError):
            core.approve(self.project, "stage12_release", "approved", "human:alice", scope="s", conditions="c")
        with self.assertRaises(core.MdlcError):
            core.approve(self.project, "stage12_release", "approved", "human:alice", version="1", scope="s")
        core.approve(
            self.project, "stage12_release", "approved", "human:alice",
            version="1", scope="champion release", conditions="canary preferred, rollback ready",
        )
        promoted = tracking.promote(self.project, "m", 1, "champion")
        self.assertEqual(promoted["alias"], "champion")
        shown = tracking.show(self.project)
        versions = shown["registry"]["models"]["m"]
        self.assertEqual(versions[0]["aliases"], ["champion"])
        self.assertEqual(len(shown["runs"]), 1)
        self.assertTrue((Path(self.project) / ".mdlc" / "mlflow").exists())
        if logged["backend"] == "local-json":
            self.assertTrue((Path(self.project) / ".mdlc" / "mlflow" / "runs.json").exists())

    def test_dependency_graph_transitive_stale_and_path_guard(self):
        core.register_artifact(self.project, "rulebook", 1, "docs/rulebook.md")
        core.register_artifact(self.project, "definitions", 1, "docs/defs.md", depends_on=["rulebook"])
        core.register_artifact(self.project, "features", 6, "data/features.csv", depends_on=["definitions"])
        core.register_artifact(self.project, "split", 5, "data/split.json", depends_on=["definitions"])
        updated = core.register_artifact(self.project, "rulebook", 1, "docs/rulebook.md", update=True)
        self.assertEqual(updated["stale_marked"], 3)
        conn = store.connect(self.project)
        try:
            states = {
                r["id"]: r["state"]
                for r in conn.execute("SELECT id, state FROM artifacts")
            }
            deps = store.rows(conn, "SELECT artifact_id, depends_on FROM artifact_deps ORDER BY artifact_id, depends_on")
        finally:
            conn.close()
        self.assertEqual(states, {"rulebook": "valid", "definitions": "stale", "features": "stale", "split": "stale"})
        self.assertIn({"artifact_id": "features", "depends_on": "definitions"}, deps)
        # Protected test-set path cannot be registered as an artifact.
        self._testset_file()
        core.designate_testset(self.project, "protected-test", "data/test.csv", 5, "frozen")
        with self.assertRaises(core.MdlcError) as ctx:
            core.register_artifact(self.project, "leak", 5, "data/test.csv")
        self.assertIn("protected_testset", str(ctx.exception))
        # Non-Stage-11 run inputs referencing the protected path are refused.
        with self.assertRaises(core.MdlcError) as ctx:
            core.start_run(
                self.project, 5, "peek", "agent:x", inputs={"file": str(self.project / "data/test.csv")}
            )
        self.assertIn("protected_testset", str(ctx.exception))

    def test_latest_approval_and_stage14_decision_and_stage15_order(self):
        for stage in range(1, 14):
            self._pass_stage(stage)
        run = core.start_run(self.project, 14, "challenger", "agent:stage14", budget_limit=1.0)
        core.finish_run(self.project, run["id"], "completed", cost=1.0)
        core.request_review(self.project, 14, {"kit": "stage14"})
        core.record_review(self.project, 14, "reviewer:stage14", "pass", "s", "i", "c")
        check = core.gate_check(self.project, 14)
        self.assertFalse(check["ok"])
        self.assertTrue(any("stage14_decision" in r for r in check["reasons"]))
        core.approve(self.project, "stage14_decision", "rejected", "human:alice", "cand-v1", "no production change", "recorded decision")
        self.assertTrue(core.gate_check(self.project, 14)["ok"])
        core.complete_gate(self.project, 14)
        # A later human rejection of Stage 12 release blocks the gate.
        core.approve(self.project, "stage12_release", "approved", "human:alice", "v1", "release", "canary")
        core.approve(self.project, "stage12_release", "rejected", "human:alice", "v1", "release revoked", "revoked")
        check = core.gate_check(self.project, 12)
        self.assertFalse(check["ok"])
        self.assertTrue(any("stage12_release" in r for r in check["reasons"]))


if __name__ == "__main__":
    unittest.main()
