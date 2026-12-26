---
name: mdlc-stage-12-step-07
description: Execute Stage 12 §12.7 — Controlled deployment per spec/stages/12-productionization-and-controlled-deployment.md
---

## Spec authority

Source: `spec/stages/12-productionization-and-controlled-deployment.md`, section `## 12.7 Controlled deployment` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## 12.7 Controlled deployment

Execute the human-authorized deployment plan, using the appropriate release strategy rather than enforcing gradual rollout. Track version, configuration, state migrations, start/stop decisions and incident evidence.

- If supported, use shadow inference (no live decision effects), a canary, limited traffic, a restricted segment, or gradual rollout. Compare conditions and observed signals against predefined guardrails and consider sample size, feedback effects and label delays.

- If gradual release is not feasible, require the strongest feasible pre-release validation, an explicit cutover plan, verified fallback or recovery, readiness of owners and close post-release observation. A direct cutover is not permission to skip controls.

- Observe service health, data and feature validity, prediction and action patterns, business guardrails and cost. Define stopping/intervention criteria ahead of time; follow authorized recovery procedures if a guardrail is breached.

- Record results and any deviations, human decisions and recovery actions. Do not treat a technically successful release as proof of long-term business success.

- Output: deployed version and release record, observations, evidence of compliance with guardrails, and any incident or recovery record.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 12 --step mdlc-stage-12-step-07 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 12 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 12 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 12 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
