---
name: mdlc-stage-15-step-01
description: Execute Stage 15 §15.1 — Retirement qualification per spec/stages/15-model-retirement-and-lifecycle-learning.md
---

## Spec authority

Source: `spec/stages/15-model-retirement-and-lifecycle-learning.md`, section `## 15.1 Retirement qualification` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## 15.1 Retirement qualification

Establish whether retaining, maintaining, replacing or withdrawing the model is justified. Use the business objectives, actual and expected future value, lifetime and projected costs, performance, operational risk, availability of alternatives, viability of further improvement and continuing obligations.

- Determine whether the trigger is obsolescence, low value, unacceptable risk, recurring degradation, change in business objectives, successor approval, technical incompatibility or other documented reason. Do not infer retirement solely from low frequency of use.

- Compare feasible alternatives: continue monitoring, maintain/improve through stage 14, replace, suspend, fall back to a safe process, or fully retire the capability. Consider the costs and risks of withdrawal as well as continued operation.

- Identify rare but critical decisions, customer commitments, business dependencies and unresolved incidents. Estimate impact under normal and exceptional conditions.

- Output: retirement rationale, scenario, alternatives, expected impact, risks, urgency, ownership and recommendation.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 15 --step mdlc-stage-15-step-01 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 15 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 15 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 15 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
