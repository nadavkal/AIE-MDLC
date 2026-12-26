---
name: mdlc-stage-04-step-05
description: Execute Stage 04 Phase 5 — Target-aware investigation and scientific feasibility per spec/stages/04-adaptive-raw-data-eda.md
---

## Spec authority

Source: `spec/stages/04-adaptive-raw-data-eda.md`, section `## Phase 5 — Target-aware investigation and scientific feasibility` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## Phase 5 — Target-aware investigation and scientific feasibility

Where approved candidate labels/outcomes can be observed on development data, inspect associations between raw data and candidate targets, target frequency and class coverage, label reliability, separation across populations and time, ambiguity, delayed outcomes and plausible proxies. Use preliminary target constructions only for investigation, clearly versioned and linked to business definitions; Stage 5 creates formal labels and datasets. Investigate whether apparent associations are available at the intended prediction cutoff, including post-outcome events, target-derived fields, delayed or corrected data, entity overlap and selection bias. If labels are unavailable, formulate what evidence can be obtained without them, what collection or labeling is necessary, and whether the candidate problem remains investigable.

Target-aware exploration may suggest a candidate signal, not an unbiased model-performance estimate. Never use final test-set values to select data, tune hypotheses or decide treatments. If outcome definitions seem inconsistent with the business question or unusable at the required horizon, reopen Stage 1 and/or Stage 3 with the evidence.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 4 --step mdlc-stage-04-step-05 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 4 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 4 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 4 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
