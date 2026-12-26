---
name: mdlc-stage-03-step-02
description: Execute Stage 03 Phase 2 — Semantic understanding and validation per spec/stages/03-data-discovery-and-feasibility-assessment.md
---

## Spec authority

Source: `spec/stages/03-data-discovery-and-feasibility-assessment.md`, section `## Phase 2 — Semantic understanding and validation` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## Phase 2 — Semantic understanding and validation

Resolve what discovered fields, events and source tables actually represent. Cross-reference source code, observed records, data documentation, business definitions, owners and collection mechanisms. Record mismatches between names, types, documentation and actual meaning. Distinguish directly observed phenomena from inferred representations, operational proxies and derived values. Validate units, types, timestamps, business definitions and source-of-truth relationships at an initial level.

Investigate the data-generating process: why and when a record is emitted, whether it is automatic or human-entered, business events triggering collection, eligible population, collection coverage, instrument changes, sampling or consent behavior, data retention, operational failures, and which behaviors or populations are not observed. Missing behavioral data could mean inactivity, technical failure, unsupported device, consent not granted, or another unknown cause; do not treat these as interchangeable. Record possible collection bias, missingness mechanisms and confidence, using preliminary checks rather than comprehensive Stage 4 statistics. Ask the appropriate owner when a material semantic question remains unresolved.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 3 --step mdlc-stage-03-step-02 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 3 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 3 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 3 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
