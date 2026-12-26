---
name: mdlc-stage-13-step-04
description: Execute Stage 13 §13.4 — Monitoring implementation and verification per spec/stages/13-production-monitoring-observability-and-diagnosis.md
---

## Spec authority

Source: `spec/stages/13-production-monitoring-observability-and-diagnosis.md`, section `## 13.4 Monitoring implementation and verification` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## 13.4 Monitoring implementation and verification

Implement continuous or scheduled measurement using the telemetry foundation from stage 12. Where new instrumentation is needed, verify proposed production changes and obtain the appropriate human authorization before modification.

- Collect reliable records of inputs, features, predictions, model and pipeline versions, decision/action information, time, segments and labels/outcomes as appropriate. Link measurements and outcomes without unnecessary sensitive data retention; preserve lineage sufficient for diagnosis where permitted.

- Implement deterministic statistical computations for high-frequency monitoring and anomaly detection. Invoke an intelligent reasoning agent when a meaningful anomaly, correlation or scheduled review warrants investigation. This avoids expensive agent calls every minute while retaining contextual interpretation.

- Establish dashboards, history, alerting, alert grouping, ownership, runbooks and reporting. Ensure measurements and explanations are reproducible and comparable across model or pipeline changes.

- Independently verify data extraction, aggregation, metric formulas, denominators, timing, labels, handling of missingness, threshold logic and alert delivery. Use representative scenarios, including faults and deliberately missing telemetry.

- Monitor the monitor: instrument heartbeat, expected arrivals, freshness and completeness; expose failed or stale calculations and missing data. A failed monitoring pipeline must never imply healthy production.

- Output: operational, independently verified monitoring system and calculation/diagnostic records, with documented limitations and cost controls.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 13 --step mdlc-stage-13-step-04 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 13 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 13 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 13 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
