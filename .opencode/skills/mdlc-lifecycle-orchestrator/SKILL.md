---
name: mdlc-lifecycle-orchestrator
description: Manage an AIE-MDLC project lifecycle from initialization/resume through stage routing, gates, budgets, approvals, reviews and stop conditions.
---

# MDLC Lifecycle Orchestrator

Authoritative rules: `spec/contracts.md` governs shared lifecycle, scientific integrity, roles, artifacts, gates and handoffs. `spec/architecture.md` governs plugin hierarchy, runtime boundaries and local-first defaults. Stage contracts are `spec/stages/NN-*.md`; where they conflict with `spec/architecture.md`, the stage contract wins. Do not override either with assumptions. If the current project has no `spec/` directory, read these files from `~/repos/AIE-MDLC/spec/`.

This skill is the lifecycle orchestrator layer (architecture §3). It routes to stage manager skills such as `mdlc-stage-*`; it does not replace their scientific procedures or the independent reviewer.

## Runtime boundary

The orchestrator records and enforces state through the CLI, not by trusting skill text or model discretion:

- Project state: `python3 -m mdlc` (install plugin with `pip install -e <plugin-repo>` so it works inside any target project; defaults to `MDLC_PROJECT` or cwd).
- Durable state is `.mdlc/mdlc.sqlite3`; local tracking defaults to `.mdlc/mlflow/` with local-json fallback.
- Gates, budgets, approvals, protected-test access and reviewer identity checks are enforced by `mdlc` commands. Never claim a gate passed unless `gate complete` succeeded.
- Runtime session isolation and permission enforcement must be validated in the deployed runtime. A session boundary alone is not a security boundary.

## Initialize or resume

1. Confirm the project directory and applicable business context. Do not invent budgets, thresholds, models, split policies, approvers or acceptance criteria.
2. If `.mdlc/` is absent, initialize with human/project-owner supplied values:
   `python3 -m mdlc init --name <name> [--budget STAGE=AMOUNT ...]`
3. If present or resuming, inspect state:
   `python3 -m mdlc status --json`
   and `python3 -m mdlc run list`
4. Check running/interrupted runs before retrying. After verifying external jobs or side effects, record the check with
   `python3 -m mdlc run resume --run <id> --actor <actor> --note "<how external state was verified>"`.
   Never blindly repeat an external side effect; avoid duplicate actions.
5. Do not overwrite raw source data, prior evidence or previous artifact versions. Changes are versioned.

## Stage routing and conditional re-entry

1. Determine the active stage from project state and dependencies, not from a fixed waterfall assumption.
2. Route execution to the appropriate stage manager skill (`mdlc-stage-*`), supplying stage scope, approved inputs, rules, budget and acceptance criteria.
3. Re-enter earlier stages when evidence requires it: new information, definition or rulebook change, leakage or feasibility finding, failed reproduction, data gap or drift. Keep unaffected work; record rationale and re-entry path with `decision add` and/or `hypothesis add` when material.
4. Significant business-definition or rulebook changes require the relevant business owner's explicit approval; record via `approve --gate definition_change --decision ... --actor human:<name> --scope "<scope>"`. Never silently redefine the objective or relax scientific-integrity rules.
5. Repeated investigations need a rationale and stop when expected information gain is insufficient or budget is exhausted; budget exhaustion never waives a critical control or gate.
6. Record significant material decisions as `proposed`, `approved`, `rejected`, `superseded` or `unresolved` with `python3 -m mdlc decision add ...`; approved business decisions require a `human:<name>` owner.

## Runs and budgets

- Start a run with `run start --stage <N> --step <step> --actor agent:<producer> [--budget-limit <amount>] [--env <env>] [--inputs '<json>']`.
- Finish with `run finish --run <id> --status <status> --cost <amount> [--outputs '<json>'] [--next-action "<action>"]`.
- Run statuses are `completed`, `repeat`, `return_upstream`, `awaiting_information`, `awaiting_human`, `blocked`, `infeasible` or `failed`.
- Budgets are project/owner configured. Inspect before work with `status`; set with `budget set --stage <N> --limit <amount>` only within the configured approval authority. A budget exit is not a scientific pass.
- Record artifacts with `artifact register` and new versions with `artifact update`; record artifact stage, path and metadata. Updating an artifact versions it and marks later-stage artifacts stale in the current runtime. Do not erase prior results.

## Gates, stale evidence and reviews

- Before completion, run `python3 -m mdlc gate check --stage <N>` and act on every reason. Only then run `python3 -m mdlc gate complete --stage <N>`.
- A stage cannot complete without a current independent review whose outcome is `pass`, without stale artifacts unresolved, and without its prerequisite stage gate passed. A passing review is invalidated if stage artifacts change afterward; re-review or resolve explicitly.
- When an upstream definition, data version, feature, pipeline or artifact changes, inspect `status` / `artifact list` for stale downstream artifacts and route affected stages to revalidate. Preserve historical evidence; do not silently accept stale evidence as current.
- Delegate review assembly to the manager-side `mdlc-independent-review` skill. The producer writes work and evidence first; the manager starts `mdlc-reviewer` in a fresh read-only child session with a limited evidence kit. Do not supply the producer's full conversation by default. Review record must use `--reviewer reviewer:<session>` and differ from producer actors. Outcome is `pass`, `changes_requested` or `blocked`; unresolved consequential discrepancies block dependent gates.
- The independent reviewer returns the structured verdict; the orchestrator/manager records it with `python3 -m mdlc review record ...`. Do not fabricate a reviewer session id.

## Human approval enforcement

Approvals are recorded by named humans, not agents:

- `python3 -m mdlc approve --gate <gate> --decision approved|rejected --actor human:<name> --scope "<scope>" [--version <version>] [--conditions "<conditions>"]`
- Only the CLI records approval; never treat drift, review pass, automation or an agent conclusion as deployment/retirement authorization.
- `stage12_release` requires the specific version and conditions recording release mode, safeguards and fallback.
- `stage14_decision` records the explicit human decision on a challenger/intervention or a documented no-change; Stage 14 cannot pass its gate without it. Production release still requires a separate `stage12_release` approval.
- `stage15_withdrawal` and `stage15_decommission` require separate approved records from distinct human authorities; withdrawal must be approved before decommissioning.
- `testset_exposure` human approval is required before Stage 11 may access a designated protected test set. A protected test set must exist on disk and be designated before Stage 11 with `testset designate --name <name> --path <path> --stage <stage> --policy "<policy>"`; the runtime records its SHA-256 and refuses access or gate completion if the file content changes. Do not explore, tune, select features or thresholds on it; if protection fails, record the breach and define a new valid protocol.
- `definition_change` and `budget_exception` are human gates; use them when applicable. Do not invent an exception or approver.

## Completion and stop conditions

Stop and report state (do not bypass a gate) when any of these holds:

- a required human approval is missing, rejected or lacks required version/conditions;
- latest review is `changes_requested` or `blocked`, or no review exists;
- stage artifacts changed after the latest passing review, or stale artifacts remain;
- budget is exhausted or a requested cost exceeds the stage limit;
- protected test-set approval or boundary is missing;
- prerequisite stage gate is not passed;
- a critical scientific-integrity question is unresolved;
- information is missing or the problem is infeasible.

Legitimate outcomes include `awaiting_information`, `awaiting_human`, `blocked` and `infeasible`. On completion, report stage status, evidence paths, review outcomes, approvals, budget use and next permitted action from CLI state. Do not claim functionality or runtime validation that has not been verified in the deployed environment.
