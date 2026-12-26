---
name: mdlc-stage-01-step-02
description: Execute Stage 01 Phase 2 — Objective discovery and success criteria per spec/stages/01-business-discovery-and-scientific-formulation.md
---

## Spec authority

Source: `spec/stages/01-business-discovery-and-scientific-formulation.md`, section `## Phase 2 — Objective discovery and success criteria` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## Phase 2 — Objective discovery and success criteria

Identify what the business actually wants to improve, why and over what timeframe: for example retention, net revenue, profit, risk reduction or operational efficiency. Determine the existing decision process, baseline performance, relevant population, opportunity size and estimated financial impact where evidence exists. Identify feasible interventions, timing, costs, capacity, expected benefit and adverse effects. A model metric such as AUC is a scientific measure, not the business objective. Define the business KPI, baseline, target or minimum meaningful change, unit, horizon, evaluation population, comparator, constraints and trade-offs. If the business cannot specify a numerical target or causal effect yet, explicitly retain the uncertainty and the evidence or stakeholder decision needed.

For churn, predicting a departure is not necessarily the useful decision. If the business can offer retention interventions, identify whether the objective is identifying likely churners, identifying customers whose behavior can actually be changed (uplift), or optimizing the cost-benefit of intervention. These formulations require different labels, evidence and evaluation. Incremental retention benefit and intervention cost matter; a predictive association alone does not establish treatment effect.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 1 --step mdlc-stage-01-step-02 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 1 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 1 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 1 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
