---
name: mdlc-stage-04-step-06
description: Execute Stage 04 Phase 6 — Hidden subpopulations, behavioral patterns and temporal stability per spec/stages/04-adaptive-raw-data-eda.md
---

## Spec authority

Source: `spec/stages/04-adaptive-raw-data-eda.md`, section `## Phase 6 — Hidden subpopulations, behavioral patterns and temporal stability` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## Phase 6 — Hidden subpopulations, behavioral patterns and temporal stability

Proactively discover populations with materially different behavior, distributions, data coverage or relationships to the candidate target rather than restricting analysis to predefined cohorts. Examine predefined business populations and evidence-driven segments, including rare cases, different channels/devices, purchase cycles, customer types and data-collection regimes where relevant. Distinguish a plausible separate scientific problem from noise or an arbitrary segmentation. Identify whether separate modeling approaches, revised definitions or tailored data acquisition might be useful; treat as hypotheses pending validation.

Investigate stability across chronological periods, seasons, business conditions, operational changes, data sources and populations. Examine distribution shift, prevalence, missingness, data collection changes, drift or breakpoints. Check whether patterns remain meaningful when conditions change or whether they arise only from a specific cohort or time slice. Quantify coverage and uncertainty; account for time dependence, repeated entities and confounding context. Identify representative versus unreliable or noncomparable periods, but recommend rather than execute exclusions. In churn, a seasonal clothing customer and a long-cycle hardware customer may have different target interpretations; Stage 4 evidence can motivate revisiting Stage 1 decomposition and definitions.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 4 --step mdlc-stage-04-step-06 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 4 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 4 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 4 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
