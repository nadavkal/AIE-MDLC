---
name: mdlc-stage-01-step-05
description: Execute Stage 01 Phase 5 — Problem decomposition per spec/stages/01-business-discovery-and-scientific-formulation.md
---

## Spec authority

Source: `spec/stages/01-business-discovery-and-scientific-formulation.md`, section `## Phase 5 — Problem decomposition` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## Phase 5 — Problem decomposition

Examine whether the objective actually comprises multiple populations, distinct behaviors, interventions or outcomes requiring different solutions. Separate modeling tasks only when business context or later evidence supports the distinction; do not over-segment before evidence. Identify candidate observation units (customer, account, session, transaction, entity at an as-of time), prediction/decision contexts, populations and alternative problem boundaries. Consider behavior-specific purchasing cycles, existing policies and actionability. Specify the links between subproblems and the shared business objective, including conflicts or interactions. Keep candidate decomposition provisional until discovery and EDA establish feasibility.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 1 --step mdlc-stage-01-step-05 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 1 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 1 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 1 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
