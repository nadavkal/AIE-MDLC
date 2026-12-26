---
name: mdlc-stage-12-step-08
description: Execute Stage 12 §12.8 — Stabilization and operational handover per spec/stages/12-productionization-and-controlled-deployment.md
---

## Spec authority

Source: `spec/stages/12-productionization-and-controlled-deployment.md`, section `## 12.8 Stabilization and operational handover` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## 12.8 Stabilization and operational handover

Confirm sufficient initial stability for the specific business case. Establish a stabilization interval and acceptance criteria commensurate with workload, risk, label availability and outcome latency. Verify that service and inference are operating, that downstream decision behavior is understood, and that costs are within justified limits.

- Confirm that observability, dashboards, alerts, incident triage, owners, runbooks, fallback and rollback are in place and usable; ensure stage 13 can monitor production from the beginning.

- Record residual risks, unresolved hypotheses, unavailable labels and delayed business outcomes, and hand over explicit monitoring obligations. Verify that responsibility and intervention authority are understood.

- Provide the release dossier: model and pipeline versions, contracts, deployment record, test and verification reports, approval, monitoring and ownership record, recovery evidence, known risks, and production acceptance status.

- Exit condition: production deployment is human-authorized and complete, initial stability has been demonstrated to the feasible extent, material risk is addressed or accepted, and ongoing monitoring is operational.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 12 --step mdlc-stage-12-step-08 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 12 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 12 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 12 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
