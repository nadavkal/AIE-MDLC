---
name: mdlc-stage-15-step-08
description: Execute Stage 15 §15.8 — Permanent decommissioning and second human authorization gate per spec/stages/15-model-retirement-and-lifecycle-learning.md
---

## Spec authority

Source: `spec/stages/15-model-retirement-and-lifecycle-learning.md`, section `## 15.8 Permanent decommissioning and second human authorization gate` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## 15.8 Permanent decommissioning and second human authorization gate

Permanent removal is a separate decision because infrastructure, artifacts and data may be impossible or prohibitively expensive to restore after deletion.

- Independently verify that the observation criteria are met, continuity is protected, remaining obligations have owners, preservation and retention/deletion plans are valid, and shared resources have been identified and protected. Review any residual risks.

- Obtain separate explicit human authorization for permanent decommissioning, specifying the assets, versions, deletion/retention scope and owners. Do not treat approval of withdrawal as approval of deletion.

- Remove unnecessary endpoints, serving components, pipelines, schedules, credentials, access, storage, model copies, monitoring and other exclusively owned resources in a safe dependency order. Retain required records and protect shared infrastructure, feature stores, datasets and monitoring used elsewhere.

- Verify that removed components cannot still execute or affect new decisions, and that the affected business processes remain functional. Reconcile actual resource removal and costs with the plan; confirm required access revocation and data handling.

- Record the removal, retained artifacts, changes to obligations and owners, known limitations, evidence and closure status. If permanent removal is not feasible or permitted, explicitly document remaining controlled resources rather than claim they were removed.

- Output: independently verified, human-authorized decommissioning record and evidence of resource reclamation and continuity.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 15 --step mdlc-stage-15-step-08 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 15 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 15 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 15 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
