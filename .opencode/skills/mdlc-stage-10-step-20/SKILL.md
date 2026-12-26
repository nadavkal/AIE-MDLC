---
name: mdlc-stage-10-step-20
description: Execute Stage 10 Execution 20 — Fit a complete stateful end-to-end pipeline for each finalist per spec/stages/10-model-exploration-training-and-optimization.md
---

## Spec authority

Source: `spec/stages/10-model-exploration-training-and-optimization.md`, section `**20. Fit a complete stateful end-to-end pipeline for each finalist.** Reconstruct an unfitted pipeline that combines the selected preprocessing and model in one training block. Fit it on the full permitted development dataset, including the same feature definitions, decoder/target transformations and model configuration. For calibration, stacking or other stages needing held-out predictions, use appropriate cross-fitted or held-out development procedures consistent with the selected recipe; do not naively train a meta-model or calibrator on in-sample base predictions. No independent test participation. A stateful pipeline has learned scaler/imputer/encoder/vocabulary/model state that must be managed as one reproducible object.` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

**20. Fit a complete stateful end-to-end pipeline for each finalist.** Reconstruct an unfitted pipeline that combines the selected preprocessing and model in one training block. Fit it on the full permitted development dataset, including the same feature definitions, decoder/target transformations and model configuration. For calibration, stacking or other stages needing held-out predictions, use appropriate cross-fitted or held-out development procedures consistent with the selected recipe; do not naively train a meta-model or calibrator on in-sample base predictions. No independent test participation. A stateful pipeline has learned scaler/imputer/encoder/vocabulary/model state that must be managed as one reproducible object.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 10 --step mdlc-stage-10-step-20 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 10 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 10 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 10 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
