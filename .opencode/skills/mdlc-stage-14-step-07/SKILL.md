---
name: mdlc-stage-14-step-07
description: Execute Stage 14 §14.7 — Human decision and approval per spec/stages/14-production-maintenance-and-controlled-improvement.md
---

## Spec authority

Source: `spec/stages/14-production-maintenance-and-controlled-improvement.md`, section `## 14.7 Human decision and approval` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## 14.7 Human decision and approval

Present the decision-maker with a complete recommendation: original trigger, diagnosis, scope and methods, what changed and why, comparative results, business impact, costs, robustness, known regressions, uncertainties, risks and alternatives. Include experiment records, version identity, relevant data and evaluation lineage, verification status, budget and proposed deployment and recovery implications.

- The decision may be to approve a candidate for productionization, approve another justified intervention, request further data or investigation, reject the candidate, defer the change, or make no change. No-change is an acceptable outcome and must not be misrepresented as failure to complete a workflow.

- A human retains authority over approval and deployment of production models. Automatic triggers and autonomous training never imply authorization to replace production. Emergency interventions require explicit authority, logging and review; they do not create a standing permission to release model changes.

- Document the human decision, responsible owner, conditions, accepted risks if permitted, and any follow-up requirements. Production readiness remains a separate stage 12 gate even after candidate acceptance.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 14 --step mdlc-stage-14-step-07 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 14 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 14 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 14 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
