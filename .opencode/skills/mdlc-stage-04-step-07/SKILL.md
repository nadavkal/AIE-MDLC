---
name: mdlc-stage-04-step-07
description: Execute Stage 04 Phase 7 — Data quality, anomaly, bias and leakage investigations per spec/stages/04-adaptive-raw-data-eda.md
---

## Spec authority

Source: `spec/stages/04-adaptive-raw-data-eda.md`, section `## Phase 7 — Data quality, anomaly, bias and leakage investigations` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## Phase 7 — Data quality, anomaly, bias and leakage investigations

Distinguish objective errors from potentially meaningful anomalies. Objective defects can include confirmed duplicates, malformed values, invalid timestamps, incompatible units, inconsistent formats or instrumentation failure. Anomaly investigations can uncover rare but legitimate behavior, collection artifacts, system incidents, selection effects or genuinely predictive unusual activity. In fraud and cybersecurity rare or abnormal behavior may be precisely the desired signal. Do not equate outlier, rarity, missingness or non-normal distribution with a defect.

Investigate coverage gaps, missingness patterns and possible mechanisms, sample bias, survivorship or selection bias, measurement changes, population imbalance, label bias/reliability, and target/temporal/entity or train–validation contamination. Use conditional analyses to determine who or what is affected, the probable mechanism and, where possible, direction and magnitude of distortion. Compare evidence across sources and time; distinguish supported findings from speculative explanations. Record privacy or operational constraints in the rulebook and escalate deficiencies. Recommendations must explain consequences of inclusion or exclusion on coverage, scientific inference and business applicability. For structural gaps, propose repair, alternative source, additional instrumentation or label acquisition and route to Stage 3.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 4 --step mdlc-stage-04-step-07 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 4 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 4 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 4 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
