---
name: mdlc-stage-15-step-05
description: Execute Stage 15 §15.5 — Independent verification and first human authorization gate per spec/stages/15-model-retirement-and-lifecycle-learning.md
---

## Spec authority

Source: `spec/stages/15-model-retirement-and-lifecycle-learning.md`, section `## 15.5 Independent verification and first human authorization gate` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## 15.5 Independent verification and first human authorization gate

Independently review business justification, alternatives, dependency and impact findings, transition/fallback, successor compatibility, migration/recovery evidence, operational owners, observation criteria and preservation plan.

- Explicitly identify unknowns, material risks, and whether they have verified mitigations or authorized residual-risk acceptance. Require remediation where mandatory continuity, privacy or safety criteria cannot be met.

- Provide a human decision-maker with evidence of the reason for retirement, expected impact, continuing obligations, transition options, recovery limitations, and consequences of withdrawal now versus continued operation.

- Obtain explicit human authorization for withdrawal from production, documenting conditions, version, scope, timing and owners. This is not authorization for permanent deletion.

- Output: independent verification record and first approval or rejection.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 15 --step mdlc-stage-15-step-05 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 15 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 15 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 15 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
