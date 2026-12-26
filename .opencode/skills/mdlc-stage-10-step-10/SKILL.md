---
name: mdlc-stage-10-step-10
description: Execute Stage 10 Execution 10 — Diagnose training and failed experiments per spec/stages/10-model-exploration-training-and-optimization.md
---

## Spec authority

Source: `spec/stages/10-model-exploration-training-and-optimization.md`, section `**10. Diagnose training and failed experiments.** Examine learning curves across data size/model complexity to detect overfitting, underfitting and potential benefits of additional data. For neural networks, monitor convergence, gradients, initialization sensitivity and numerical instability. Distinguish implementation defects, unsuitable architecture, inadequate tuning, insufficient training and lack of useful data signal. Each should lead to a different hypothesis or upstream action, not indefinite hyperparameter search.` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

**10. Diagnose training and failed experiments.** Examine learning curves across data size/model complexity to detect overfitting, underfitting and potential benefits of additional data. For neural networks, monitor convergence, gradients, initialization sensitivity and numerical instability. Distinguish implementation defects, unsuitable architecture, inadequate tuning, insufficient training and lack of useful data signal. Each should lead to a different hypothesis or upstream action, not indefinite hyperparameter search.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 10 --step mdlc-stage-10-step-10 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 10 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 10 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 10 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
