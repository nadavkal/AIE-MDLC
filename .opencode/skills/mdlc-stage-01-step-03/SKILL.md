---
name: mdlc-stage-01-step-03
description: Execute Stage 01 Phase 3 — Governing project rulebook per spec/stages/01-business-discovery-and-scientific-formulation.md
---

## Spec authority

Source: `spec/stages/01-business-discovery-and-scientific-formulation.md`, section `## Phase 3 — Governing project rulebook` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## Phase 3 — Governing project rulebook

Establish a persistent, versioned, enforceable rulebook before later stages proceed. It is not an optional list of suggestions. The orchestrator and reviewer check every relevant dataset, experiment and decision against it.

- Business objective, success measures, baseline, priority, scope and populations; permitted and explicitly prohibited use cases.

- Operational requirements such as decision timing, prediction latency, throughput, frequency, deployment context and intervention capacity where known.

- Data permissions and exclusions: allowed, forbidden, restricted and approval-dependent sources, fields, sensitive attributes and usages; purpose limitation and retention rules; privacy, security and compliance boundaries.

- Resource constraints: time, compute, monetary budget, acquisition cost, operational cost and acceptable delays; define budgets and stopping policies in collaboration with the owner.

- Approval authority for changes, exceptions, data acquisition or collection and consequential choices; specify when otherwise useful information must not be used. Record approvals, denied exceptions and superseded versions.

- Constraints and trade-offs among business value, risk, fairness, costs and operational suitability; assumptions and unresolved matters explicitly marked as such.

A change request identifies the proposed change, reason, evidence, owner, affected artifacts and required revalidation. The approved rulebook remains authoritative until a new version is approved. A promising method or source discovered later cannot override it.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 1 --step mdlc-stage-01-step-03 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 1 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 1 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 1 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
