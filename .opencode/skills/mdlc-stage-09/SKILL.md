---
name: mdlc-stage-09
description: Manage Stage 09 flow, dependencies, review and gate for Stage 9 — Automated Feature Preprocessing and Pipeline Construction
---

## Spec authority

`spec/stages/09-automated-preprocessing-and-pipeline-construction.md` is authoritative. Shared rules: `spec/contracts.md`; architecture and roles: `spec/architecture.md`. If the current project has no `spec/` directory, read them from `~/repos/AIE-MDLC/spec/`.
This manager contains flow, entry/exit conditions, ordering, routing and handoff requirements, not the scientific procedure.

## Objective

Construct reproducible, leakage-safe and production-ready candidate preprocessing configurations automatically from selected raw feature columns, their semantic meaning, distributions and operational requirements. Build the first portion of a scikit-learn-style pipeline; do not choose the final configuration solely from distributions. Model-dependent transformations must remain alternatives for joint evaluation.

## Inputs

Candidate feature subsets, feature catalog, Feature and Target EDA findings, target definitions, development split rules, candidate estimator families and production constraints.

## Ordered step skills

1. `mdlc-stage-09-step-01` — Execution 1 — Identify semantic types before selecting transforms
2. `mdlc-stage-09-step-02` — Execution 2 — Handle empty, invalid and missing values
3. `mdlc-stage-09-step-03` — Execution 3 — Select candidate numerical treatments
4. `mdlc-stage-09-step-04` — Execution 4 — Handle outliers and unusual values conservatively
5. `mdlc-stage-09-step-05` — Execution 5 — Encode categorical features
6. `mdlc-stage-09-step-06` — Execution 6 — Route free text separately from categorical strings
7. `mdlc-stage-09-step-07` — Execution 7 — Support specialized representations
8. `mdlc-stage-09-step-08` — Execution 8 — Handle targets separately
9. `mdlc-stage-09-step-09` — Execution 9 — Define out-of-sample policies for every semantic type
10. `mdlc-stage-09-step-10` — Execution 10 — Construct configurable scikit-learn Pipeline/ColumnTransformer components
11. `mdlc-stage-09-step-11` — Execution 11 — Manage representation size and cost
12. `mdlc-stage-09-step-12` — Execution 12 — Enforce leakage and state consistency
13. `mdlc-stage-09-step-13` — Execution 13 — Validate the pipeline
14. `mdlc-stage-09-step-14` — Execution 14 — Independently review type inference, transformation choices, data leakage, implementation, production viability and unexpected-input policy

Execute in adaptive order per the step's own decision rules; route backward or repeat with a recorded rationale. Do not skip a step unless the stage spec permits it and the rationale is recorded.

Step outcomes: completed, repeat, return to an earlier step or stage, await information or human decision, blocked, infeasible.

## Outputs and handoff

- Versioned configurable scikit-learn-compatible preprocessing pipeline templates; recommended defaults and justified search space.

- Semantic feature-type catalog, feature-to-transformed-column lineage and decision rationale.

- Missing-value, unknown-category, out-of-range, text and schema fallback/rejection policies.

- Target transformation specifications; compatibility and cost assessments.

- Automated unit, integration, serialization, historical and synthetic stress tests; independent review findings.

## Feedback and completion

Return to Stage 6 for new representations, Stage 7 for statistical anomalies, Stage 8 for selection after substantial transformed-feature expansion, or Stage 5 for structural data issues. Complete when independent verification confirms reproducibility, leakage safety, model compatibility, feasible computation and robust out-of-sample behavior. Definitive fitted production state is assembled during Stage 10; no independent test data is used here.

## Independent review and gate

1. Assemble a limited evidence kit (task/scope, applicable rules and acceptance criteria, relevant inputs and permissions, code and artifact versions, results, known limitations) — not the full producer conversation. See `mdlc-independent-review`.
2. Launch `mdlc-reviewer` in a fresh read-only child session; record any added evidence.
3. `python3 -m mdlc review request --stage 9 --kit '<json>'`
4. `python3 -m mdlc review record --stage 9 --reviewer reviewer:<session-id> --outcome pass|changes_requested|blocked --scope '...' --inputs '...' --checks '...'`
5. `python3 -m mdlc gate check --stage 9` then `python3 -m mdlc gate complete --stage 9` only when unblocked.

Budget exhaustion or an unresolved consequential discrepancy does not waive a critical control. Human release/definition approvals are enforced by `python3 -m mdlc approve` and are outside model discretion.
