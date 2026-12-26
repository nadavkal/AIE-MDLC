---
name: mdlc-stage-01-step-07
description: Execute Stage 01 Phase 7 — Independent verification and business approval per spec/stages/01-business-discovery-and-scientific-formulation.md
---

## Spec authority

Source: `spec/stages/01-business-discovery-and-scientific-formulation.md`, section `## Phase 7 — Independent verification and business approval` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## Phase 7 — Independent verification and business approval

Review alignment between the actual business goal, definitions, rulebook and every proposed formulation. Check for silent assumptions, missing populations, definition conflicts, inconsistent timing, impossible interventions, proxy objectives, unsupported baselines and unrealistic claims of business impact. Independently challenge whether an alternative formulation better addresses the objective. Determine which questions remain material and route them to the relevant business owner. Obtain explicit approval where the decision affects governing scope, definition, permitted data, constraint or business objective. Record review evidence and outstanding feasibility questions; do not approve a formulation as empirically feasible merely because it is coherent.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 1 --step mdlc-stage-01-step-07 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 1 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 1 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 1 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
