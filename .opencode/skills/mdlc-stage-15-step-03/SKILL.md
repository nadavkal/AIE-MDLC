---
name: mdlc-stage-15-step-03
description: Execute Stage 15 §15.3 — Transition planning per spec/stages/15-model-retirement-and-lifecycle-learning.md
---

## Spec authority

Source: `spec/stages/15-model-retirement-and-lifecycle-learning.md`, section `## 15.3 Transition planning` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## 15.3 Transition planning

Plan the transition appropriate to the retirement scenario. If a successor is required, ensure it has passed relevant development and production gates; a superior offline score is not a deployment or equivalence guarantee.

- Design replacement, fallback or alternative business workflow. Specify migration of consumers, contracts, schemas, thresholds, state, configuration and operational responsibilities. Ensure historical records remain interpretable across versions.

- Establish handover, communications, owners, timing, observation length, acceptance criteria, intervention triggers, recovery path and conditions for resuming a model where feasible. Use gradual transition when feasible; otherwise design a controlled cutover with appropriate safeguards.

- Define how to detect unexpected usage, stranded jobs, delayed effects, missing reports, downstream breaks and leakage of retired predictions. Address caches, embedded deployments or external copies and access as possible.

- Plan resource decommissioning in dependency order, protecting shared assets and applicable retention/deletion requirements. Distinguish reversible disablement from irreversible deletion. Avoid relying on restoration that has not been tested or cannot legally/operationally occur.

- In forced withdrawal, define the safest feasible immediate alternative and obtain explicit human authority; monitor and document unavoidable limitations and follow-up obligations.

- Output: transition and communication plan, migration/compatibility tests, recovery plan, monitoring plan, agreed observation period and permanent decommissioning criteria.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 15 --step mdlc-stage-15-step-03 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 15 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 15 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 15 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
