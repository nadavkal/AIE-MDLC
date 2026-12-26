---
name: mdlc-stage-15-step-09
description: Execute Stage 15 §15.9 — Lifecycle retrospective and organizational learning per spec/stages/15-model-retirement-and-lifecycle-learning.md
---

## Spec authority

Source: `spec/stages/15-model-retirement-and-lifecycle-learning.md`, section `## 15.9 Lifecycle retrospective and organizational learning` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## 15.9 Lifecycle retrospective and organizational learning

Retirement closes the model's active lifecycle, but the knowledge derived from that lifecycle should inform future projects. Compare the original business problem, hypotheses, assumptions, targets and expected value with the actual lifetime performance, realized business outcomes, costs and maintenance effort.

- Assess model and system performance over time, population and concept changes, monitoring effectiveness, incident detection and recovery, experiment outcomes, adoption, economics, reliability and realized versus expected business value. Explain uncertainty where historical measurement is incomplete or impact cannot be attributed confidently.

- Identify which features, approaches, architectural choices, metrics and diagnostic relationships worked; which experiments failed; what assumptions were wrong; what unseen risks appeared; what was costly or complex; and which decisions improved or harmed outcomes.

- Translate findings into reusable lessons: improved business-framing questions, data discovery and validation checks, feature strategies, evaluation and regression tests, monitoring baselines and diagnostic paths, cost and operational estimates, risk registers and deployment/retirement playbooks.

- Preserve knowledge with appropriate ownership and access, and make it available as an input to future model-development workflows. Avoid treating a context-specific result as universally applicable without evidence.

- Exit condition: business continuity verified; unnecessary assets removed or explicitly controlled; remaining obligations assigned; retention and deletion addressed; reusable evidence and knowledge preserved. Long-lived historical responsibilities may remain after closure.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 15 --step mdlc-stage-15-step-09 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 15 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 15 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 15 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
