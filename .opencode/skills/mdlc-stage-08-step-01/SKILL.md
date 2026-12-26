---
name: mdlc-stage-08-step-01
description: Execute Stage 08 Execution 1 — Apply a cheap initial elimination pass per spec/stages/08-feature-selection-and-optimization.md
---

## Spec authority

Source: `spec/stages/08-feature-selection-and-optimization.md`, section `**1. Apply a cheap initial elimination pass.** Identify all-null or nearly all-null columns, constant columns and then low-variance or near-constant columns using configurable thresholds. Fit any data-dependent filters exclusively on training folds. Preserve exceptions where a rare signal, a missingness indicator, or a specific high-value subgroup may justify retaining or representing the feature. Record removed columns, thresholds, evidence and rationale. A rare binary fraud signal may have low variance and still be valuable.` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

**1. Apply a cheap initial elimination pass.** Identify all-null or nearly all-null columns, constant columns and then low-variance or near-constant columns using configurable thresholds. Fit any data-dependent filters exclusively on training folds. Preserve exceptions where a rare signal, a missingness indicator, or a specific high-value subgroup may justify retaining or representing the feature. Record removed columns, thresholds, evidence and rationale. A rare binary fraud signal may have low variance and still be valuable.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 8 --step mdlc-stage-08-step-01 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 8 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 8 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 8 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
