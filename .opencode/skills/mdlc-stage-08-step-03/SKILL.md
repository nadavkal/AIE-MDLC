---
name: mdlc-stage-08-step-03
description: Execute Stage 08 Execution 3 — Establish nested, leakage-safe experimental design per spec/stages/08-feature-selection-and-optimization.md
---

## Spec authority

Source: `spec/stages/08-feature-selection-and-optimization.md`, section `**3. Establish nested, leakage-safe experimental design.** Use the appropriate training, evaluation/validation and outer development assessment divisions, with grouped and/or time-aware splits as required. Perform all feature ranking, filtering, subset choice, learned preprocessing and tuning within inner training/validation. Outer evaluation measures the resulting selection procedure, not a repeated source of feedback for the inner loop. The final independent test set remains untouched. Preliminary model-compatible preprocessing may be required here; fit it within folds. Stage 9 formalizes reusable configurations after this stage. Metrics at Stage 8 must be consistent with the business aim and later Stage 10 contract; if the definitive metric changes, re-evaluate selection rather than inheriting a mismatched result.` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

**3. Establish nested, leakage-safe experimental design.** Use the appropriate training, evaluation/validation and outer development assessment divisions, with grouped and/or time-aware splits as required. Perform all feature ranking, filtering, subset choice, learned preprocessing and tuning within inner training/validation. Outer evaluation measures the resulting selection procedure, not a repeated source of feedback for the inner loop. The final independent test set remains untouched. Preliminary model-compatible preprocessing may be required here; fit it within folds. Stage 9 formalizes reusable configurations after this stage. Metrics at Stage 8 must be consistent with the business aim and later Stage 10 contract; if the definitive metric changes, re-evaluate selection rather than inheriting a mismatched result.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 8 --step mdlc-stage-08-step-03 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 8 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 8 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 8 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
