---
name: mdlc-stage-12-step-04
description: Execute Stage 12 §12.4 — Operational safeguards per spec/stages/12-productionization-and-controlled-deployment.md
---

## Spec authority

Source: `spec/stages/12-productionization-and-controlled-deployment.md`, section `## 12.4 Operational safeguards` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## 12.4 Operational safeguards

Implement the protections and operational mechanisms required to make the capability supportable, diagnosable and safe from its first production use.

- Install monitoring and observability hooks for service health, traffic, input quality, freshness, schema validity, predictions, model and pipeline versions, downstream actions, available labels/outcomes and business indicators. This is infrastructure and initial release monitoring; stage 13 defines the ongoing monitoring operation.

- Define and exercise failure handling for missing/stale features, invalid inputs and predictions, dependency outages, overload, failed jobs, cold starts and state corruption. Ensure technically valid but systematically wrong predictions can also be investigated.

- Provide alerting, runbooks, routing, escalation, intervention authority, and assigned ownership of service, model, data, business and incident decisions as appropriate. Confirm someone can receive and act on an alert in the relevant time window.

- Verify access controls, privacy protections, logging/retention and dependency/security checks. Record any special requirements and their evidence.

- Implement rollback, fallback and recovery; test whether restoring a previous version restores service, compatibility and state. Explicitly account for actions already taken that cannot be undone, and identify mitigation or remediation.

- Output: working telemetry, dashboards and initial alerts, operational runbooks, ownership, security and privacy safeguards, and recovery mechanisms.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 12 --step mdlc-stage-12-step-04 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 12 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 12 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 12 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
