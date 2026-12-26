---
name: mdlc-stage-07-step-07
description: Execute Stage 07 Execution 7 — Assess temporal stability whenever a valid time field exists per spec/stages/07-feature-and-target-eda.md
---

## Spec authority

Source: `spec/stages/07-feature-and-target-eda.md`, section `**7. Assess temporal stability whenever a valid time field exists.** Use appropriate fixed or rolling time windows. Compare distributions, variance, coverage, missingness, prevalence and feature–target relationships over time. Examine seasonality, abrupt shifts, drift and transient predictive effects. A stable input distribution does not imply stable conditional target relationships. Investigate different observation/prediction horizons and feature–target lags with strict time correctness. Flag unstable features; do not automatically discard them. If no valid temporal field exists, document that this assessment is unavailable.` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

**7. Assess temporal stability whenever a valid time field exists.** Use appropriate fixed or rolling time windows. Compare distributions, variance, coverage, missingness, prevalence and feature–target relationships over time. Examine seasonality, abrupt shifts, drift and transient predictive effects. A stable input distribution does not imply stable conditional target relationships. Investigate different observation/prediction horizons and feature–target lags with strict time correctness. Flag unstable features; do not automatically discard them. If no valid temporal field exists, document that this assessment is unavailable.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 7 --step mdlc-stage-07-step-07 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 7 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 7 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 7 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
