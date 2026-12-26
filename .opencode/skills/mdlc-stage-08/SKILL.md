---
name: mdlc-stage-08
description: Manage Stage 08 flow, dependencies, review and gate for Stage 8 — Feature Selection and Optimization
---

## Spec authority

`spec/stages/08-feature-selection-and-optimization.md` is authoritative. Shared rules: `spec/contracts.md`; architecture and roles: `spec/architecture.md`. If the current project has no `spec/` directory, read them from `~/repos/AIE-MDLC/spec/`.
This manager contains flow, entry/exit conditions, ordering, routing and handoff requirements, not the scientific procedure.

## Objective

Identify robust, complementary, economical feature subsets that maximize generalizable predictive value while minimizing unnecessary dependencies and complexity. The primary algorithm is iterative backward elimination with early stopping. It is a model-aware, budget-conscious search, not a definitive commitment to one model or subset. Retain several candidate subsets for joint optimization in Stage 10.

## Inputs

Feature datasets and catalog, Stage 7 feature/target/entity analyses, candidate tasks and targets, observation/split definitions, business success criteria, provisional evaluation metrics, production requirements, resource limits and feature acquisition costs.

## Ordered step skills

1. `mdlc-stage-08-step-01` — Execution 1 — Apply a cheap initial elimination pass
2. `mdlc-stage-08-step-02` — Execution 2 — Establish comparison baselines
3. `mdlc-stage-08-step-03` — Execution 3 — Establish nested, leakage-safe experimental design
4. `mdlc-stage-08-step-04` — Execution 4 — Run iterative backward elimination
5. `mdlc-stage-08-step-05` — Execution 5 — Implement patience and recovery
6. `mdlc-stage-08-step-06` — Execution 6 — Investigate feature dominance
7. `mdlc-stage-08-step-07` — Execution 7 — Reduce the greediness of a single elimination path
8. `mdlc-stage-08-step-08` — Execution 8 — Diversify models and importance methods
9. `mdlc-stage-08-step-09` — Execution 9 — Protect rare signals and entity fairness
10. `mdlc-stage-08-step-10` — Execution 10 — Optimize multiple objectives
11. `mdlc-stage-08-step-11` — Execution 11 — Preserve diversity among finalists
12. `mdlc-stage-08-step-12` — Execution 12 — Independently verify methodology, leakage safeguards, elimination rationale, confidence, stability and comparison with baselines

Execute in adaptive order per the step's own decision rules; route backward or repeat with a recorded rationale. Do not skip a step unless the stage spec permits it and the rationale is recorded.

Step outcomes: completed, repeat, return to an earlier step or stage, await information or human decision, blocked, infeasible.

## Algorithm contract (conceptual)

- Initialize eligible set S after fold-local quality filtering. Initialize experiment history, checkpoints and configurable patience (default 10). Evaluate all-feature and simple selection baselines.

- For each elimination path: obtain fold-local rankings using models trained only on inner training partitions; use inner validation results to evaluate the selection procedure. When producing a final subset from development data, aggregate compatible rankings using development evidence without consulting outer assessment data for adaptive changes.

- Propose removal of a batch of lowest-importance features; optionally perform dominance ablations, family ablations or recovery rounds. Retrain, measure score and uncertainty on the same inner validation design. Save the feature set, model, configuration, importance, costs and metrics.

- Retain checkpoints for practically meaningful predictive improvement and for statistically comparable but simpler/cheaper candidates. Reset patience only on predefined meaningful improvement; otherwise increment it. Allow a configured period of non-improving exploration. Stop at patience, resource limit or search exhaustion.

- Evaluate the completed selection process in outer development folds. Compare alternative procedures and baseline strategies with comparable data and metrics. Preserve final untouched test data. Emit ranked candidate subsets and complete decisions, not an independently accepted production model.

## Outputs and handoff

- Versioned selection workflow and configurations; complete elimination, ablation, recovery and ranking history.

- Baseline comparison and feature/family importance and selection stability reports.

- Dominance analysis, leakage findings and documented rare-feature exceptions.

- Candidate feature subsets optimized for accuracy, robustness, and efficiency, with uncertainty and estimated production dependencies/costs.

- Recommendations for feature redesign, further experiments and independent review findings.

## Feedback and completion

Return to Stage 6 for alternative representations and promising missing families; Stage 7 for unexpected relationships, instability or entity skew; Stage 5 or 3 for structural defects or availability/leakage issues; Stage 1 or 2 when task assumptions or scientific methods need reconsideration. Complete when independent verification confirms a justified performance/stability/complexity/cost balance within budget. Leave definitive feature subset choice to Stage 10; feature selection must remain compatible with the model family and evaluation framework.

## Independent review and gate

1. Assemble a limited evidence kit (task/scope, applicable rules and acceptance criteria, relevant inputs and permissions, code and artifact versions, results, known limitations) — not the full producer conversation. See `mdlc-independent-review`.
2. Launch `mdlc-reviewer` in a fresh read-only child session; record any added evidence.
3. `python3 -m mdlc review request --stage 8 --kit '<json>'`
4. `python3 -m mdlc review record --stage 8 --reviewer reviewer:<session-id> --outcome pass|changes_requested|blocked --scope '...' --inputs '...' --checks '...'`
5. `python3 -m mdlc gate check --stage 8` then `python3 -m mdlc gate complete --stage 8` only when unblocked.

Budget exhaustion or an unresolved consequential discrepancy does not waive a critical control. Human release/definition approvals are enforced by `python3 -m mdlc approve` and are outside model discretion.
