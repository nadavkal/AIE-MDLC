---
name: mdlc-stage-10
description: Manage Stage 10 flow, dependencies, review and gate for Stage 10 — Model Exploration, Training and Optimization
---

## Spec authority

`spec/stages/10-model-exploration-training-and-optimization.md` is authoritative. Shared rules: `spec/contracts.md`; architecture and roles: `spec/architecture.md`. If the current project has no `spec/` directory, read them from `~/repos/AIE-MDLC/spec/`.
This manager contains flow, entry/exit conditions, ordering, routing and handoff requirements, not the scientific procedure.

## Objective

Discover, train and optimize solutions through adaptive, scientifically rigorous and computationally efficient experimentation. Maximize business value, generalization and production feasibility; do not merely maximize a convenient validation score. Retain credible alternatives and be willing to conclude that the data cannot meet the business objective. This stage ends by training, serializing and freezing complete finalist pipelines; Stage 11 evaluates them without fitting or tuning.

## Inputs

Stage 1 business success criteria and constraints, literature knowledge, validated datasets and splits, raw and feature/target EDA, candidate feature subsets, configurable preprocessing pipelines, intended decision process, available compute, cost and production requirements.

## Ordered step skills

1. `mdlc-stage-10-step-01` — Execution 1 — Mandatory first gate — define and lock the evaluation framework
2. `mdlc-stage-10-step-02` — Execution 2 — Support broad problem formulations
3. `mdlc-stage-10-step-03` — Execution 3 — Protect experimental integrity
4. `mdlc-stage-10-step-04` — Execution 4 — Establish baselines before complex exploration
5. `mdlc-stage-10-step-05` — Execution 5 — Use cached preprocessing for fast experimentation
6. `mdlc-stage-10-step-06` — Execution 6 — Explore representative model families
7. `mdlc-stage-10-step-07` — Execution 7 — Perform joint hyperparameter optimization
8. `mdlc-stage-10-step-08` — Execution 8 — Explore training strategies
9. `mdlc-stage-10-step-09` — Execution 9 — Treat ensembling as first-class
10. `mdlc-stage-10-step-10` — Execution 10 — Diagnose training and failed experiments
11. `mdlc-stage-10-step-11` — Execution 11 — Quantify statistical reliability
12. `mdlc-stage-10-step-12` — Execution 12 — Analyze learned behavior and errors
13. `mdlc-stage-10-step-13` — Execution 13 — Run negative controls and sanity checks
14. `mdlc-stage-10-step-14` — Execution 14 — Test robustness
15. `mdlc-stage-10-step-15` — Execution 15 — Optimize decisions and calibration
16. `mdlc-stage-10-step-16` — Execution 16 — Balance multiple objectives
17. `mdlc-stage-10-step-17` — Execution 17 — Conduct adaptive scientific iteration
18. `mdlc-stage-10-step-18` — Execution 18 — Stop and assess feasibility
19. `mdlc-stage-10-step-19` — Execution 19 — Select finalists using development evidence only
20. `mdlc-stage-10-step-20` — Execution 20 — Fit a complete stateful end-to-end pipeline for each finalist
21. `mdlc-stage-10-step-21` — Execution 21 — Verify equivalence, serialize and freeze
22. `mdlc-stage-10-step-22` — Execution 22 — Manage experiments and independently verify

Execute in adaptive order per the step's own decision rules; route backward or repeat with a recorded rationale. Do not skip a step unless the stage spec permits it and the rationale is recorded.

Step outcomes: completed, repeat, return to an earlier step or stage, await information or human decision, blocked, infeasible.

## Preprocessing cache and final fit: implementation boundary

Experimentation mode and final-artifact mode intentionally differ. During experimentation, fit each learned preprocessor once for each compatible fold and configuration; run many estimator-only trials against those immutable transformed arrays. Cache keys should include dataset and split version, fold/training membership, feature subset or compatible dependencies, preprocessing implementation/version and parameters, and any learned target-dependent processing inputs and seeds. Cache entries contain or reference fitted fold-local state, transformed training and validation data, shape/lineage metadata and validation checks. Never reuse state across incompatible partitions; invalidate derived entries after upstream changes. This is a proposed concrete cache contract derived from the agreed requirement, not a chosen storage technology.

In final-artifact mode, discard reliance on experimental caches as the production interface. Refit the selected complete estimator pipeline from an unfitted configuration on allowed development data and freeze the resulting state. The end-to-end fit is performed before independent evaluation. An optional later refit on additional data would create a new artifact and cannot automatically inherit the frozen artifact’s independent validation claim. Deployment policy is governed by Stages 12–15.

## Outputs and handoff

- Versioned and independently validated evaluation framework.

- Reusable fold-specific preprocessing caches, transformed data and cache integrity/equivalence checks.

- Complete experiment, hyperparameter and ensemble search history; scientific hypotheses and failure diagnoses.

- Model comparison and statistical confidence, explainability, error, calibration, robustness and operational cost reports.

- Ranked candidate solutions with meaningful trade-offs and fully fitted, serialized, frozen end-to-end finalist pipelines (or documented infeasibility/insufficient evidence).

- Business feasibility assessment, upstream recommendations and independent review record.

## Feedback and completion

Loop to Stage 1 for metric/objective misalignment; Stage 2 for unfamiliar techniques; Stage 3 or 5 when sources, data quality, label construction or available information limit performance; Stage 4/7 for unexplained patterns; Stage 6 for missing signals; Stage 8/9 for alternative subsets or preprocessing. Re-run affected evaluations after revisions and invalidate incompatible caches. Complete when independent review confirms that promising approaches were sufficiently explored within budget, improvements over baselines are justified or limitations documented, frozen artifacts are reproducible and ready for Stage 11, and the independent test has not been accessed.

## Independent review and gate

1. Assemble a limited evidence kit (task/scope, applicable rules and acceptance criteria, relevant inputs and permissions, code and artifact versions, results, known limitations) — not the full producer conversation. See `mdlc-independent-review`.
2. Launch `mdlc-reviewer` in a fresh read-only child session; record any added evidence.
3. `python3 -m mdlc review request --stage 10 --kit '<json>'`
4. `python3 -m mdlc review record --stage 10 --reviewer reviewer:<session-id> --outcome pass|changes_requested|blocked --scope '...' --inputs '...' --checks '...'`
5. `python3 -m mdlc gate check --stage 10` then `python3 -m mdlc gate complete --stage 10` only when unblocked.

Budget exhaustion or an unresolved consequential discrepancy does not waive a critical control. Human release/definition approvals are enforced by `python3 -m mdlc approve` and are outside model discretion.
