"""CLI for AIE-MDLC project state, gates, artifacts and local tracking."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

from . import core, store, tracking


def _json_arg(value: str | None):
    if value is None:
        return None
    try:
        return json.loads(value)
    except json.JSONDecodeError as exc:
        raise core.MdlcError(f"invalid JSON: {exc}")


def _project(args) -> Path:
    return Path(args.project or os.environ.get("MDLC_PROJECT", ".")).expanduser().resolve()


def _run(cmd, fn) -> None:
    try:
        result = fn()
    except core.MdlcError as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(2)
    print(json.dumps(result, indent=2, sort_keys=True) if not isinstance(result, str) else result)


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="python3 -m mdlc", description="AIE-MDLC local-first runtime")
    sub = p.add_subparsers(dest="command", required=True)

    def add(name, help_text):
        sp = sub.add_parser(name, help=help_text)
        sp.add_argument("--project", help="project directory (default MDLC_PROJECT or cwd)")
        return sp

    sp = add("init", "initialize a project-local MDLC state store")
    sp.add_argument("--name", required=True)
    sp.add_argument("--budget", action="append", default=[], metavar="STAGE=AMOUNT")

    add("status", "show stages, reviews, budgets, artifacts and approvals").add_argument("--json", action="store_true")

    sp = add("budget", "configure a stage budget")
    bsub = sp.add_subparsers(dest="budget_cmd", required=True)
    bset = bsub.add_parser("set")
    bset.add_argument("--project")
    bset.add_argument("--stage", type=int, required=True)
    bset.add_argument("--limit", type=float, required=True)

    sp = add("run", "run manifest lifecycle")
    rsub = sp.add_subparsers(dest="run_cmd", required=True)
    start = rsub.add_parser("start")
    start.add_argument("--project")
    start.add_argument("--stage", type=int, required=True)
    start.add_argument("--step", required=True)
    start.add_argument("--actor", required=True)
    start.add_argument("--budget-limit", type=float, default=0.0)
    start.add_argument("--env")
    start.add_argument("--inputs")
    start.add_argument("--uses-testset", action="store_true")
    finish = rsub.add_parser("finish")
    finish.add_argument("--project")
    finish.add_argument("--run", required=True)
    finish.add_argument("--status", required=True, choices=sorted(core.RUN_STATUSES))
    finish.add_argument("--cost", type=float, default=0.0)
    finish.add_argument("--outputs")
    finish.add_argument("--next-action")
    listing = rsub.add_parser("list")
    listing.add_argument("--project")
    resume = rsub.add_parser("resume")
    resume.add_argument("--project")
    resume.add_argument("--run", required=True)
    resume.add_argument("--actor", required=True)
    resume.add_argument("--note", required=True)

    sp = add("artifact", "versioned artifact and lineage ledger")
    asub = sp.add_subparsers(dest="artifact_cmd", required=True)
    for name in ("register", "update"):
        ap = asub.add_parser(name)
        ap.add_argument("--project")
        ap.add_argument("--id", required=True)
        ap.add_argument("--stage", type=int, required=True)
        ap.add_argument("--path")
        ap.add_argument("--meta")
        ap.add_argument("--depends-on", action="append", default=[], metavar="ARTIFACT_ID")
    alist = asub.add_parser("list")
    alist.add_argument("--project")

    sp = add("review", "independent review handoff")
    vsub = sp.add_subparsers(dest="review_cmd", required=True)
    req = vsub.add_parser("request")
    req.add_argument("--project")
    req.add_argument("--stage", type=int, required=True)
    req.add_argument("--kit", required=True)
    req.add_argument("--run")
    rec = vsub.add_parser("record")
    rec.add_argument("--project")
    rec.add_argument("--stage", type=int, required=True)
    rec.add_argument("--reviewer", required=True)
    rec.add_argument("--outcome", required=True, choices=sorted(core.REVIEW_OUTCOMES))
    rec.add_argument("--scope", required=True)
    rec.add_argument("--inputs", required=True)
    rec.add_argument("--checks", required=True)
    rec.add_argument("--notes")
    rec.add_argument("--run")

    sp = add("gate", "stage completion gate")
    gsub = sp.add_subparsers(dest="gate_cmd", required=True)
    check = gsub.add_parser("check")
    check.add_argument("--project")
    check.add_argument("--stage", type=int, required=True)
    complete = gsub.add_parser("complete")
    complete.add_argument("--project")
    complete.add_argument("--stage", type=int, required=True)

    sp = add("approve", "human authorization gate")
    sp.add_argument("--gate", required=True, choices=sorted(core.HUMAN_GATES))
    sp.add_argument("--decision", required=True, choices=["approved", "rejected"])
    sp.add_argument("--actor", required=True)
    sp.add_argument("--version")
    sp.add_argument("--scope", required=True)
    sp.add_argument("--conditions")

    sp = add("testset", "protected independent evaluation boundary")
    tsub = sp.add_subparsers(dest="testset_cmd", required=True)
    des = tsub.add_parser("designate")
    des.add_argument("--project")
    des.add_argument("--name", required=True)
    des.add_argument("--path", required=True)
    des.add_argument("--stage", type=int, required=True)
    des.add_argument("--policy", required=True)
    ver = tsub.add_parser("verify")
    ver.add_argument("--project")
    ver.add_argument("--name")

    sp = add("decision", "decision ledger")
    dsub = sp.add_subparsers(dest="decision_cmd", required=True)
    dadd = dsub.add_parser("add")
    dadd.add_argument("--project")
    dadd.add_argument("--id", required=True)
    dadd.add_argument("--stage", type=int, required=True)
    dadd.add_argument("--text", required=True)
    dadd.add_argument("--status", required=True, choices=["proposed", "approved", "rejected", "superseded", "unresolved"])
    dadd.add_argument("--owner")
    dadd.add_argument("--evidence")

    sp = add("hypothesis", "hypothesis ledger")
    hsub = sp.add_subparsers(dest="hypothesis_cmd", required=True)
    hadd = hsub.add_parser("add")
    hadd.add_argument("--project")
    hadd.add_argument("--id", required=True)
    hadd.add_argument("--stage", type=int, required=True)
    hadd.add_argument("--text", required=True)
    hadd.add_argument("--evidence")
    hadd.add_argument("--status", default="open")

    sp = add("track", "local MLflow tracking / file-backed registry")
    ksub = sp.add_subparsers(dest="track_cmd", required=True)
    log = ksub.add_parser("run")
    log.add_argument("--project")
    log.add_argument("--experiment", required=True)
    log.add_argument("--name", required=True)
    log.add_argument("--params", default="{}")
    log.add_argument("--metrics", default="{}")
    log.add_argument("--artifact", action="append", default=[])
    reg = ksub.add_parser("register")
    reg.add_argument("--project")
    reg.add_argument("--model", required=True)
    reg.add_argument("--run", required=True)
    reg.add_argument("--note", default="")
    prom = ksub.add_parser("promote")
    prom.add_argument("--project")
    prom.add_argument("--model", required=True)
    prom.add_argument("--version", type=int, required=True)
    prom.add_argument("--alias", default="champion")
    ksub.add_parser("show").add_argument("--project")

    return p


def main(argv=None) -> None:
    args = build_parser().parse_args(argv)
    cmd = args.command
    if cmd == "init":
        budgets = {}
        for item in args.budget:
            k, v = item.split("=", 1)
            budgets[int(k)] = float(v)
        _run(cmd, lambda: {"state_db": str(store.init(_project(args), args.name, budgets)), "name": args.name, "budgets": budgets})
    elif cmd == "status":
        _run(cmd, lambda: core.status(_project(args)))
    elif cmd == "budget":
        _run(cmd, lambda: core.set_budget(_project(args), args.stage, args.limit))
    elif cmd == "run":
        if args.run_cmd == "start":
            _run(cmd, lambda: core.start_run(
                _project(args), args.stage, args.step, args.actor, args.budget_limit,
                args.env, _json_arg(args.inputs), args.uses_testset,
            ))
        elif args.run_cmd == "finish":
            _run(cmd, lambda: core.finish_run(
                _project(args), args.run, args.status, args.cost, _json_arg(args.outputs), args.next_action
            ))
        elif args.run_cmd == "list":
            _run(cmd, lambda: {"running": core.running_runs(_project(args))})
        elif args.run_cmd == "resume":
            _run(cmd, lambda: core.resume_note(_project(args), args.run, args.actor, args.note))
    elif cmd == "artifact":
        if args.artifact_cmd == "list":
            conn = store.connect(_project(args))
            try:
                _run(cmd, lambda: {"artifacts": store.rows(conn, "SELECT * FROM artifacts ORDER BY stage, id")})
            finally:
                conn.close()
        else:
            _run(cmd, lambda: core.register_artifact(
                _project(args), args.id, args.stage, args.path, _json_arg(args.meta),
                args.artifact_cmd == "update", args.depends_on or None,
            ))
    elif cmd == "review":
        if args.review_cmd == "request":
            _run(cmd, lambda: core.request_review(
                _project(args), args.stage, _json_arg(args.kit), args.run
            ))
        else:
            _run(cmd, lambda: core.record_review(
                _project(args), args.stage, args.reviewer, args.outcome, args.scope,
                args.inputs, args.checks, args.notes, args.run
            ))
    elif cmd == "gate":
        if args.gate_cmd == "check":
            _run(cmd, lambda: core.gate_check(_project(args), args.stage))
        else:
            _run(cmd, lambda: core.complete_gate(_project(args), args.stage))
    elif cmd == "approve":
        _run(cmd, lambda: core.approve(
            _project(args), args.gate, args.decision, args.actor, args.version, args.scope, args.conditions
        ))
    elif cmd == "testset":
        if args.testset_cmd == "verify":
            _run(cmd, lambda: core.verify_testset(_project(args), None, args.name))
        else:
            _run(cmd, lambda: core.designate_testset(
                _project(args), args.name, args.path, args.stage, args.policy
            ))
    elif cmd == "decision":
        _run(cmd, lambda: core.add_decision(
            _project(args), args.id, args.stage, args.text, args.status, args.owner, args.evidence
        ))
    elif cmd == "hypothesis":
        _run(cmd, lambda: core.add_hypothesis(
            _project(args), args.id, args.stage, args.text, args.evidence, args.status
        ))
    elif cmd == "track":
        if args.track_cmd == "run":
            _run(cmd, lambda: tracking.log_run(
                _project(args), args.experiment, args.name, _json_arg(args.params),
                _json_arg(args.metrics), args.artifact,
            ))
        elif args.track_cmd == "register":
            _run(cmd, lambda: tracking.register_model(_project(args), args.model, args.run, args.note))
        elif args.track_cmd == "promote":
            _run(cmd, lambda: tracking.promote(_project(args), args.model, args.version, args.alias))
        else:
            _run(cmd, lambda: tracking.show(_project(args)))


if __name__ == "__main__":
    main()
