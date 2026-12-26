---
name: mdlc-stage-10-step-02
description: Execute Stage 10 Execution 2 — Support broad problem formulations per spec/stages/10-model-exploration-training-and-optimization.md
---

## Spec authority

Source: `spec/stages/10-model-exploration-training-and-optimization.md`, section `**2. Support broad problem formulations.** Include binary and multiclass classification, multilabel classification (multiple labels per example), multi-output/multi-target classification (distinct target variables), single- and multi-target regression, clustering, anomaly detection, dimensionality reduction and semi-supervised learning. Make the architecture extensible to forecasting, ranking, survival/time-to-event and uplift modeling where appropriate. Support joint models for multiple targets, including heterogeneous target types when feasible, as well as independent models, and empirically compare whether target dependencies help. Treat task formulation as independent of model architecture; neural nets can support many tasks. Use a compatibility layer to route preprocessing, estimator, loss, metrics, prediction shape and validation design. Unsupervised problems may use stability, proxy measures and business usefulness without pretending labels exist.` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

**2. Support broad problem formulations.** Include binary and multiclass classification, multilabel classification (multiple labels per example), multi-output/multi-target classification (distinct target variables), single- and multi-target regression, clustering, anomaly detection, dimensionality reduction and semi-supervised learning. Make the architecture extensible to forecasting, ranking, survival/time-to-event and uplift modeling where appropriate. Support joint models for multiple targets, including heterogeneous target types when feasible, as well as independent models, and empirically compare whether target dependencies help. Treat task formulation as independent of model architecture; neural nets can support many tasks. Use a compatibility layer to route preprocessing, estimator, loss, metrics, prediction shape and validation design. Unsupervised problems may use stability, proxy measures and business usefulness without pretending labels exist.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 10 --step mdlc-stage-10-step-02 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 10 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 10 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 10 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
