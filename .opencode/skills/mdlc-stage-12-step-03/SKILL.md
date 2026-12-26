---
name: mdlc-stage-12-step-03
description: Execute Stage 12 §12.3 — Production implementation per spec/stages/12-productionization-and-controlled-deployment.md
---

## Spec authority

Source: `spec/stages/12-productionization-and-controlled-deployment.md`, section `## 12.3 Production implementation` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## 12.3 Production implementation

Package and integrate the model, feature and preprocessing pipelines, inference code, postprocessing, business decision logic, data and state dependencies, and interfaces. Build required infrastructure if absent.

- Produce reproducible model and pipeline artifacts and versioned configuration; pin and check dependencies, establish artifact identity and provenance, and associate each release with tested code and data versions where feasible.

- Align feature transformations, schema, missing-value behavior, scaling, category handling, ordering and data freshness across training and serving. Shared code alone does not prove parity: timing, data availability and runtime semantics can still differ.

- Implement service or job lifecycle, load handling, resource limits, retries, idempotence and state consistency as relevant to the serving architecture. Ensure downstream consumers receive the expected outputs with compatible semantics.

- Ensure the production decision logic is configured and independently testable, including thresholds, fail-safe behavior and fallback. Avoid silently changing the originally approved business definition.

- Implement security controls appropriate to the context: access, authentication/authorization, secret handling, dependency checks, data protection and safe logging. Minimize sensitive information in telemetry.

- Output: versioned, reproducible production implementation and integration/configuration records with traceability to the accepted upstream model.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 12 --step mdlc-stage-12-step-03 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 12 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 12 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 12 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
