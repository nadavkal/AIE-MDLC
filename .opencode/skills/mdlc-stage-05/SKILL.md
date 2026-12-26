---
name: mdlc-stage-05
description: Manage Stage 05 flow, dependencies, review and gate for Stage 5 — Data Preparation and Experimental Dataset Design
---

## Spec authority

`spec/stages/05-data-preparation-and-experimental-dataset-design.md` is authoritative. Shared rules: `spec/contracts.md`; architecture and roles: `spec/architecture.md`. If the current project has no `spec/` directory, read them from `~/repos/AIE-MDLC/spec/`.
This manager contains flow, entry/exit conditions, ordering, routing and handoff requirements, not the scientific procedure.

## Objective

Transform discovered raw data into reproducible, validated, leakage-safe base datasets for feature engineering and modeling. Correct genuine defects while preserving potentially meaningful unusual behavior. Define the experimental unit, label construction and evaluation partitions without prematurely choosing a single dataset formulation or statistical treatment.

## Inputs

- Stage 1 business rulebook, objectives, constraints, allowed and forbidden data, business definitions and proposed target semantics.

- Stage 2 literature knowledge base, supported methods and hypotheses.

- Stage 3 data catalog, entity and lineage information, accessible raw sources and known data gaps.

- Stage 4 sampling recipes, empirical findings, quality and bias assessments, prioritized include/exclude/investigate recommendations, cohort and behavioral hypotheses.

- Intended prediction context, operational constraints and candidate business decision horizons.

## Ordered step skills

1. `mdlc-stage-05-step-01` — Execution 1 — Define the modeling observation
2. `mdlc-stage-05-step-02` — Execution 2 — Clean objectively defective data
3. `mdlc-stage-05-step-03` — Execution 3 — Filter data according to justified relevance and reliability
4. `mdlc-stage-05-step-04` — Execution 4 — Integrate sources and resolve identity
5. `mdlc-stage-05-step-05` — Execution 5 — Construct labels and targets
6. `mdlc-stage-05-step-06` — Execution 6 — Enforce temporal integrity
7. `mdlc-stage-05-step-07` — Execution 7 — Design experimental partitions
8. `mdlc-stage-05-step-08` — Execution 8 — Preserve alternative formulations
9. `mdlc-stage-05-step-09` — Execution 9 — Separate data repair from learned statistical preprocessing
10. `mdlc-stage-05-step-10` — Execution 10 — Verify production compatibility
11. `mdlc-stage-05-step-11` — Execution 11 — Implement and test the pipeline

Execute in adaptive order per the step's own decision rules; route backward or repeat with a recorded rationale. Do not skip a step unless the stage spec permits it and the rationale is recorded.

Step outcomes: completed, repeat, return to an earlier step or stage, await information or human decision, blocked, infeasible.

## Outputs and handoff

- Versioned base dataset(s) with immutable source references, stable observation identifiers and reproducible construction code.

- Data cleaning and filtering rules, decisions, reasons, before/after statistics, exclusion counts and bias assessment.

- Entity resolution and integration logic with join integrity checks and lineage.

- Label definitions, construction code, as-of cutoffs, ambiguity/censoring policies and target eligibility.

- Versioned train/validation/test split definitions and assignments, with intended generalization scenario.

- Alternative dataset formulations and documented assumptions.

- Automated validation tests, unresolved data issues, remediation proposals and independent review report.

## Feedback and completion

Return to Stage 3 when missing sources, broken instrumentation, unreliable ground truth or structural data defects cannot be resolved locally. Repeat relevant Stage 4 EDA when filtering, cleaning or joining materially alters distributions, populations or target prevalence. Return to Stage 1 when the feasible label, population or timing no longer serves the business objective; revisit Stage 2 when the formulation requires unfamiliar methods. Minor recoverable defects can remain within Stage 5. Complete only when independent review confirms integrity, reproducibility, appropriate representativeness and leakage prevention, and critical defects have been resolved or an explicitly justified limitation has been accepted.

## Independent review and gate

1. Assemble a limited evidence kit (task/scope, applicable rules and acceptance criteria, relevant inputs and permissions, code and artifact versions, results, known limitations) — not the full producer conversation. See `mdlc-independent-review`.
2. Launch `mdlc-reviewer` in a fresh read-only child session; record any added evidence.
3. `python3 -m mdlc review request --stage 5 --kit '<json>'`
4. `python3 -m mdlc review record --stage 5 --reviewer reviewer:<session-id> --outcome pass|changes_requested|blocked --scope '...' --inputs '...' --checks '...'`
5. `python3 -m mdlc gate check --stage 5` then `python3 -m mdlc gate complete --stage 5` only when unblocked.

Budget exhaustion or an unresolved consequential discrepancy does not waive a critical control. Human release/definition approvals are enforced by `python3 -m mdlc approve` and are outside model discretion.
