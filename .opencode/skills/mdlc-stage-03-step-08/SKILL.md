---
name: mdlc-stage-03-step-08
description: Execute Stage 03 Phase 8 — Independent verification and routing per spec/stages/03-data-discovery-and-feasibility-assessment.md
---

## Spec authority

Source: `spec/stages/03-data-discovery-and-feasibility-assessment.md`, section `## Phase 8 — Independent verification and routing` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## Phase 8 — Independent verification and routing

Review discovery coverage, source provenance, semantics, data generation, entity mapping and join feasibility, label and production-time assumptions, collection bias, rulebook compliance, acquisition/collection proposals and gap prioritization. Check consequential claims against source records/code, metadata and owner confirmation. Identify unsupported assertions and hidden assumptions. Independently challenge whether a different available signal or framing is better. Record the verdict, unresolved blockers and recommended routing.

Possible outcomes: proceed to Stage 4 with sufficient access and understood risks; continue recursive discovery if valuable questions remain; request access or authorized acquisition/new data generation; return to Stage 2 for methods or data needs uncovered; return to Stage 1 when the objective, definition, permissible data or candidate formulation needs material revision; or document current infeasibility with evidence. Discovery may proceed in parallel for already approved independent questions, but unresolved critical access, semantic or leakage risks prevent dependent analysis.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 3 --step mdlc-stage-03-step-08 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 3 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 3 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 3 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
