---
name: mdlc-stage-10-step-05
description: Execute Stage 10 Execution 5 — Use cached preprocessing for fast experimentation per spec/stages/10-model-exploration-training-and-optimization.md
---

## Spec authority

Source: `spec/stages/10-model-exploration-training-and-optimization.md`, section `**5. Use cached preprocessing for fast experimentation.** Fit the preprocessing configuration once per development training fold, transform corresponding validation data with that fitted state, and cache the resulting representations. Reuse cached matrices across compatible estimator families, model architectures and model-only hyperparameter trials. Recompute whenever dataset version, split, training population, relevant feature dependencies, supervised transformer training procedure, preprocessing parameters, representation or fitted state changes. Stateless deterministic work can be reused across folds when genuinely independent of evaluation data. Never globally fit learned scalers, encoders, vocabularies or selectors before cross-validation. A changed feature subset can reuse projected columns only when it does not alter learned or joint transforms; otherwise generate a new cache entry.` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

**5. Use cached preprocessing for fast experimentation.** Fit the preprocessing configuration once per development training fold, transform corresponding validation data with that fitted state, and cache the resulting representations. Reuse cached matrices across compatible estimator families, model architectures and model-only hyperparameter trials. Recompute whenever dataset version, split, training population, relevant feature dependencies, supervised transformer training procedure, preprocessing parameters, representation or fitted state changes. Stateless deterministic work can be reused across folds when genuinely independent of evaluation data. Never globally fit learned scalers, encoders, vocabularies or selectors before cross-validation. A changed feature subset can reuse projected columns only when it does not alter learned or joint transforms; otherwise generate a new cache entry.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 10 --step mdlc-stage-10-step-05 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 10 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 10 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 10 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
