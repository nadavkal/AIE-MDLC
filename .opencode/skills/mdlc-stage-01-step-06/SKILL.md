---
name: mdlc-stage-01-step-06
description: Execute Stage 01 Phase 6 — Scientific problem formulation per spec/stages/01-business-discovery-and-scientific-formulation.md
---

## Spec authority

Source: `spec/stages/01-business-discovery-and-scientific-formulation.md`, section `## Phase 6 — Scientific problem formulation` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## Phase 6 — Scientific problem formulation

Translate the business objective into a prioritized portfolio of candidate scientific formulations. Consider prediction, classification, regression, segmentation, causal inference, uplift, forecasting or optimization where appropriate; these are options, not mandatory models. For each candidate specify the business decision, population and observation unit, candidate outcome/target and definition version, observation window, prediction horizon, as-of decision time, target availability, candidate evaluation strategy, business success link, expected data needs, assumptions, known risks and alternatives. Distinguish scientific performance metrics from business impact. Specify positive, negative or ambiguous outcome semantics conceptually, including potential delayed or censored outcomes where relevant. Avoid committing to a model family, feature representation or dataset merely because it is familiar or available. Rank candidates by business alignment, potential value, actionability, constraints and unresolved feasibility; later evidence can change ranks.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 1 --step mdlc-stage-01-step-06 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 1 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 1 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 1 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
