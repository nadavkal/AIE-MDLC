---
name: mdlc-stage-13-step-08
description: Execute Stage 13 §13.8 — Continuous improvement of monitoring per spec/stages/13-production-monitoring-observability-and-diagnosis.md
---

## Spec authority

Source: `spec/stages/13-production-monitoring-observability-and-diagnosis.md`, section `## 13.8 Continuous improvement of monitoring` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## 13.8 Continuous improvement of monitoring

Learn from missed incidents, false alarms, actual interventions, changes in the business case and feedback from investigation owners.

- Improve signal relevance, coverage, label integrity checks, baseline definitions, threshold logic, segmentation, cadence, statistical confidence, diagnostic splits, alert grouping and response runbooks.

- Verify changed calculations and monitor behavior; preserve versioning and evidence. Evaluate monitoring cost and usefulness; remove or demote non-actionable primary alerts rather than collect metrics indiscriminately.

- Do not silently weaken mandatory business guardrails, adjust away a genuine degradation or change production behavior. Escalate material policy or implementation changes for verification and appropriate human authorization.

- Output: versioned monitoring improvements, revised diagnostic paths, lessons and independently verified changes where required.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 13 --step mdlc-stage-13-step-08 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 13 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 13 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 13 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
