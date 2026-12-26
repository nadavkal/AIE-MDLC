---
name: mdlc-stage-10-step-15
description: Execute Stage 10 Execution 15 — Optimize decisions and calibration per spec/stages/10-model-exploration-training-and-optimization.md
---

## Spec authority

Source: `spec/stages/10-model-exploration-training-and-optimization.md`, section `**15. Optimize decisions and calibration.** For tasks with probabilistic outputs, assess calibration; use appropriate development-only data or cross-fitted predictions for calibration fitting, threshold optimization and business decision policies. Where a decision depends on costs, intervention capacity or constraints, evaluate that policy separately from the training loss. Keep the independent test untouched. Do not conflate a predictive probability with causal treatment benefit.` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

**15. Optimize decisions and calibration.** For tasks with probabilistic outputs, assess calibration; use appropriate development-only data or cross-fitted predictions for calibration fitting, threshold optimization and business decision policies. Where a decision depends on costs, intervention capacity or constraints, evaluate that policy separately from the training loss. Keep the independent test untouched. Do not conflate a predictive probability with causal treatment benefit.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 10 --step mdlc-stage-10-step-15 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 10 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 10 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 10 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
