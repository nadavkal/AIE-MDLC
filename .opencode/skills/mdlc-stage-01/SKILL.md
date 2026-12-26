---
name: mdlc-stage-01
description: Manage Stage 01 flow, dependencies, review and gate for Stage 1 — Business Discovery and Scientific Problem Formulation
---

## Spec authority

`spec/stages/01-business-discovery-and-scientific-formulation.md` is authoritative. Shared rules: `spec/contracts.md`; architecture and roles: `spec/architecture.md`. If the current project has no `spec/` directory, read them from `~/repos/AIE-MDLC/spec/`.
This manager contains flow, entry/exit conditions, ordering, routing and handoff requirements, not the scientific procedure.

## Objective and rationale

Translate a real business need into one or more well-defined, scientifically investigable problems without prematurely choosing a dataset, model or method. Start with the business rather than the data. Establish what constitutes a useful decision, which outcomes matter, what actions are possible and what constraints govern the work. Feasibility is tested in later stages; do not require proof of solvability at this point.

## Inputs

- Initial business need, project sponsor or accountable owner, available company knowledge, product and process documentation, current decisions and metrics.

- Relevant policies, privacy, security and compliance boundaries, operational constraints and existing project decisions.

- Existing evidence and stakeholder knowledge, including gaps or conflicting definitions. A dataset is not required to begin business framing.

## Ordered step skills

1. `mdlc-stage-01-step-01` — Phase 1 — Business understanding
2. `mdlc-stage-01-step-02` — Phase 2 — Objective discovery and success criteria
3. `mdlc-stage-01-step-03` — Phase 3 — Governing project rulebook
4. `mdlc-stage-01-step-04` — Phase 4 — Versioned business definition discovery
5. `mdlc-stage-01-step-05` — Phase 5 — Problem decomposition
6. `mdlc-stage-01-step-06` — Phase 6 — Scientific problem formulation
7. `mdlc-stage-01-step-07` — Phase 7 — Independent verification and business approval

Execute in adaptive order per the step's own decision rules; route backward or repeat with a recorded rationale. Do not skip a step unless the stage spec permits it and the rationale is recorded.

Step outcomes: completed, repeat, return to an earlier step or stage, await information or human decision, blocked, infeasible.

## Deliverables and acceptance gate

- Structured business context with entity/process/decision map, baseline and business facts with sources.

- Governing business rulebook with rule IDs, restrictions, rationale, evidence, version and approvals.

- Versioned business definition register, context-specific examples and open questions.

- Prioritized portfolio of candidate scientific formulations and subproblems, each with business linkage, target semantics, unit, horizon, hypotheses, constraints and feasibility questions.

- Business success and evaluation framework: KPIs, baselines, comparators, anticipated interventions and costs, operational constraints, scientific evaluation candidates and uncertainty.

- Independent review verdict, approval log, decision record and handoff questions for literature review.

Completion requires explicit governing objectives and definitions, documented rulebook and priorities, testable candidate formulations, decision owners and independent review. Material ambiguities that change the objective, label, permissions or evaluation block progression. Lack of proven data availability does not block Stage 2; document it as a discovery question. Reopen Stage 1 if literature, data discovery or EDA reveals a more appropriate formulation, infeasible outcome, contradictory definitions, materially different population or unavailable decision-time data. Only approved material changes replace the baseline.

## Independent review and gate

1. Assemble a limited evidence kit (task/scope, applicable rules and acceptance criteria, relevant inputs and permissions, code and artifact versions, results, known limitations) — not the full producer conversation. See `mdlc-independent-review`.
2. Launch `mdlc-reviewer` in a fresh read-only child session; record any added evidence.
3. `python3 -m mdlc review request --stage 1 --kit '<json>'`
4. `python3 -m mdlc review record --stage 1 --reviewer reviewer:<session-id> --outcome pass|changes_requested|blocked --scope '...' --inputs '...' --checks '...'`
5. `python3 -m mdlc gate check --stage 1` then `python3 -m mdlc gate complete --stage 1` only when unblocked.

Budget exhaustion or an unresolved consequential discrepancy does not waive a critical control. Human release/definition approvals are enforced by `python3 -m mdlc approve` and are outside model discretion.
