---
name: mdlc-stage-07
description: Manage Stage 07 flow, dependencies, review and gate for Stage 7 — Feature and Target Exploratory Data Analysis
---

## Spec authority

`spec/stages/07-feature-and-target-eda.md` is authoritative. Shared rules: `spec/contracts.md`; architecture and roles: `spec/architecture.md`. If the current project has no `spec/` directory, read them from `~/repos/AIE-MDLC/spec/`.
This manager contains flow, entry/exit conditions, ordering, routing and handoff requirements, not the scientific procedure.

## Objective

Understand the generated feature space, target and underlying populations before feature selection and modeling. Discover deficiencies and new hypotheses, not a definitive reduced feature subset. Separate verified empirical observations, plausible hypotheses requiring experiments, and potential data or implementation defects.

## Inputs

Validated feature datasets and catalog, target definitions, modeling grain, split design, business framing, literature findings and raw-data EDA. Use development data exclusively; preserve the independent test set untouched.

## Ordered step skills

1. `mdlc-stage-07-step-01` — Execution 1 — Analyze the target first
2. `mdlc-stage-07-step-02` — Execution 2 — Analyze entity representation explicitly
3. `mdlc-stage-07-step-03` — Execution 3 — Perform univariate analysis
4. `mdlc-stage-07-step-04` — Execution 4 — Perform multivariate analysis
5. `mdlc-stage-07-step-05` — Execution 5 — Investigate feature–target relationships
6. `mdlc-stage-07-step-06` — Execution 6 — Examine missingness as a signal
7. `mdlc-stage-07-step-07` — Execution 7 — Assess temporal stability whenever a valid time field exists
8. `mdlc-stage-07-step-08` — Execution 8 — Analyze populations and robustness
9. `mdlc-stage-07-step-09` — Execution 9 — Apply statistical safeguards
10. `mdlc-stage-07-step-10` — Execution 10 — Identify improvement opportunities
11. `mdlc-stage-07-step-11` — Execution 11 — Conduct independent verification

Execute in adaptive order per the step's own decision rules; route backward or repeat with a recorded rationale. Do not skip a step unless the stage spec permits it and the rationale is recorded.

Step outcomes: completed, repeat, return to an earlier step or stage, await information or human decision, blocked, infeasible.

## Outputs and handoff

- Reproducible EDA code, sampling rules, statistics and visualizations.

- Target quality, label reliability, target distribution and alternative-formulation report.

- Feature distributions and family analysis, dependencies, conditional associations and leakage warnings.

- Entity representation, effective sample size, concentration, coverage and population bias reports.

- Temporal stability, drift, robustness and train–production consistency assessments.

- Prioritized findings (severity, confidence, evidence type), transformation candidates, further generation hypotheses and model experiments.

- Confirmed defects, upstream gap/remediation tickets and independent review.

## Feedback and completion

Return to Stage 6 for new or redesigned features, Stage 5 for label or dataset construction problems, Stage 3 for missing data and unreliable instrumentation, Stage 2 for unfamiliar phenomena or methods, and Stage 1 when the target is not aligned with the business. Resolve confirmed leakage and critical defects before proceeding. Complete when independent review confirms sufficient understanding of target, population and feature space. Weak individual signal, redundancy or temporal instability are ordinarily experimental questions, not automatic rejection criteria; confirmed defective or prohibited features may be repaired or excluded with evidence.

## Independent review and gate

1. Assemble a limited evidence kit (task/scope, applicable rules and acceptance criteria, relevant inputs and permissions, code and artifact versions, results, known limitations) — not the full producer conversation. See `mdlc-independent-review`.
2. Launch `mdlc-reviewer` in a fresh read-only child session; record any added evidence.
3. `python3 -m mdlc review request --stage 7 --kit '<json>'`
4. `python3 -m mdlc review record --stage 7 --reviewer reviewer:<session-id> --outcome pass|changes_requested|blocked --scope '...' --inputs '...' --checks '...'`
5. `python3 -m mdlc gate check --stage 7` then `python3 -m mdlc gate complete --stage 7` only when unblocked.

Budget exhaustion or an unresolved consequential discrepancy does not waive a critical control. Human release/definition approvals are enforced by `python3 -m mdlc approve` and are outside model discretion.
