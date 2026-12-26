---
name: mdlc-stage-04-step-03
description: Execute Stage 04 Phase 3 — Univariate and field-level investigation per spec/stages/04-adaptive-raw-data-eda.md
---

## Spec authority

Source: `spec/stages/04-adaptive-raw-data-eda.md`, section `## Phase 3 — Univariate and field-level investigation` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## Phase 3 — Univariate and field-level investigation

For each relevant raw field or event examine type and semantic correspondence, ranges, units, distributions, quantiles, central tendency, dispersion, cardinality, frequency, sparsity and missingness. Check invalid/impossible values, suspicious extremes, duplicates, malformed records, conflicting units, inconsistent timestamp patterns and obvious instrumentation defects. Record counts and denominators, source/time/population context and reproducible visualizations or statistics. Distinguish actual observed values from defaults, sentinels, imputed values or missingness where identifiable. Investigate anomalies rather than automatically discard them.

Document suspected defects, evidence, frequency/severity, affected population and potential consequence. A missing value can convey behavior or collection effects; an extreme value can be valid. Identify when semantic clarification or source remediation is needed rather than assuming a particular correction.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 4 --step mdlc-stage-04-step-03 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 4 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 4 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 4 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
