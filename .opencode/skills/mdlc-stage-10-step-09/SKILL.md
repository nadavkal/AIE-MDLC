---
name: mdlc-stage-10-step-09
description: Execute Stage 10 Execution 9 — Treat ensembling as first-class per spec/stages/10-model-exploration-training-and-optimization.md
---

## Spec authority

Source: `spec/stages/10-model-exploration-training-and-optimization.md`, section `**9. Treat ensembling as first-class.** Explore voting, averaging, validation-weighted ensembles, bagging, boosting, stacking and specialized ensembles by feature subsets, data sources, populations or targets. Use out-of-fold predictions for stacking; learn meta-models and weights exclusively within development training boundaries. For clustering, consider consensus clustering when useful. Analyze prediction correlation, error overlap and complementary strengths across subpopulations and time; individually highest-scoring models may be redundant. Compare ensembles against strongest standalone candidates, considering improvement, resilience, inference latency, memory, acquisition cost and maintenance. Prefer simpler candidates if gains are marginal.` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

**9. Treat ensembling as first-class.** Explore voting, averaging, validation-weighted ensembles, bagging, boosting, stacking and specialized ensembles by feature subsets, data sources, populations or targets. Use out-of-fold predictions for stacking; learn meta-models and weights exclusively within development training boundaries. For clustering, consider consensus clustering when useful. Analyze prediction correlation, error overlap and complementary strengths across subpopulations and time; individually highest-scoring models may be redundant. Compare ensembles against strongest standalone candidates, considering improvement, resilience, inference latency, memory, acquisition cost and maintenance. Prefer simpler candidates if gains are marginal.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 10 --step mdlc-stage-10-step-09 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 10 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 10 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 10 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
