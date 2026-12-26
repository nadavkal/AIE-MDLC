---
name: mdlc-stage-14-step-08
description: Execute Stage 14 §14.8 — Lifecycle reintegration, closure and learning per spec/stages/14-production-maintenance-and-controlled-improvement.md
---

## Spec authority

Source: `spec/stages/14-production-maintenance-and-controlled-improvement.md`, section `## 14.8 Lifecycle reintegration, closure and learning` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## 14.8 Lifecycle reintegration, closure and learning

Return approved interventions to the relevant production implementation or stage 12 deployment and acceptance process, proportionate to the scope of change. A model replacement must undergo controlled production deployment and handoff to continuous stage 13 monitoring.

- Preserve deployment and candidate identity, runbooks, monitoring baseline versions and changed expectations. Verify that stage 13 can distinguish old and new versions; compare post-release observations against the plan.

- Confirm that the original problem or opportunity has been appropriately resolved, remains under observation or is explicitly unresolved with an owner. Review incidents and emergency responses after the fact; collect lessons.

- Record results including rejected candidates, reasons for no change, requests for data, intervention decisions, outcomes and lessons that improve future experimentation and monitoring.

- Stage 14 repeats when justified by evidence or proactive schedule. It does not create an obligation to deploy a model at every trigger.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 14 --step mdlc-stage-14-step-08 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 14 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 14 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 14 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
