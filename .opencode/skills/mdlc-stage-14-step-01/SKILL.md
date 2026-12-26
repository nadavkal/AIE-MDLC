---
name: mdlc-stage-14-step-01
description: Execute Stage 14 §14.1 — Trigger identification and intervention qualification per spec/stages/14-production-maintenance-and-controlled-improvement.md
---

## Spec authority

Source: `spec/stages/14-production-maintenance-and-controlled-improvement.md`, section `## 14.1 Trigger identification and intervention qualification` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## 14.1 Trigger identification and intervention qualification

Accept events from stage 13, critical incidents, confirmed concept drift, material data/population drift, model or business degradation, feature or pipeline problems, changes in business requirements, new data opportunities and periodic proactive improvement reviews.

- Verify that the incident or opportunity is sufficiently meaningful for intervention. Determine whether a change is persistent, seasonal, temporary, associated with a particular population, or caused by an exceptional event. Revisit the underlying measurement evidence and label quality where necessary.

- Confirm the relevant business impact, urgency, costs, risks and intervention deadline. Prioritize critical issues and coordinate potentially overlapping incidents. An operational incident may call for immediate authorized fallback or pipeline repair rather than waiting for a new model.

- Confirmed, material concept drift that warrants a new model should automatically initiate an authorized candidate-build workflow. The trigger can start retraining or re-entry into the relevant earlier stages; it never approves a replacement or bypasses evaluation. If evidence later changes, stop or adjust the workflow.

- A healthy current model may still have potential for improvement. Scheduled proactive research is justified when expected value and budget warrant it. It should not force new deployments.

- Output: qualified trigger, diagnosis and confidence, intervention objective, urgency, impact, authorization/scope, and rationale for initiating work or taking no action.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 14 --step mdlc-stage-14-step-01 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 14 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 14 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 14 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
