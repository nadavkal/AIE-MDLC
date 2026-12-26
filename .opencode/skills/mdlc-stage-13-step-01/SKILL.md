---
name: mdlc-stage-13-step-01
description: Execute Stage 13 §13.1 — Business-driven monitoring design per spec/stages/13-production-monitoring-observability-and-diagnosis.md
---

## Spec authority

Source: `spec/stages/13-production-monitoring-observability-and-diagnosis.md`, section `## 13.1 Business-driven monitoring design` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## 13.1 Business-driven monitoring design

Begin with the business case, not a predefined monitoring interval or a fixed dashboard. Determine the decisions being made, decision volume and timing, value, cost of false positives and negatives, severity of failure, business criticality and the latest point at which intervention can still help.

- Define the maximum tolerable delay between a meaningful failure, its detection and its resolution or mitigation. Consider whether negative consequences are reversible, how quickly they accumulate, and who can respond.

- Assign monitoring frequencies independently for different signals. Some business cases require minute-level or near-real-time checks; others need hourly, daily, weekly, or event-driven measurements. Service health and feature freshness may require frequent checks while population drift may require sufficient traffic accumulated over a longer window; outcome metrics must account for label latency.

- Distinguish measurement frequency, aggregation window, alert evaluation frequency, reporting frequency and response deadline. More frequent computation does not necessarily create more reliable evidence. Ensure volume and sample size support meaningful conclusions.

- For each signal, document its business purpose, required freshness, minimum meaningful change, tolerance, relevant populations, acceptable lag, owner, response time and expected action. Remove unnecessary primary-alert metrics that have no defined diagnostic or business value.

- Determine label availability and outcome windows, coverage, delay and selection processes. Identify clearly qualified proxy signals where actual outcomes are unavailable. Do not claim a proxy proves performance or concept drift.

- Output: monitoring plan linked to decisions, harms, business objectives, expected value, monitoring cadence, intervention windows, measurement limitations and ownership.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 13 --step mdlc-stage-13-step-01 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 13 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 13 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 13 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
