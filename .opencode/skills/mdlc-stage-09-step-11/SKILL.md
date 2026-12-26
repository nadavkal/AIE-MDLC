---
name: mdlc-stage-09-step-11
description: Execute Stage 09 Execution 11 — Manage representation size and cost per spec/stages/09-automated-preprocessing-and-pipeline-construction.md
---

## Spec authority

Source: `spec/stages/09-automated-preprocessing-and-pipeline-construction.md`, section `**11. Manage representation size and cost.** Choose sparse/dense output, precision, dimensionality and memory/latency trade-offs. Preserve feature-to-output mappings for one-hot, vectorized text and embeddings, including group lineage for interpretation, importance and ablation. If representation expansion generates thousands of new features, allow in-pipeline fold-local selection or a loop back to feature EDA and selection.` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

**11. Manage representation size and cost.** Choose sparse/dense output, precision, dimensionality and memory/latency trade-offs. Preserve feature-to-output mappings for one-hot, vectorized text and embeddings, including group lineage for interpretation, importance and ablation. If representation expansion generates thousands of new features, allow in-pipeline fold-local selection or a loop back to feature EDA and selection.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 9 --step mdlc-stage-09-step-11 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 9 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 9 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 9 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
