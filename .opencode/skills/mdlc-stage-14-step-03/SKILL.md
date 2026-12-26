---
name: mdlc-stage-14-step-03
description: Execute Stage 14 §14.3 — Experimentation planning and coordination per spec/stages/14-production-maintenance-and-controlled-improvement.md
---

## Spec authority

Source: `spec/stages/14-production-maintenance-and-controlled-improvement.md`, section `## 14.3 Experimentation planning and coordination` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## 14.3 Experimentation planning and coordination

Create a bounded experiment plan before running candidate development. State the business problem, supporting diagnosis, competing hypotheses, alternatives, acceptance criteria, intended deliverables, constraints, authorized scope, computation and financial budget, and stopping conditions.

- Define minimum meaningful net improvement and mandatory guardrails ahead of evaluation. Specify comparison baselines, fresh validation and test windows, historical backtests, critical segments, error tradeoffs and operational constraints.

- Prefer simpler, lower-risk interventions when comparable business value is achievable. More complex features, ensembles or architectures must justify increased cost, latency, failure risk and maintenance effort.

- Use explicit stopping rules and budget tracking. Stop or escalate if evidence is insufficient, cost exceeds scope, promising approaches plateau, the trigger is no longer valid or meaningful improvement cannot be demonstrated. Avoid unbounded experiments or repeated tuning against the same holdout.

- Maintain a centralized registry of incidents, investigations, datasets, experiments, model versions, proposed production changes and decisions. Combine related triggers, prioritize competing efforts, prevent redundant or incompatible work, and establish the current production comparator.

- Handle concurrent workflows by rechecking the production baseline and compatibility before approval. A candidate developed against an outdated champion may require reevaluation. Keep the system's version identity explicit.

- Output: experiment plan, authorized budget and scope, reproducible evaluation protocol, prioritization and coordination record.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 14 --step mdlc-stage-14-step-03 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 14 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 14 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 14 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
