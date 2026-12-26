---
name: mdlc-stage-14-step-05
description: Execute Stage 14 §14.5 — Challenger development per spec/stages/14-production-maintenance-and-controlled-improvement.md
---

## Spec authority

Source: `spec/stages/14-production-maintenance-and-controlled-improvement.md`, section `## 14.5 Challenger development` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## 14.5 Challenger development

Execute the necessary earlier lifecycle stages identified by the re-entry plan. Development may involve pipeline changes, recalibration, feature exploration, retraining, alternative model families or full problem reframing. Reuse validated upstream artifacts when their assumptions remain valid; repeat necessary steps when invalidated.

- Train candidate models or implement non-model remedies within approved scope and budget, with reproducible code, data and configuration, version lineage, experiment metrics and records of failed approaches.

- Use comparison and stopping criteria from the plan. Seek a solution that addresses the diagnosed problem without unnecessary complexity or regression. A model may be simpler than the current one and still be the better business choice.

- Preserve unsuccessful experiments and negative results to avoid repeating work. Track resource usage and time against authorization. Escalate scope or budget changes instead of silently exceeding them.

- Keep candidate work isolated from production and maintain the existing authorized model unless a separate human-controlled response has been approved.

- Output: candidate models or alternative interventions, versioned artifacts, methodology, comparative development results and experiment history.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 14 --step mdlc-stage-14-step-05 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 14 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 14 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 14 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
