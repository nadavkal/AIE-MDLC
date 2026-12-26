---
name: mdlc-stage-10-step-11
description: Execute Stage 10 Execution 11 — Quantify statistical reliability per spec/stages/10-model-exploration-training-and-optimization.md
---

## Spec authority

Source: `spec/stages/10-model-exploration-training-and-optimization.md`, section `**11. Quantify statistical reliability.** Use uncertainty-aware paired comparisons on comparable splits/populations; account for repeated trials, dependent observations, random seeds and adaptive search. Practical and statistically supported gains matter more than tiny score differences. Confirm promising conclusions on development confirmation partitions before freezing candidates. Document limitations where formal inference is not reliable.` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

**11. Quantify statistical reliability.** Use uncertainty-aware paired comparisons on comparable splits/populations; account for repeated trials, dependent observations, random seeds and adaptive search. Practical and statistically supported gains matter more than tiny score differences. Confirm promising conclusions on development confirmation partitions before freezing candidates. Document limitations where formal inference is not reliable.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 10 --step mdlc-stage-10-step-11 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 10 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 10 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 10 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
