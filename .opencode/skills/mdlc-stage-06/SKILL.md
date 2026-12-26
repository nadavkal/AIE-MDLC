---
name: mdlc-stage-06
description: Manage Stage 06 flow, dependencies, review and gate for Stage 6 — Feature Generation and Representation Design
---

## Spec authority

`spec/stages/06-feature-generation-and-representation-design.md` is authoritative. Shared rules: `spec/contracts.md`; architecture and roles: `spec/architecture.md`. If the current project has no `spec/` directory, read them from `~/repos/AIE-MDLC/spec/`.
This manager contains flow, entry/exit conditions, ordering, routing and handoff requirements, not the scientific procedure.

## Objective

Generate the widest practical diversity of meaningful candidate features before predictive selection. Broad generation is deliberate: a weak individual signal may be highly valuable in combination with another feature. Optimize for coverage and meaningful novelty, not predictive score or a single favored model. Do not confuse systematic breadth with unbounded brute-force feature spam.

## Inputs

Validated base datasets and split definitions, business knowledge and definitions, literature knowledge base, raw-data EDA findings, permitted data and production/computational constraints.

## Ordered step skills

1. `mdlc-stage-06-step-01` — Execution 1 — Plan generation systematically
2. `mdlc-stage-06-step-02` — Execution 2 — Generate multiple levels of representation
3. `mdlc-stage-06-step-03` — Execution 3 — Generate broad statistical and behavioral families
4. `mdlc-stage-06-step-04` — Execution 4 — Combine automated synthesis with creative research
5. `mdlc-stage-06-step-05` — Execution 5 — Support different representation types
6. `mdlc-stage-06-step-06` — Execution 6 — Define the feature catalog as features are created
7. `mdlc-stage-06-step-07` — Execution 7 — Enforce point-in-time and leakage safety as hard gates
8. `mdlc-stage-06-step-08` — Execution 8 — Manage computation and dependencies
9. `mdlc-stage-06-step-09` — Execution 9 — Perform implementation verification
10. `mdlc-stage-06-step-10` — Execution 10 — Stop generation based on coverage, diversity, diminishing novelty and budget

Execute in adaptive order per the step's own decision rules; route backward or repeat with a recorded rationale. Do not skip a step unless the stage spec permits it and the rationale is recorded.

Step outcomes: completed, repeat, return to an earlier step or stage, await information or human decision, blocked, infeasible.

## Outputs and handoff

- Versioned, extensible feature generation pipeline with reusable intermediates and dependency graph.

- Comprehensive candidate feature catalog and family definitions, data lineage, availability rules and generation rationale.

- Candidate feature datasets (or reproducible materialization recipes), aligned to the base observation grain and split assignments.

- Leakage and correctness tests, cost and production feasibility estimates, unresolved dependencies and independent review findings.

- Coverage assessment and deferred feature generation hypotheses.

## Feedback and completion

Return to Stage 2 for unfamiliar approaches or transferable techniques; to Stage 3 for new data or instrumentation; to Stage 5 for representation or base dataset defects. Stage 7 EDA, Stage 8 selection and Stage 10 model error analysis can all trigger new families or alternative representations. Complete after independent review confirms broad meaningful coverage, correctness and point-in-time safety within budget. Do not eliminate features solely for weak solo signal.

## Independent review and gate

1. Assemble a limited evidence kit (task/scope, applicable rules and acceptance criteria, relevant inputs and permissions, code and artifact versions, results, known limitations) — not the full producer conversation. See `mdlc-independent-review`.
2. Launch `mdlc-reviewer` in a fresh read-only child session; record any added evidence.
3. `python3 -m mdlc review request --stage 6 --kit '<json>'`
4. `python3 -m mdlc review record --stage 6 --reviewer reviewer:<session-id> --outcome pass|changes_requested|blocked --scope '...' --inputs '...' --checks '...'`
5. `python3 -m mdlc gate check --stage 6` then `python3 -m mdlc gate complete --stage 6` only when unblocked.

Budget exhaustion or an unresolved consequential discrepancy does not waive a critical control. Human release/definition approvals are enforced by `python3 -m mdlc approve` and are outside model discretion.
