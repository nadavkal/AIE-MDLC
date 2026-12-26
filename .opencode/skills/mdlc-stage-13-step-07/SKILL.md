---
name: mdlc-stage-13-step-07
description: Execute Stage 13 §13.7 — Incident prioritization and escalation per spec/stages/13-production-monitoring-observability-and-diagnosis.md
---

## Spec authority

Source: `spec/stages/13-production-monitoring-observability-and-diagnosis.md`, section `## 13.7 Incident prioritization and escalation` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## 13.7 Incident prioritization and escalation

Group correlated anomalies into a meaningful incident rather than flooding owners with disconnected alerts. Distinguish informational changes, actionable degradation and critical incidents. Severity depends on business impact and time to harm, not just statistical significance.

- Associate incidents with affected model versions, populations, monitoring signals, diagnosis, impact, urgency, accountable owners, response deadlines and runbooks. Escalate to appropriate owners when necessary.

- Use agreed operational response mechanisms for immediate safety or service issues, with human authority and audit records for production changes. Recommending rollback or fallback is not the same as autonomously deploying a change.

- Initiate stage 14 for confirmed material concept drift, other actionable issues, or justified improvement opportunities. Coordinate incidents so multiple alerts do not create contradictory work; pass the complete evidence and uncertainty.

- Keep open incidents tracked until an owner verifies resolution or accepts explicitly documented residual risk. Distinguish unresolved from recovered conditions.

- Output: prioritized incident record, evidence, escalation and recommended action or reason to take no action.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 13 --step mdlc-stage-13-step-07 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 13 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 13 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 13 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
