---
name: mdlc-stage-15-step-07
description: Execute Stage 15 §15.7 — Post-retirement observation and verification per spec/stages/15-model-retirement-and-lifecycle-learning.md
---

## Spec authority

Source: `spec/stages/15-model-retirement-and-lifecycle-learning.md`, section `## 15.7 Post-retirement observation and verification` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## 15.7 Post-retirement observation and verification

Monitor for a case-specific period determined by decision cadence, traffic, business cycles, rare uses, label/outcome delay, risk and dependency uncertainty. A model may appear unused immediately and still support a monthly or exceptional business process.

- Observe business outcomes, continuity, errors, unexpected requests, queued/stranded work, downstream reports, shared asset usage, legacy predictions and delayed consequences. Confirm owners for outstanding disputes, audits or historical questions.

- Reconcile dependency and resource inventories with observation evidence; detect consumers missed in discovery. Resolve unexpected usage, handover or compatibility faults before permanent removal.

- If recovery or another intervention is needed, follow explicit human-authorized procedures, reassess suitability and verify production readiness as applicable.

- Determine whether evidence supports permanent decommissioning; if observation remains incomplete, extend or explicitly address limitations and risks, rather than declaring completion merely because a service stopped.

- Output: observation record, continuity and unexpected-usage evidence, resolved issues and remaining responsibilities, and recommendation for or against final removal.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 15 --step mdlc-stage-15-step-07 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 15 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 15 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 15 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
