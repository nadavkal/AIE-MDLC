---
name: mdlc-stage-07-step-09
description: Execute Stage 07 Execution 9 — Apply statistical safeguards per spec/stages/07-feature-and-target-eda.md
---

## Spec authority

Source: `spec/stages/07-feature-and-target-eda.md`, section `**9. Apply statistical safeguards.** Account for repeated entities, effective sample size, uncertainty and multiple comparisons across potentially thousands of features. Quantify confidence and distinguish chance correlations from reproducible observations. Avoid using the independent test set for exploratory validation or to decide feature exclusions.` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

**9. Apply statistical safeguards.** Account for repeated entities, effective sample size, uncertainty and multiple comparisons across potentially thousands of features. Quantify confidence and distinguish chance correlations from reproducible observations. Avoid using the independent test set for exploratory validation or to decide feature exclusions.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 7 --step mdlc-stage-07-step-09 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 7 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 7 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 7 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
