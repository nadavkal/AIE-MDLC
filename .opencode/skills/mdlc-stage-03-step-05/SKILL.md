---
name: mdlc-stage-03-step-05
description: Execute Stage 03 Phase 5 — External data discovery per spec/stages/03-data-discovery-and-feasibility-assessment.md
---

## Spec authority

Source: `spec/stages/03-data-discovery-and-feasibility-assessment.md`, section `## Phase 5 — External data discovery` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## Phase 5 — External data discovery

Use scientific requirements, prior-art findings and business context to identify publicly available or otherwise authorized external datasets, open-data repositories, external APIs, public signals and third-party data sources. Search for potentially useful data beyond the company's current systems, including free online sources when suitable. Explain the value hypothesis, relevance to the target or behavior, coverage, granularity, freshness, reliability and provenance, entity alignment, historical and future availability, licensing, lawful usage, restrictions, acquisition and integration cost, and operational dependencies. Document sources that are inaccessible, unverified or disallowed. External data may differ in population, timing or semantic definitions; assess transferability rather than assuming comparability. Acquisition, purchase or disclosure requires the proper authorization; do not silently incur costs or violate the rulebook.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 3 --step mdlc-stage-03-step-05 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 3 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 3 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 3 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
