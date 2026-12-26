---
name: mdlc-stage-03-step-07
description: Execute Stage 03 Phase 7 — Gap analysis and prioritization per spec/stages/03-data-discovery-and-feasibility-assessment.md
---

## Spec authority

Source: `spec/stages/03-data-discovery-and-feasibility-assessment.md`, section `## Phase 7 — Gap analysis and prioritization` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## Phase 7 — Gap analysis and prioritization

Compare source coverage and proposed acquisitions with every candidate formulation and candidate method's requirements. Classify gaps: existing but undiscovered or inaccessible data; broken or unreliable instrumentation; incompatible granularity or identifiers; insufficient historical/label/population coverage; data not available when needed in production; prohibited data; external data opportunity; entirely new first-party collection opportunity. Distinguish blocking gaps from desirable enhancements. Identify overlooked signals and alternative problem formulations suggested by discovery.

Rank sources, collection and acquisition proposals by expected incremental scientific contribution, business value, reliability, integration and operational feasibility, cost, implementation effort, acquisition/collection time, risk and constraint compliance. Avoid false precision where information is inadequate; record qualitative or quantitative estimates with uncertainty and assumptions. Define an experiment or future evidence check to validate the value. Decide if the expected marginal value justifies further discovery or acquisition. Do not assume expensive data is preferable to free or existing data, or vice versa.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 3 --step mdlc-stage-03-step-07 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 3 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 3 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 3 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
