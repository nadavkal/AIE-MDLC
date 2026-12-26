---
name: mdlc-stage-04-step-04
description: Execute Stage 04 Phase 4 — Multivariate and relational analysis per spec/stages/04-adaptive-raw-data-eda.md
---

## Spec authority

Source: `spec/stages/04-adaptive-raw-data-eda.md`, section `## Phase 4 — Multivariate and relational analysis` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## Phase 4 — Multivariate and relational analysis

Investigate relationships among raw variables, entities, events and sources: dependencies, nonlinear relationships, interactions, redundancy, conditional distributions, co-occurrence, temporal ordering, event sequences and cross-source consistency. Select analysis methods appropriate to measurement scales and dependence; examples include contingency tables, correlation measures, conditional summaries, graphical exploration and dependence analysis. Examine apparent relationships both overall and within relevant cohorts; aggregation can conceal or reverse relationships. Identify candidate signals and confounders, correlated or redundant measures and unusual relationships requiring further investigation. Do not treat exploratory association as causal effect or automatic feature selection.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 4 --step mdlc-stage-04-step-04 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 4 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 4 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 4 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
