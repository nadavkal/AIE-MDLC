---
name: mdlc-stage-03-step-03
description: Execute Stage 03 Phase 3 — Entity mapping and integration assessment per spec/stages/03-data-discovery-and-feasibility-assessment.md
---

## Spec authority

Source: `spec/stages/03-data-discovery-and-feasibility-assessment.md`, section `## Phase 3 — Entity mapping and integration assessment` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## Phase 3 — Entity mapping and integration assessment

Discover the business entities, identifiers, relationships, granularity and cardinalities of source data. Map keys and identifier namespaces; assess identity stability, collision risks, missing identifiers, relationship history, anonymous versus authenticated identities and potential identity-resolution alternatives. Determine whether sources can be meaningfully linked across time and grain, with what matching confidence. For example session-level touch events may need linking to customer-level purchase histories; multiple sessions from one customer are not independent observations and anonymous identities can be partial.

Investigate one-to-one, one-to-many and many-to-many relationships, preliminary match coverage, join feasibility, potential duplication/explosion, temporal alignment, provenance and entity leakage risks. Record whether mapping is verified, estimated or unknown. Map physical records to approved definition versions and candidate observation units. Do not construct the final integrated dataset here; Stage 5 implements justified joins and validates the results.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 3 --step mdlc-stage-03-step-03 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 3 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 3 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 3 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
