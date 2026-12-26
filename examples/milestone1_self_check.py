"""Milestone 1 self-check for AIE-MDLC.

Synthetic smoke test only. All data, budgets, thresholds and metrics below are
example values for this self-check, NOT specification thresholds.

Run from the repository root:
    python3 examples/milestone1_self_check.py
"""

from __future__ import annotations

import csv
import hashlib
import json
import random
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from mdlc import core, store, tracking  # noqa: E402

SEED = 20261225
N_TRAIN, N_VALIDATION, N_TEST = 300, 120, 120
STAGES = range(1, 12)
HUMAN = "human:milestone-owner"


def _make_rows(rng: random.Random, split: str, count: int) -> list[dict]:
    rows = []
    for i in range(count):
        tenure = rng.randint(1, 72)
        usage = round(rng.uniform(0.0, 60.0), 2)
        tickets = rng.randint(0, 8)
        # Synthetic latent propensity; fixed seed, clearly labeled synthetic.
        latent = -0.08 * (usage - 25.0) + 0.45 * (tickets - 2.0) + 0.01 * (tenure - 24.0) + rng.gauss(0.0, 0.4)
        rows.append(
            {
                "split": split,
                "customer_id": f"{split}_{i:04d}",
                "tenure_months": tenure,
                "monthly_usage_hours": usage,
                "support_tickets": tickets,
                "churn": int(latent > 0.7),
            }
        )
    return rows


def _write_csv(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(
            fh,
            fieldnames=["customer_id", "tenure_months", "monthly_usage_hours", "support_tickets", "churn"],
        )
        writer.writeheader()
        for row in rows:
            writer.writerow({k: row[k] for k in writer.fieldnames})


def _read_csv(path: Path) -> list[dict]:
    with path.open(newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        return [
            {
                "customer_id": row["customer_id"],
                "tenure_months": int(row["tenure_months"]),
                "monthly_usage_hours": float(row["monthly_usage_hours"]),
                "support_tickets": int(row["support_tickets"]),
                "churn": int(row["churn"]),
            }
            for row in reader
        ]


def _score(row: dict) -> float:
    # Fixed transparent linear score; example-only weights, not spec thresholds.
    return -0.08 * row["monthly_usage_hours"] + 0.45 * row["support_tickets"] + 0.01 * row["tenure_months"]


def _accuracy(rows: list[dict], threshold: float) -> float:
    correct = sum(int(_score(row) > threshold) == row["churn"] for row in rows)
    return correct / len(rows)


def _fit_threshold(train_rows: list[dict]) -> float:
    scores = sorted(_score(row) for row in train_rows)
    candidates = [scores[0] - 1.0, scores[-1] + 1.0]
    candidates.extend((scores[i] + scores[i + 1]) / 2.0 for i in range(len(scores) - 1))
    best_threshold = candidates[0]
    best_acc = -1.0
    for threshold in candidates:
        acc = _accuracy(train_rows, threshold)
        if acc > best_acc:
            best_acc = acc
            best_threshold = threshold
    return best_threshold


def _cli(*args: str) -> str:
    proc = subprocess.run(
        [sys.executable, "-m", "mdlc", *args],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=True,
    )
    return proc.stdout


def _expect_error(fn, expected: str) -> None:
    try:
        fn()
    except core.MdlcError as exc:
        assert expected in str(exc), f"expected error containing {expected!r}, got {exc}"
        return
    raise AssertionError(f"expected MdlcError containing {expected!r}")


def main() -> None:
    with tempfile.TemporaryDirectory(prefix="mdlc-milestone1-") as tmp:
        project = Path(tmp) / "project"
        project.mkdir()
        print("NOTE: synthetic churn-like data, fixed seed, example-only parameters (not spec thresholds).")

        rng = random.Random(SEED)
        train_rows = _make_rows(rng, "train", N_TRAIN)
        validation_rows = _make_rows(rng, "validation", N_VALIDATION)
        test_rows = _make_rows(rng, "test", N_TEST)
        data_dir = project / "data"
        train_csv = data_dir / "train.csv"
        validation_csv = data_dir / "validation.csv"
        test_csv = data_dir / "protected_test.csv"
        _write_csv(train_csv, train_rows)
        _write_csv(validation_csv, validation_rows)
        _write_csv(test_csv, test_rows)
        test_sha_before = hashlib.sha256(test_csv.read_bytes()).hexdigest()

        budgets = [f"--budget={stage}=1.0" for stage in STAGES]
        init_out = json.loads(
            _cli("init", "--project", str(project), "--name", "milestone1-synthetic-churn", *budgets)
        )
        assert Path(init_out["state_db"]).is_file()
        print(f"PASS init persisted: {init_out['state_db']}")

        # Decision and hypothesis ledgers.
        core.add_decision(
            project,
            "D-001",
            1,
            "Optimize retention intervention targeting, not churn prediction alone (synthetic example).",
            "approved",
            HUMAN,
            "synthetic business framing; example only",
        )
        core.add_decision(
            project,
            "D-002",
            5,
            "Use a transparent fixed linear score baseline for the synthetic smoke test.",
            "proposed",
            None,
            "example-only baseline",
        )
        core.add_hypothesis(
            project,
            "H-001",
            4,
            "In synthetic data, lower usage and more support tickets associate with higher churn.",
            "synthetic generator structure; example only",
            "open",
        )
        core.add_hypothesis(
            project,
            "H-002",
            10,
            "A fixed threshold score baseline generalizes from train to validation split.",
            "validation accuracy recorded during self-check",
            "supported",
        )

        # Testset isolation preconditions.
        _expect_error(
            lambda: core.start_run(project, 5, "peek", "agent:stage05-producer", uses_testset=True),
            "only Stage 11",
        )
        _expect_error(
            lambda: core.designate_testset(project, "too-late", str(test_csv), 12, "frozen"),
            "before Stage 11",
        )

        # Fit baseline on training split only; no test data touched here.
        threshold = _fit_threshold(train_rows)
        train_accuracy = _accuracy(train_rows, threshold)
        validation_accuracy = _accuracy(validation_rows, threshold)
        print(
            f"PASS baseline fit on train only: threshold={threshold:.4f} "
            f"train_accuracy={train_accuracy:.3f} validation_accuracy={validation_accuracy:.3f}"
        )

        test_accuracy = None
        test_run_id = None
        for stage in STAGES:
            actor = f"agent:stage{stage:02d}-producer"
            if stage == 11:
                core.designate_testset(
                    project,
                    "protected-churn-test",
                    str(test_csv),
                    11,
                    "frozen; no tuning; single independent evaluation only",
                )
                _expect_error(
                    lambda: core.start_run(
                        project, 11, "premature-test", "agent:stage11-evaluator", uses_testset=True
                    ),
                    "testset_exposure",
                )
                # Explicit human testset exposure approval.
                core.approve(
                    project,
                    "testset_exposure",
                    "approved",
                    HUMAN,
                    "v1",
                    "single independent evaluation on frozen protected test CSV",
                    "no tuning on test data; apply train-fitted baseline once",
                )
            run = core.start_run(
                project,
                stage,
                f"stage-{stage:02d}-execute",
                actor,
                budget_limit=0.2,
                env="local-synthetic",
                inputs={"synthetic": True, "seed": SEED, "stage": stage},
            )
            core.finish_run(
                project,
                run["id"],
                "completed",
                cost=0.2,
                outputs={"stage": stage, "artifact": f"stage-{stage:02d}-evidence"},
            )
            if stage == 11:
                test_run = core.start_run(
                    project,
                    11,
                    "protected-independent-evaluation",
                    "agent:stage11-evaluator",
                    budget_limit=0.1,
                    env="local-synthetic",
                    inputs={"testset": "protected-churn-test", "threshold": threshold},
                    uses_testset=True,
                )
                test_accuracy = _accuracy(_read_csv(test_csv), threshold)
                core.finish_run(
                    project,
                    test_run["id"],
                    "completed",
                    cost=0.1,
                    outputs={"protected_test_accuracy": test_accuracy, "tuned_on_test": False},
                )
                test_run_id = test_run["id"]
                print(
                    f"PASS protected test evaluation: run={test_run_id} "
                    f"accuracy={test_accuracy:.3f} (no tuning on test data)"
                )
            artifact_id = f"stage-{stage:02d}-evidence"
            core.register_artifact(
                project,
                artifact_id,
                stage,
                f"data/synthetic-stage-{stage:02d}.json",
                {"synthetic": True, "stage": stage},
            )
            request = core.request_review(
                project,
                stage,
                {"stage": stage, "artifact": artifact_id, "synthetic": True, "kit": "milestone1"},
                run["id"],
            )
            assert request["status"] == "pending"
            assert not core.gate_check(project, stage)["ok"]
            # No agent self-approval/review: producer or agent: identity rejected.
            _expect_error(
                lambda: core.record_review(
                    project, stage, actor, "pass", "scope", "inputs", "checks"
                ),
                "reviewer",
            )
            _expect_error(
                lambda: core.record_review(
                    project, stage, "agent:reviewer", "pass", "scope", "inputs", "checks"
                ),
                "reviewer",
            )
            reviewer = f"reviewer:milestone-stage-{stage:02d}"
            core.record_review(
                project,
                stage,
                reviewer,
                "pass",
                f"stage {stage} evidence scope",
                f"stage {stage} artifact and run records",
                f"stage {stage} checklist and synthetic bounds",
                notes=(
                    "Simulated distinct reviewer identity for local self-check; "
                    "real runtime child-session isolation is NOT validated here."
                ),
                run_id=run["id"],
            )
            check = core.gate_check(project, stage)
            assert check["ok"], check["reasons"]
            completed = core.complete_gate(project, stage)
            assert completed["status"] == "passed"
        print("PASS stages 1..11 gates passed with simulated independent reviewer:session identities")
        print("NOTE: real runtime child-session isolation is not validated by this self-check.")

        # Persistence across a fresh process via CLI.
        cli_status = json.loads(_cli("status", "--project", str(project), "--json"))
        assert cli_status["project"]["name"] == "milestone1-synthetic-churn"
        via_cli = {s["stage"]: s for s in cli_status["stages"]}
        assert all(via_cli[s]["status"] == "passed" for s in STAGES)
        assert len(cli_status["reviews"]) == 11
        assert len(cli_status["artifacts"]) == 11
        assert len(cli_status["testsets"]) == 1
        assert len(cli_status["decisions"]) == 2
        assert len(cli_status["hypotheses"]) == 2
        assert cli_status["running_runs"] == []
        approvals = {(a["gate"], a["decision"]) for a in cli_status["approvals"]}
        assert ("testset_exposure", "approved") in approvals
        conn = store.connect(project)
        try:
            state = {r["stage"]: r["status"] for r in store.rows(conn, "SELECT stage, status FROM stage_state")}
            assert all(state[s] == "passed" for s in STAGES)
            versions = store.rows(conn, "SELECT artifact_id, version FROM artifact_versions ORDER BY artifact_id")
            assert len(versions) == 11
            review_rows = store.rows(conn, "SELECT reviewer, outcome FROM reviews")
            assert all(r["outcome"] == "pass" and r["reviewer"].startswith("reviewer:") for r in review_rows)
        finally:
            conn.close()
        test_sha_after = hashlib.sha256(test_csv.read_bytes()).hexdigest()
        assert test_sha_after == test_sha_before, "protected test CSV was modified"
        print(
            f"PASS persisted state confirmed via CLI: stages=11 reviews=11 artifacts=11 "
            f"testsets=1 decisions=2 hypotheses=2 running=0 test_csv_unchanged=True"
        )
        print(
            f"PASS protected test isolation: stage-5 access rejected, no-exposure rejected, "
            f"human testset_exposure approval gated single run {test_run_id}, test_accuracy={test_accuracy:.3f}"
        )

        # Local tracking / registry and champion promotion requiring human approval.
        report_path = project / "artifacts" / "milestone1_eval_report.json"
        report_path.parent.mkdir(parents=True, exist_ok=True)
        report_path.write_text(
            json.dumps(
                {
                    "synthetic": True,
                    "example_only": True,
                    "seed": SEED,
                    "threshold": threshold,
                    "train_accuracy": train_accuracy,
                    "validation_accuracy": validation_accuracy,
                    "protected_test_accuracy": test_accuracy,
                    "tuned_on_test": False,
                    "runtime_child_session_isolation_validated": False,
                },
                indent=2,
                sort_keys=True,
            ),
            encoding="utf-8",
        )
        logged = tracking.log_run(
            project,
            "milestone1-synthetic-churn",
            "fixed-threshold-baseline",
            params={
                "seed": SEED,
                "model": "fixed-linear-threshold",
                "weights": {"monthly_usage_hours": -0.08, "support_tickets": 0.45, "tenure_months": 0.01},
                "threshold": threshold,
                "n_train": N_TRAIN,
                "n_validation": N_VALIDATION,
                "n_test": N_TEST,
            },
            metrics={
                "train_accuracy": train_accuracy,
                "validation_accuracy": validation_accuracy,
                "protected_test_accuracy": test_accuracy,
            },
            artifacts=[str(report_path)],
        )
        assert logged["backend"] in {"local-json", "mlflow"}
        registered = tracking.register_model(
            project, "synthetic-churn-baseline", logged["run_id"], "milestone1 synthetic candidate"
        )
        assert registered["version"] == 1
        _expect_error(
            lambda: tracking.promote(project, "synthetic-churn-baseline", 1, "champion"),
            "human_approval_required",
        )
        core.approve(
            project,
            "stage12_release",
            "approved",
            HUMAN,
            "1",
            "champion alias promotion for synthetic milestone 1 candidate only",
            "synthetic demo only; not a production release; production needs Stage 12 controlled deployment, safeguards and fallback",
        )
        promoted = tracking.promote(project, "synthetic-churn-baseline", 1, "champion")
        assert promoted["alias"] == "champion"
        shown = tracking.show(project)
        model_versions = shown["registry"]["models"]["synthetic-churn-baseline"]
        assert model_versions[0]["aliases"] == ["champion"]
        assert len(shown["runs"]) == 1
        assert shown["runs"][0]["run_id"] == logged["run_id"]
        mlflow_dir = store.db_path(project).parent / "mlflow"
        if logged["backend"] == "local-json":
            assert (mlflow_dir / "runs.json").is_file()
            assert (mlflow_dir / "registry.json").is_file()
        else:
            assert (mlflow_dir / "mlruns").is_dir()
        print(
            f"PASS local tracking/registry: backend={logged['backend']} run_id={logged['run_id']} "
            f"model=synthetic-churn-baseline version=1 alias=champion "
            f"store={mlflow_dir} champion_requires_human_approval=True"
        )
        print(
            "PASS milestone1 self-check complete: synthetic only; parameters are example-only, "
            "not specification thresholds; no tuning on protected test data."
        )
    print("ALL MILESTONE 1 SELF-CHECK ASSERTIONS PASSED")


if __name__ == "__main__":
    main()
