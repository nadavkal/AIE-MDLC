---
name: mdlc-stage-12-step-02
description: Execute Stage 12 §12.2 — Production architecture and deployment design per spec/stages/12-productionization-and-controlled-deployment.md
---

## Spec authority

Source: `spec/stages/12-productionization-and-controlled-deployment.md`, section `## 12.2 Production architecture and deployment design` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## 12.2 Production architecture and deployment design

Create the serving and integration design based on discovery, not a generic deployment pattern. Define the inference mechanism, interfaces, input/output contracts, schema and data flows, required infrastructure, feature computation or retrieval, state management, access model and dependency boundaries.

- Define service and business requirements: latency, throughput, availability, scalability, capacity, resource limits, cost ceilings, error tolerance, decision deadlines and business quality guardrails. Where appropriate, define expected and extreme workload scenarios and cost per unit of inference or decision.

- Define the complete production decision contract: prediction scores and types, calibration assumptions, thresholds, abstention or uncertainty policies, postprocessing, downstream business logic, and how invalid or missing outputs are handled. Test the action triggered by a prediction, not just the score.

- Specify version compatibility for schemas, features, models, pipelines and consumers; design migrations, backward compatibility or explicit coordinated upgrades when necessary. Include state and data migration where applicable.

- Select feasible release mode based on deployment architecture, business risk, traffic, state and reversibility: shadow mode, canary, limited population, phased rollout, or an immediate controlled cutover. Gradual release is preferred only when feasible and meaningful; it is not mandatory.

- Design rollback, fallback, interruption and recovery procedures. Identify irreversible downstream effects separately from recoverable model or service state. Establish guardrails, intervention triggers, owners and authority before release.

- Define telemetry and evidence needs to support stage 13, including prediction and feature lineage, downstream outcomes, costs, health and versions. Balance traceability, privacy, security, retention, storage cost and diagnostic usefulness.

- Output: architecture and release design, contracts, capacity/cost expectations, state and dependency plan, acceptance criteria, telemetry design, recovery design and risk controls.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 12 --step mdlc-stage-12-step-02 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 12 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 12 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 12 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
