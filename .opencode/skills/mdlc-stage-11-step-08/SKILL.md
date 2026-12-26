---
name: mdlc-stage-11-step-08
description: Execute Stage 11 Execution 8 — Business evaluation, second layer per spec/stages/11-final-model-evaluation-validation-and-acceptance.md
---

## Spec authority

Source: `spec/stages/11-final-model-evaluation-validation-and-acceptance.md`, section `**8. Business evaluation, second layer.** Return to Stage 1 and measure the model as a component of a decision process, against the current business process as well as statistical baselines. Translate outputs into decisions, actions, costs, revenue, operational savings, impact on customers and risks. For fraud, assess fraud prevented, legitimate transactions or customers incorrectly blocked, investigations saved and net financial benefit; a high AUC alone does not establish value. For churn, distinguish predicting departure from the incremental retention benefit of a feasible intervention and its cost. Account for capacity, timing, thresholds, action costs and consequences of false positives and negatives. Do not silently substitute a model metric for an outcome metric.` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

**8. Business evaluation, second layer.** Return to Stage 1 and measure the model as a component of a decision process, against the current business process as well as statistical baselines. Translate outputs into decisions, actions, costs, revenue, operational savings, impact on customers and risks. For fraud, assess fraud prevented, legitimate transactions or customers incorrectly blocked, investigations saved and net financial benefit; a high AUC alone does not establish value. For churn, distinguish predicting departure from the incremental retention benefit of a feasible intervention and its cost. Account for capacity, timing, thresholds, action costs and consequences of false positives and negatives. Do not silently substitute a model metric for an outcome metric.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 11 --step mdlc-stage-11-step-08 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 11 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 11 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 11 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
