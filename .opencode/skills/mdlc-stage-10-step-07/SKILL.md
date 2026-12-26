---
name: mdlc-stage-10-step-07
description: Execute Stage 10 Execution 7 — Perform joint hyperparameter optimization per spec/stages/10-model-exploration-training-and-optimization.md
---

## Spec authority

Source: `spec/stages/10-model-exploration-training-and-optimization.md`, section `**7. Perform joint hyperparameter optimization.** Optimize combinations of candidate feature subsets, preprocessing choices, architecture, model hyperparameters, losses and training configuration. Start with inexpensive diverse trials and allocate additional resources to promising candidates. Use random search, Bayesian optimization, successive halving, early stopping or other budget-aware methods as appropriate. Model-only parameter trials reuse the same cached representation; preprocessing changes require fold-specific new entries. Keep all optimization within development evaluation. Track search spaces, dependencies, trials, resources and reasons for pruning or expanding them.` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

**7. Perform joint hyperparameter optimization.** Optimize combinations of candidate feature subsets, preprocessing choices, architecture, model hyperparameters, losses and training configuration. Start with inexpensive diverse trials and allocate additional resources to promising candidates. Use random search, Bayesian optimization, successive halving, early stopping or other budget-aware methods as appropriate. Model-only parameter trials reuse the same cached representation; preprocessing changes require fold-specific new entries. Keep all optimization within development evaluation. Track search spaces, dependencies, trials, resources and reasons for pruning or expanding them.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 10 --step mdlc-stage-10-step-07 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 10 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 10 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 10 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
