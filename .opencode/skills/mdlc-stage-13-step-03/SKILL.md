---
name: mdlc-stage-13-step-03
description: Execute Stage 13 §13.3 — Baseline and threshold establishment per spec/stages/13-production-monitoring-observability-and-diagnosis.md
---

## Spec authority

Source: `spec/stages/13-production-monitoring-observability-and-diagnosis.md`, section `## 13.3 Baseline and threshold establishment` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## 13.3 Baseline and threshold establishment

Build contextual baselines from validated historical behavior and production evidence. Establish what constitutes expected variation for this business, not a generic stationary distribution.

- Account for time of day, weekday, annual seasonality, business cycles, holidays, traffic acquisition, geography, customer, cohort, model/pipeline version and other meaningful context. Use an appropriate history length and comparator that avoids mixing non-comparable deployments or populations.

- Define thresholds based on business tolerances and statistical properties. Use absolute guardrails where needed, contextual baselines and rate-of-change rules, minimum sample sizes, uncertainty intervals or appropriate statistical tests. Apply controls for repeated tests across many signals and segments where meaningful to reduce false alarms.

- Detect sudden anomalies, persistent deviations, gradual degradation and slow trends. Compare short and long windows, absolute counts and rates, rather than relying on one comparison.

- Define segmentation and minimum support to distinguish hidden degradation from noise. Aggregate improvement must not conceal critical subgroup deterioration.

- Treat baseline updates as governed changes. Do not let a slow degradation become accepted as the new normal without investigation. Preserve baseline versions and justify changes; keep agreed absolute guardrails intact unless explicitly revised.

- When data or validated history is insufficient, record uncertainty and select provisional controls. A missing baseline or insufficient sample is a limitation, not proof of normal operation.

- Output: contextual baseline definitions, threshold and significance rationale, sample and window rules, versioned guardrails and exception/uncertainty handling.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 13 --step mdlc-stage-13-step-03 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 13 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 13 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 13 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
