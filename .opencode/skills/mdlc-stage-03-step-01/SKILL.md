---
name: mdlc-stage-03-step-01
description: Execute Stage 03 Phase 1 — Recursive data discovery per spec/stages/03-data-discovery-and-feasibility-assessment.md
---

## Spec authority

Source: `spec/stages/03-data-discovery-and-feasibility-assessment.md`, section `## Phase 1 — Recursive data discovery` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## Phase 1 — Recursive data discovery

Search accessible internal databases, warehouses, lakes, application logs, telemetry, event streams, APIs, documents, third-party integrations, existing pipelines, source code and system dependencies. Begin from authorized sources and follow relationships: schema references and keys, code that emits or reads events, pipeline inputs and outputs, integrations, service dependencies, documentation references and discovered source metadata. Each discovery may reveal further sources. Track investigated sources, candidate sources, inaccessible sources, reasons for exclusion, unexplored areas and discovery coverage. Record evidence and ownership; respect access restrictions and request permission only where material. Do not equate lack of access with data nonexistence or silently bypass controls.

Map sources to the scientific questions and business entities. Search for signals not explicitly mentioned in the initial request, including historical data, unused fields, logs and operational events, if within the rulebook. Use the company's codebase and business environment to understand instrumentation and processes, not simply rely on schema names.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 3 --step mdlc-stage-03-step-01 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 3 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 3 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 3 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
