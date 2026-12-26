---
name: mdlc-stage-10-step-01
description: Execute Stage 10 Execution 1 — Mandatory first gate — define and lock the evaluation framework per spec/stages/10-model-exploration-training-and-optimization.md
---

## Spec authority

Source: `spec/stages/10-model-exploration-training-and-optimization.md`, section `**1. Mandatory first gate — define and lock the evaluation framework.** Translate Stage 1 business criteria into precise task-appropriate primary optimization metric(s), secondary diagnostic metrics, business cost function, minimum acceptable performance and constraints for relevant populations, time periods and targets, and minimum meaningful improvement. Specify the eligible evaluation population, aggregation grain (record, user, account, entity), weighting, uncertainty method, comparison baselines and multi-target priorities. Distinguish business outcome, model-selection metric and training loss: they need not be identical. For example, train a fraud model with binary cross-entropy, optimize recall at a fixed false-positive rate and ultimately assess net financial losses prevented. AUC alone may not reflect business value. Clustering without labels should include internal measures, stability, interpretability and practical usefulness. Independently validate the link between metric improvement and business outcome. If alignment cannot be established, return to Stage 1. Lock and version the framework before model exploration; changes require documented justification and re-evaluation of comparable prior results to avoid choosing metrics that favor existing models.` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

**1. Mandatory first gate — define and lock the evaluation framework.** Translate Stage 1 business criteria into precise task-appropriate primary optimization metric(s), secondary diagnostic metrics, business cost function, minimum acceptable performance and constraints for relevant populations, time periods and targets, and minimum meaningful improvement. Specify the eligible evaluation population, aggregation grain (record, user, account, entity), weighting, uncertainty method, comparison baselines and multi-target priorities. Distinguish business outcome, model-selection metric and training loss: they need not be identical. For example, train a fraud model with binary cross-entropy, optimize recall at a fixed false-positive rate and ultimately assess net financial losses prevented. AUC alone may not reflect business value. Clustering without labels should include internal measures, stability, interpretability and practical usefulness. Independently validate the link between metric improvement and business outcome. If alignment cannot be established, return to Stage 1. Lock and version the framework before model exploration; changes require documented justification and re-evaluation of comparable prior results to avoid choosing metrics that favor existing models.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 10 --step mdlc-stage-10-step-01 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 10 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 10 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 10 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
