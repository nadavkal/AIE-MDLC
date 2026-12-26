"""Gate, budget, review, artifact and protected-test enforcement.

Runtime state is authoritative for recorded identifiers and gate state.
Session isolation itself must be enforced by the host runtime; see docs/USAGE.md.
"""

from __future__ import annotations

import hashlib
import json
import os
import sqlite3
import uuid
from pathlib import Path

from . import store

REVIEW_OUTCOMES = {"pass", "changes_requested", "blocked"}
RUN_STATUSES = {
    "completed",
    "repeat",
    "return_upstream",
    "awaiting_information",
    "awaiting_human",
    "blocked",
    "infeasible",
    "failed",
}
HUMAN_GATES = {
    "stage12_release",
    "stage14_decision",
    "stage15_withdrawal",
    "stage15_decommission",
    "testset_exposure",
    "definition_change",
    "budget_exception",
}
RELEASE_GATES = {
    "stage12_release",
    "stage15_withdrawal",
    "stage15_decommission",
    "testset_exposure",
}


class MdlcError(Exception):
    pass


def _stage(stage: int) -> int:
    if stage not in store.STAGES:
        raise MdlcError(f"invalid stage: {stage}")
    return stage


def _connect(project: Path) -> sqlite3.Connection:
    return store.connect(project)


def _json(value) -> str:
    return json.dumps(value if value is not None else {}, sort_keys=True)


def _resolve(project: Path, path: str | Path) -> Path:
    p = Path(path).expanduser()
    return Path(os.path.abspath(p if p.is_absolute() else Path(project) / p))


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _protected_paths(conn) -> list[Path]:
    return [_resolve(Path("."), row["path"]) for row in conn.execute("SELECT path FROM testsets")]


def _transitive_dependents(conn, artifact_id: str) -> set[str]:
    seen: set[str] = set()
    frontier = [artifact_id]
    while frontier:
        current = frontier.pop()
        for row in conn.execute(
            "SELECT artifact_id FROM artifact_deps WHERE depends_on = ?", (current,)
        ):
            dep = row["artifact_id"]
            if dep != artifact_id and dep not in seen:
                seen.add(dep)
                frontier.append(dep)
    return seen


def _latest_review(conn, stage: int):
    row = conn.execute(
        "SELECT * FROM reviews WHERE stage = ? ORDER BY id DESC LIMIT 1", (stage,)
    ).fetchone()
    return dict(row) if row else None


def _latest_stage_artifact_ts(conn, stage: int):
    row = conn.execute(
        "SELECT MAX(created_at) AS ts FROM artifact_versions WHERE stage = ?", (stage,)
    ).fetchone()
    return row["ts"] if row else None


def _budget(conn, stage: int):
    row = conn.execute("SELECT * FROM budgets WHERE stage = ?", (stage,)).fetchone()
    return dict(row) if row else {"stage": stage, "limit_amount": None, "spent": 0}


def start_run(
    project: Path,
    stage: int,
    step: str,
    actor: str,
    budget_limit: float = 0.0,
    env: str | None = None,
    inputs=None,
    uses_testset: bool = False,
) -> dict:
    stage = _stage(stage)
    if not step.strip():
        raise MdlcError("step is required")
    if not actor.strip() or actor.startswith("human:"):
        raise MdlcError("run actor must be a producing agent identity, not a human approver")
    if budget_limit < 0:
        raise MdlcError("budget limit must be >= 0")
    conn = _connect(project)
    try:
        if uses_testset:
            if stage != 11:
                raise MdlcError("protected_testset: only Stage 11 may access the protected test set")
            testset = conn.execute("SELECT name FROM testsets LIMIT 1").fetchone()
            if not testset:
                raise MdlcError("protected_testset: no protected test set has been designated")
            approval = conn.execute(
                """SELECT * FROM approvals WHERE gate = 'testset_exposure'
                   AND decision = 'approved' ORDER BY id DESC LIMIT 1"""
            ).fetchone()
            if not approval:
                raise MdlcError(
                    "protected_testset: human-approved testset_exposure gate required before access"
                )
            verify_testset(project, conn, testset["name"])
        elif stage != 11:
            protected = set()
            for row in conn.execute("SELECT path FROM testsets"):
                p = Path(row["path"])
                protected.add(str(p))
                try:
                    protected.add(str(p.relative_to(_resolve(project, "."))))
                except ValueError:
                    pass
            blob = json.dumps(inputs or {}, default=str)
            if any(p in blob for p in protected):
                raise MdlcError("protected_testset: run inputs reference the protected test set outside Stage 11")
        b = _budget(conn, stage)
        if b["limit_amount"] is not None and b["spent"] + budget_limit > b["limit_amount"] + 1e-9:
            raise MdlcError(
                f"budget_exceeded: stage {stage} spent={b['spent']} "
                f"requested={budget_limit} limit={b['limit_amount']}"
            )
        run_id = "run_" + uuid.uuid4().hex[:12]
        ts = store.now()
        conn.execute(
            """INSERT INTO runs (id, stage, step, actor, status, budget_limit, code_rev,
               env, inputs, created_at) VALUES (?, ?, ?, ?, 'running', ?, ?, ?, ?, ?)""",
            (run_id, stage, step, actor, budget_limit, _git_rev(project), env, _json(inputs), ts),
        )
        store.event(conn, actor, "run_started", json.dumps({"run": run_id, "stage": stage, "step": step}))
        conn.commit()
        return {
            "id": run_id,
            "stage": stage,
            "step": step,
            "status": "running",
            "budget_limit": budget_limit,
        }
    finally:
        conn.close()


def _git_rev(project: Path) -> str | None:
    import subprocess

    try:
        out = subprocess.run(
            ["git", "rev-parse", "--short", "HEAD"],
            cwd=project,
            capture_output=True,
            text=True,
            timeout=3,
        )
        return out.stdout.strip() or None
    except Exception:
        return None


def finish_run(
    project: Path, run_id: str, status: str, cost: float = 0.0, outputs=None, next_action: str | None = None
) -> dict:
    if status not in RUN_STATUSES:
        raise MdlcError(f"invalid run status: {status}; allowed: {sorted(RUN_STATUSES)}")
    if cost < 0:
        raise MdlcError("cost must be >= 0")
    conn = _connect(project)
    try:
        run = conn.execute("SELECT * FROM runs WHERE id = ?", (run_id,)).fetchone()
        if not run:
            raise MdlcError(f"unknown run: {run_id}")
        if run["status"] != "running":
            raise MdlcError(f"run {run_id} is not running (status={run['status']})")
        if cost > run["budget_limit"] + 1e-9:
            raise MdlcError(f"budget_exceeded: cost={cost} exceeds run limit={run['budget_limit']}")
        b = _budget(conn, run["stage"])
        if b["limit_amount"] is not None and b["spent"] + cost > b["limit_amount"] + 1e-9:
            raise MdlcError(
                f"budget_exceeded: stage {run['stage']} spent={b['spent']} cost={cost} "
                f"limit={b['limit_amount']}"
            )
        ts = store.now()
        conn.execute(
            "UPDATE runs SET status = ?, cost = ?, outputs = ?, next_action = ?, finished_at = ? WHERE id = ?",
            (status, cost, _json(outputs), next_action, ts, run_id),
        )
        conn.execute("UPDATE budgets SET spent = spent + ? WHERE stage = ?", (cost, run["stage"]))
        store.event(conn, run["actor"], "run_finished", json.dumps({"run": run_id, "status": status, "cost": cost}))
        conn.commit()
        return {"id": run_id, "status": status, "cost": cost}
    finally:
        conn.close()


def running_runs(project: Path) -> list[dict]:
    conn = _connect(project)
    try:
        return store.rows(conn, "SELECT * FROM runs WHERE status = 'running' ORDER BY created_at")
    finally:
        conn.close()


def resume_note(project: Path, run_id: str, actor: str, note: str) -> dict:
    """Record that external state was checked before continuing/retrying an interrupted run."""
    if not note.strip():
        raise MdlcError("resume note must state how external jobs/side effects were verified")
    conn = _connect(project)
    try:
        run = conn.execute("SELECT * FROM runs WHERE id = ?", (run_id,)).fetchone()
        if not run:
            raise MdlcError(f"unknown run: {run_id}")
        store.event(conn, actor, "resume_checked", json.dumps({"run": run_id, "note": note}))
        conn.commit()
        return {"id": run_id, "status": run["status"], "verified": note}
    finally:
        conn.close()


def set_budget(project: Path, stage: int, limit: float) -> dict:
    stage = _stage(stage)
    if limit < 0:
        raise MdlcError("budget limit must be >= 0")
    conn = _connect(project)
    try:
        b = _budget(conn, stage)
        if limit < b["spent"]:
            raise MdlcError(f"budget limit {limit} below already-spent {b['spent']}")
        conn.execute("UPDATE budgets SET limit_amount = ? WHERE stage = ?", (limit, stage))
        store.event(conn, "human:config", "budget_set", json.dumps({"stage": stage, "limit": limit}))
        conn.commit()
        return {"stage": stage, "limit_amount": limit, "spent": b["spent"]}
    finally:
        conn.close()


def register_artifact(
    project: Path,
    artifact_id: str,
    stage: int,
    path: str | None = None,
    meta=None,
    update: bool = False,
    depends_on: list[str] | None = None,
) -> dict:
    stage = _stage(stage)
    if not artifact_id.strip():
        raise MdlcError("artifact id is required")
    conn = _connect(project)
    try:
        if path:
            resolved = _resolve(project, path)
            if resolved in _protected_paths(conn):
                raise MdlcError(
                    "protected_testset: artifacts may not copy or point at the protected test set"
                )
        existing = conn.execute("SELECT * FROM artifacts WHERE id = ?", (artifact_id,)).fetchone()
        ts = store.now()
        if update:
            if not existing:
                raise MdlcError(f"unknown artifact: {artifact_id}")
            if existing["stage"] != stage:
                raise MdlcError(f"artifact {artifact_id} belongs to stage {existing['stage']}, not {stage}")
            version = existing["version"] + 1
            art_stage = existing["stage"]
            conn.execute(
                "UPDATE artifacts SET version = ?, state = 'valid', updated_at = ? WHERE id = ?",
                (version, ts, artifact_id),
            )
            stale_ids = _transitive_dependents(conn, artifact_id)
            stale_ids |= {
                r["id"]
                for r in conn.execute(
                    "SELECT id FROM artifacts WHERE stage > ? AND state = 'valid'", (art_stage,)
                )
                if r["id"] != artifact_id
            }
            for sid in stale_ids:
                conn.execute("UPDATE artifacts SET state = 'stale', updated_at = ? WHERE id = ?", (ts, sid))
            stale = len(stale_ids)
        else:
            if existing:
                raise MdlcError(f"artifact exists: {artifact_id}; use artifact update to version it")
            version = 1
            art_stage = stage
            stale = 0
            conn.execute(
                "INSERT INTO artifacts (id, stage, version, state, updated_at) VALUES (?, ?, 1, 'valid', ?)",
                (artifact_id, stage, ts),
            )
        if depends_on is not None:
            for dep in depends_on:
                if not conn.execute("SELECT 1 FROM artifacts WHERE id = ?", (dep,)).fetchone():
                    raise MdlcError(f"unknown dependency artifact: {dep}")
                conn.execute(
                    "INSERT OR IGNORE INTO artifact_deps (artifact_id, depends_on) VALUES (?, ?)",
                    (artifact_id, dep),
                )
        conn.execute(
            "INSERT INTO artifact_versions (artifact_id, version, stage, state, created_at) VALUES (?, ?, ?, 'valid', ?)",
            (artifact_id, version, art_stage, ts),
        )
        store.event(
            conn,
            "agent:producer",
            "artifact_updated" if update else "artifact_registered",
            json.dumps({"id": artifact_id, "version": version, "stage": art_stage, "path": path, "meta": meta or {}}),
        )
        conn.commit()
        return {"id": artifact_id, "version": version, "stage": art_stage, "state": "valid", "stale_marked": stale}
    finally:
        conn.close()


def request_review(project: Path, stage: int, kit, run_id: str | None = None) -> dict:
    stage = _stage(stage)
    if not kit:
        raise MdlcError("review kit is required")
    conn = _connect(project)
    try:
        cur = conn.execute(
            "INSERT INTO review_requests (stage, run_id, kit, status, created_at) VALUES (?, ?, ?, 'pending', ?)",
            (stage, run_id, _json(kit), store.now()),
        )
        store.event(conn, "agent:manager", "review_requested", json.dumps({"stage": stage, "request": cur.lastrowid}))
        conn.commit()
        return {"request": cur.lastrowid, "stage": stage, "status": "pending"}
    finally:
        conn.close()


def record_review(
    project: Path,
    stage: int,
    reviewer: str,
    outcome: str,
    scope: str,
    inputs: str,
    checks: str,
    notes: str | None = None,
    run_id: str | None = None,
) -> dict:
    stage = _stage(stage)
    if outcome not in REVIEW_OUTCOMES:
        raise MdlcError(f"invalid review outcome: {outcome}; allowed: {sorted(REVIEW_OUTCOMES)}")
    if not reviewer.startswith("reviewer:"):
        raise MdlcError("reviewer identity must be a separate session id prefixed 'reviewer:'")
    if not scope.strip() or not inputs.strip() or not checks.strip():
        raise MdlcError("review scope, inputs and checks are required")
    conn = _connect(project)
    try:
        producers = {
            r["actor"]
            for r in conn.execute("SELECT DISTINCT actor FROM runs WHERE stage = ?", (stage,))
        }
        if reviewer in producers or reviewer.startswith("agent:"):
            raise MdlcError("independent_review: reviewer session must differ from the producer")
        cur = conn.execute(
            """INSERT INTO reviews (stage, run_id, reviewer, scope, inputs, checks, outcome, notes, created_at)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (stage, run_id, reviewer, scope, inputs, checks, outcome, notes, store.now()),
        )
        conn.execute(
            "UPDATE review_requests SET status = ? WHERE stage = ? AND status = 'pending'",
            (outcome, stage),
        )
        store.event(conn, reviewer, "review_recorded", json.dumps({"stage": stage, "outcome": outcome}))
        conn.commit()
        return {"review_id": cur.lastrowid, "stage": stage, "reviewer": reviewer, "outcome": outcome}
    finally:
        conn.close()


def approve(
    project: Path,
    gate: str,
    decision: str,
    actor: str,
    version: str | None = None,
    scope: str | None = None,
    conditions: str | None = None,
) -> dict:
    if gate not in HUMAN_GATES:
        raise MdlcError(f"unknown approval gate: {gate}")
    if decision not in {"approved", "rejected"}:
        raise MdlcError("decision must be 'approved' or 'rejected'")
    if not actor.startswith("human:") or len(actor) <= len("human:"):
        raise MdlcError("human_approval_required: actor must be an identified human owner 'human:<name>'")
    if not scope or not scope.strip():
        raise MdlcError("approval scope is required")
    if gate in RELEASE_GATES and not (version and version.strip()):
        raise MdlcError(f"approval for {gate} requires the specific artifact/model version")
    if gate in RELEASE_GATES and decision == "approved" and not (conditions and conditions.strip()):
        raise MdlcError(
            f"approval for {gate} requires conditions recording release mode, safeguards and fallback"
        )
    conn = _connect(project)
    try:
        if gate == "stage15_decommission" and decision == "approved":
            first = conn.execute(
                """SELECT actor FROM approvals WHERE gate = 'stage15_withdrawal'
                   AND decision = 'approved' ORDER BY id DESC LIMIT 1"""
            ).fetchone()
            if not first:
                raise MdlcError("stage15_decommission requires prior approved stage15_withdrawal")
            if first["actor"] == actor:
                raise MdlcError("stage15_decommission requires a second, distinct human authority")
        cur = conn.execute(
            """INSERT INTO approvals (gate, decision, actor, version, scope, conditions, created_at)
               VALUES (?, ?, ?, ?, ?, ?, ?)""",
            (gate, decision, actor, version, scope, conditions, store.now()),
        )
        store.event(conn, actor, "human_approval", json.dumps({"gate": gate, "decision": decision, "version": version}))
        conn.commit()
        return {"approval_id": cur.lastrowid, "gate": gate, "decision": decision, "actor": actor}
    finally:
        conn.close()


def designate_testset(project: Path, name: str, path: str, stage: int, policy: str) -> dict:
    if not name.strip() or not path.strip() or not policy.strip():
        raise MdlcError("testset name, path and policy are required")
    if stage > 11:
        raise MdlcError("protected test set must be designated before Stage 11")
    resolved = _resolve(project, path)
    if not resolved.is_file():
        raise MdlcError(f"protected test set file not found: {resolved}")
    digest = _sha256(resolved)
    conn = _connect(project)
    try:
        conn.execute(
            "INSERT OR REPLACE INTO testsets (name, path, stage, policy, sha256, created_at) VALUES (?, ?, ?, ?, ?, ?)",
            (name, str(resolved), stage, policy, digest, store.now()),
        )
        store.event(
            conn,
            "agent:producer",
            "testset_designated",
            json.dumps({"name": name, "path": str(resolved), "stage": stage, "sha256": digest}),
        )
        conn.commit()
        return {"name": name, "path": str(resolved), "stage": stage, "policy": policy, "sha256": digest}
    finally:
        conn.close()


def verify_testset(project: Path, conn=None, name: str | None = None) -> dict:
    own = conn is None
    if own:
        conn = _connect(project)
    try:
        if name:
            rows = store.rows(conn, "SELECT * FROM testsets WHERE name = ?", (name,))
        else:
            rows = store.rows(conn, "SELECT * FROM testsets ORDER BY name")
        if not rows:
            raise MdlcError("protected_testset: no protected test set has been designated")
        checked = []
        for row in rows:
            path = Path(row["path"])
            if not path.is_file():
                raise MdlcError(f"protected_testset: protected file missing: {path}")
            actual = _sha256(path)
            if row["sha256"] and actual != row["sha256"]:
                raise MdlcError(
                    f"protected_testset: hash changed for {row['name']} (expected {row['sha256']}, got {actual}); quarantine and re-protocol"
                )
            checked.append({"name": row["name"], "path": str(path), "sha256": actual, "ok": True})
        return {"testsets": checked, "ok": True}
    finally:
        if own:
            conn.close()


def protected_paths(project: Path) -> list[str]:
    conn = _connect(project)
    try:
        return [str(p) for p in _protected_paths(conn)]
    finally:
        conn.close()


def add_decision(project: Path, decision_id: str, stage: int, text: str, status: str, owner: str | None, evidence: str | None) -> dict:
    stage = _stage(stage)
    if status not in {"proposed", "approved", "rejected", "superseded", "unresolved"}:
        raise MdlcError("invalid decision status")
    if status == "approved" and not (owner and owner.startswith("human:")):
        raise MdlcError("approved business decisions require a human owner identifier")
    if not text.strip():
        raise MdlcError("decision text required")
    conn = _connect(project)
    try:
        conn.execute(
            """INSERT INTO decisions (id, stage, text, status, owner, evidence, updated_at)
               VALUES (?, ?, ?, ?, ?, ?, ?)
               ON CONFLICT(id) DO UPDATE SET stage=excluded.stage, text=excluded.text,
               status=excluded.status, owner=excluded.owner, evidence=excluded.evidence,
               updated_at=excluded.updated_at""",
            (decision_id, stage, text, status, owner, evidence, store.now()),
        )
        conn.commit()
        return {"id": decision_id, "status": status}
    finally:
        conn.close()


def add_hypothesis(project: Path, hyp_id: str, stage: int, text: str, evidence: str | None, status: str = "open") -> dict:
    stage = _stage(stage)
    if not text.strip():
        raise MdlcError("hypothesis text required")
    conn = _connect(project)
    try:
        conn.execute(
            """INSERT INTO hypotheses (id, stage, text, status, evidence, updated_at)
               VALUES (?, ?, ?, ?, ?, ?)
               ON CONFLICT(id) DO UPDATE SET text=excluded.text, status=excluded.status,
               evidence=excluded.evidence, updated_at=excluded.updated_at""",
            (hyp_id, stage, text, status, evidence, store.now()),
        )
        conn.commit()
        return {"id": hyp_id, "stage": stage, "status": status}
    finally:
        conn.close()


def gate_check(project: Path, stage: int) -> dict:
    stage = _stage(stage)
    conn = _connect(project)
    try:
        reasons: list[str] = []
        if stage > 1:
            prev = conn.execute("SELECT status FROM stage_state WHERE stage = ?", (stage - 1,)).fetchone()
            if not prev or prev["status"] != "passed":
                reasons.append(f"prerequisite: stage {stage - 1} gate not passed")
        review = _latest_review(conn, stage)
        if not review:
            reasons.append("review: no independent review recorded")
        elif review["outcome"] != "pass":
            reasons.append(f"review: latest outcome is {review['outcome']}")
        else:
            latest_art = _latest_stage_artifact_ts(conn, stage)
            if latest_art and latest_art > review["created_at"]:
                reasons.append("review: stage artifacts changed after the latest passing review")
        stale = conn.execute(
            "SELECT id FROM artifacts WHERE stage = ? AND state = 'stale'", (stage,)
        ).fetchall()
        if stale:
            reasons.append("stale: artifacts require revalidation: " + ", ".join(r["id"] for r in stale))
        b = _budget(conn, stage)
        if b["limit_amount"] is not None and b["spent"] > b["limit_amount"] + 1e-9:
            reasons.append("budget: spent exceeds configured limit")
        if stage == 11:
            if not conn.execute("SELECT 1 FROM testsets LIMIT 1").fetchone():
                reasons.append("protected_testset: no protected test set designated")
            else:
                try:
                    verify_testset(project, conn)
                except MdlcError as exc:
                    reasons.append(str(exc))
            latest_test = conn.execute(
                "SELECT MAX(created_at) AS ts FROM testsets"
            ).fetchone()["ts"]
            if latest_test and review and latest_test > review["created_at"]:
                reasons.append("protected_testset: test-set boundary changed after passing review")
        if stage == 12:
            a = conn.execute(
                "SELECT * FROM approvals WHERE gate = 'stage12_release' ORDER BY id DESC LIMIT 1"
            ).fetchone()
            if not a or a["decision"] != "approved":
                reasons.append("approval: human-approved stage12_release record required")
        if stage == 14:
            d = conn.execute(
                "SELECT * FROM approvals WHERE gate = 'stage14_decision' ORDER BY id DESC LIMIT 1"
            ).fetchone()
            if not d:
                reasons.append("approval: recorded human stage14_decision required")
        if stage == 15:
            w = conn.execute(
                "SELECT * FROM approvals WHERE gate = 'stage15_withdrawal' ORDER BY id DESC LIMIT 1"
            ).fetchone()
            d = conn.execute(
                "SELECT * FROM approvals WHERE gate = 'stage15_decommission' ORDER BY id DESC LIMIT 1"
            ).fetchone()
            if not w or w["decision"] != "approved":
                reasons.append("approval: human-approved stage15_withdrawal required")
            if not d or d["decision"] != "approved":
                reasons.append("approval: human-approved stage15_decommission required")
            if w and d:
                if w["actor"] == d["actor"]:
                    reasons.append("approval: withdrawal and decommission need distinct human authorities")
                if w["id"] > d["id"]:
                    reasons.append("approval: withdrawal must be approved before decommission")
        return {"stage": stage, "ok": not reasons, "reasons": reasons}
    finally:
        conn.close()


def complete_gate(project: Path, stage: int) -> dict:
    stage = _stage(stage)
    check = gate_check(project, stage)
    if not check["ok"]:
        raise MdlcError("gate_blocked: " + "; ".join(check["reasons"]))
    conn = _connect(project)
    try:
        conn.execute(
            "UPDATE stage_state SET status = 'passed', updated_at = ? WHERE stage = ?",
            (store.now(), stage),
        )
        store.event(conn, "agent:orchestrator", "gate_passed", json.dumps({"stage": stage}))
        conn.commit()
        return {"stage": stage, "status": "passed"}
    finally:
        conn.close()


def status(project: Path) -> dict:
    conn = _connect(project)
    try:
        proj = dict(conn.execute("SELECT * FROM project WHERE id = 1").fetchone())
        stages = []
        for s in store.STAGES:
            st = dict(conn.execute("SELECT * FROM stage_state WHERE stage = ?", (s,)).fetchone())
            review = _latest_review(conn, s)
            b = _budget(conn, s)
            stages.append(
                {
                    "stage": s,
                    "status": st["status"],
                    "latest_review": review["outcome"] if review else None,
                    "budget_limit": b["limit_amount"],
                    "spent": b["spent"],
                }
            )
        return {
            "project": proj,
            "stages": stages,
            "running_runs": store.rows(conn, "SELECT id, stage, step, actor, budget_limit, created_at FROM runs WHERE status = 'running'"),
            "artifacts": store.rows(
                conn,
                """SELECT a.id, a.stage, a.version, a.state, a.updated_at,
                   (SELECT group_concat(depends_on, ',') FROM artifact_deps d WHERE d.artifact_id = a.id) AS depends_on
                   FROM artifacts a ORDER BY a.stage, a.id""",
            ),
            "reviews": store.rows(conn, "SELECT id, stage, reviewer, outcome, created_at FROM reviews ORDER BY id"),
            "approvals": store.rows(conn, "SELECT id, gate, decision, actor, version, scope, conditions, created_at FROM approvals ORDER BY id"),
            "testsets": store.rows(conn, "SELECT name, path, stage, policy, created_at FROM testsets"),
            "decisions": store.rows(conn, "SELECT id, stage, text, status, owner, updated_at FROM decisions ORDER BY id"),
            "hypotheses": store.rows(conn, "SELECT id, stage, text, status, updated_at FROM hypotheses ORDER BY id"),
        }
    finally:
        conn.close()
