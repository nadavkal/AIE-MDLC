---
name: mdlc-stage-04
description: Manage Stage 04 flow, dependencies, review and gate for Stage 4 — Adaptive Raw-Data Exploratory Data Analysis (EDA)
---

## Spec authority

`spec/stages/04-adaptive-raw-data-eda.md` is authoritative. Shared rules: `spec/contracts.md`; architecture and roles: `spec/architecture.md`. If the current project has no `spec/` directory, read them from `~/repos/AIE-MDLC/spec/`.
This manager contains flow, entry/exit conditions, ordering, routing and handoff requirements, not the scientific procedure.

## Objective and rationale

Investigate what the raw data actually contains, what it represents, how observations behave, and whether it supports the scientific problems framed earlier. Generate empirical findings, hypotheses and traceable evidence-based recommendations to include, exclude, prioritize, acquire or investigate data. The user explicitly required a distinct raw-data sampling and EDA stage before preparation and feature engineering. Its central design is adaptive scientific investigation rather than a fixed checklist: observe, hypothesize, investigate, independently verify, learn and decide what to explore next. Stage 4 investigates and recommends; Stage 5 performs the justified cleaning, filtering, integration and dataset construction.

## Inputs

- Business rulebook, definition register, candidate scientific formulations, target semantics, observation and decision contexts and success criteria from Stage 1.

- Scientific knowledge base, hypothesized signals, feature/method requirements and evaluation approaches from Stage 2.

- Authorized raw-data sources and snapshots or reproducible references, catalog, entity and lineage maps, timing/availability evidence and preliminary targets, risks and known gaps from Stage 3.

- Resource budget, scientific acceptance and test-set protection policy. If no final partition is yet physically formed, establish an immutable exclusion rule or protected assignment before any target-informed analyses; Stage 5 formalizes the experimental dataset and evaluation partitions without exposing protected data.

## Ordered step skills

1. `mdlc-stage-04-step-01` — Phase 1 — Frame questions and investigation plan
2. `mdlc-stage-04-step-02` — Phase 2 — Representative, reproducible and adaptive raw-data sampling
3. `mdlc-stage-04-step-03` — Phase 3 — Univariate and field-level investigation
4. `mdlc-stage-04-step-04` — Phase 4 — Multivariate and relational analysis
5. `mdlc-stage-04-step-05` — Phase 5 — Target-aware investigation and scientific feasibility
6. `mdlc-stage-04-step-06` — Phase 6 — Hidden subpopulations, behavioral patterns and temporal stability
7. `mdlc-stage-04-step-07` — Phase 7 — Data quality, anomaly, bias and leakage investigations
8. `mdlc-stage-04-step-08` — Phase 8 — Iterative hypothesis-driven analysis and statistical rigor
9. `mdlc-stage-04-step-09` — Phase 9 — Evidence synthesis, recommended actions and Stage 5 boundary
10. `mdlc-stage-04-step-10` — Phase 10 — Independent verification and completion routing

Execute in adaptive order per the step's own decision rules; route backward or repeat with a recorded rationale. Do not skip a step unless the stage spec permits it and the rationale is recorded.

Step outcomes: completed, repeat, return to an earlier step or stage, await information or human decision, blocked, infeasible.

## EDA evidence pack contract and deliverables

- Reproducible sampling recipes with physical or logical data version references, population/eligibility, temporal and entity rules, seeds, sample sizes, weighting/selection strategy, coverage, adaptive decisions, permissions and protected-test guarantees.

- Executable analysis code or notebook and configurations, source and sample references, reproducible summaries and visualizations with units, population, time, denominators and limitations.

- Scientific findings ledger distinguishing verified observations, tentative interpretations, hypotheses, possible source defects and uncertainty. Each finding records effect, supporting analyses, possible alternative explanations, confidence, reproduction and decision relevance.

- Statistical, quality, bias, leakage, coverage, missingness, target reliability and temporal/population stability assessments. Record observed anomalies, whether defective or potentially meaningful, and evidence for that judgment.

- Prioritized data inclusion/exclusion/prioritization/acquisition/investigation matrix, with evidence, confidence, rationale, proposed alternatives, consequences and owner; no irreversible cleaning applied.

- Candidate segments, behavioral patterns, scientific hypotheses and downstream experiment suggestions. Include negative and contradictory findings.

- Gap and remediation tickets for data discovery or business clarification, including source, issue, affected decision, severity, owner, required evidence, proposed resolution and revalidation condition.

- Independent verification findings and stage completion/routing decision.

Completion is evidence-backed and auditable, not a checklist of charts. Stage 5 receives enough information to make explicit, reproducible decisions without silently altering definitions or discarding potential signals.

## Independent review and gate

1. Assemble a limited evidence kit (task/scope, applicable rules and acceptance criteria, relevant inputs and permissions, code and artifact versions, results, known limitations) — not the full producer conversation. See `mdlc-independent-review`.
2. Launch `mdlc-reviewer` in a fresh read-only child session; record any added evidence.
3. `python3 -m mdlc review request --stage 4 --kit '<json>'`
4. `python3 -m mdlc review record --stage 4 --reviewer reviewer:<session-id> --outcome pass|changes_requested|blocked --scope '...' --inputs '...' --checks '...'`
5. `python3 -m mdlc gate check --stage 4` then `python3 -m mdlc gate complete --stage 4` only when unblocked.

Budget exhaustion or an unresolved consequential discrepancy does not waive a critical control. Human release/definition approvals are enforced by `python3 -m mdlc approve` and are outside model discretion.
