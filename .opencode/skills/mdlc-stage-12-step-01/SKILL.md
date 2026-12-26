---
name: mdlc-stage-12-step-01
description: Execute Stage 12 §12.1 — Production context discovery per spec/stages/12-productionization-and-controlled-deployment.md
---

## Spec authority

Source: `spec/stages/12-productionization-and-controlled-deployment.md`, section `## 12.1 Production context discovery` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## 12.1 Production context discovery

Establish the actual environment before prescribing an architecture or release strategy. Revisit the business case, decision frequency, cost of errors, decision users, business workflows, downstream actions, risk, constraints, infrastructure and stakeholders.

- Determine whether inference is real-time, scheduled batch, asynchronous, embedded, edge, stateful or human-assisted. Understand the decision timing, volume, peak workloads, availability and resource constraints.

- Map upstream sources, feature availability and freshness, production access, data processing, downstream consumers, thresholds and actions. Identify missing infrastructure and integrations rather than assuming they exist.

- Establish whether the production environment differs from training or validation: population, traffic acquisition, missing values, timing, feature definitions, distribution, source coverage, security boundaries, geography and operational context.

- Identify state, feedback loops and dependencies on historical information, caches or continuously updated features. Predictions may alter future inputs, labels or behavior (for example, fraud blocking, recommendations and pricing).

- Determine whether ground truth is available, how it arrives, whether it is delayed, incomplete, biased or absent, and which proxy signals may be usable. Record what cannot be verified at release time.

- Identify previous models, fallback options, human processes and alternatives. New capabilities may have no previous model. A fallback may be a safe rule, abstention, queue, manual review or controlled unavailability rather than a model.

- Establish which decisions or actions are irreversible, which can be recovered, and who has authority to approve, intervene or stop operation. Identify privacy, security, business and compliance constraints as applicable.

- Output: a production context record, dependency inventory, requirements, identified assumptions, risk register and proposed approach. Unknowns require evidence, mitigation, or explicit acceptance before progressing when material.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 12 --step mdlc-stage-12-step-01 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 12 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 12 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 12 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
