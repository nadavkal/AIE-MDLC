---
name: mdlc-stage-15
description: Manage Stage 15 flow, dependencies, review and gate for Stage 15 — Model retirement, replacement, decommissioning and lifecycle learning
---

## Spec authority

`spec/stages/15-model-retirement-and-lifecycle-learning.md` is authoritative. Shared rules: `spec/contracts.md`; architecture and roles: `spec/architecture.md`. If the current project has no `spec/` directory, read them from `~/repos/AIE-MDLC/spec/`.
This manager contains flow, entry/exit conditions, ordering, routing and handoff requirements, not the scientific procedure.

## Objective, inputs and completion boundary

Safely withdraw a model whose continued operation is no longer justified while preserving business continuity, accountability and reusable organizational knowledge. Retirement should not be treated as merely deleting an endpoint or registry entry. Historical decisions, consumers, state, rare but critical uses, shared resources and continuing obligations may outlive the model.

Inputs include lifetime monitoring and incident evidence, production and experiment lineage, current business requirements, operational value and costs, risk assessment, contractual and retention requirements where applicable, dependencies and ownership, and information about successors or fallback options.

Distinguish three situations:

- Model replacement: the underlying business capability remains necessary, and a successor takes over. Improved predictive performance alone does not establish functional equivalence or business continuity.

- Capability retirement: the business no longer needs the predictions, downstream decisions or service. Validate that low usage does not obscure rare but critical dependencies.

- Forced withdrawal: the model is unsafe, unreliable, unjustifiably expensive or otherwise cannot continue, potentially without an approved replacement. Plan an appropriate safe fallback, manual process, abstention or controlled unavailability; do not assume immediate replacement exists.

Two separate human authorization gates govern withdrawal from production and permanent decommissioning. Prefer reversible withdrawal where feasible, followed by a case-specific period of post-retirement observation and separately authorized permanent removal. Emergencies or irreversible constraints may change the sequence or reversibility, but must be explicitly authorized, documented and reviewed; no agent may independently remove a production capability.

## Ordered step skills

1. `mdlc-stage-15-step-01` — §15.1 — Retirement qualification
2. `mdlc-stage-15-step-02` — §15.2 — Dependency and impact assessment
3. `mdlc-stage-15-step-03` — §15.3 — Transition planning
4. `mdlc-stage-15-step-04` — §15.4 — Knowledge and artifact preservation
5. `mdlc-stage-15-step-05` — §15.5 — Independent verification and first human authorization gate
6. `mdlc-stage-15-step-06` — §15.6 — Reversible withdrawal from production
7. `mdlc-stage-15-step-07` — §15.7 — Post-retirement observation and verification
8. `mdlc-stage-15-step-08` — §15.8 — Permanent decommissioning and second human authorization gate
9. `mdlc-stage-15-step-09` — §15.9 — Lifecycle retrospective and organizational learning

Execute in adaptive order per the step's own decision rules; route backward or repeat with a recorded rationale. Do not skip a step unless the stage spec permits it and the rationale is recorded.

Step outcomes: completed, repeat, return to an earlier step or stage, await information or human decision, blocked, infeasible.

## Stage 15 — Assumption and failure-mode register

- All consumers are documented: discover indirect, cached, embedded, external and rare consumers; verify through post-withdrawal observation.

- Successor performance implies functional equivalence: test contract, business semantics, state and downstream behavior independently.

- Retirement is inherently reversible: plan withdrawal separately from permanent removal, verify feasible recovery and disclose impossibility.

- Low utilization means low value: assess rare critical decisions, business commitments and risk of absence.

- Saved model weights are enough: preserve appropriate code, runtime, feature logic, data references/snapshots and decision evidence.

- All resources are exclusive to the model: map shared assets, remove only authorized unnecessary components and verify other models are unaffected.

- Responsibilities end at shutdown: assign ownership of residual effects, delayed outcomes, disputes, audit and retention obligations.

- Completion is immediate: observe for a business-specific period; validate delayed and infrequent effects.

- A replacement always exists: support forced withdrawal, fallback, human-assisted alternatives or controlled unavailability with human authorization.

- Withdrawal approval authorizes deletion: separate approval and independent verification for permanent decommissioning.

- Knowledge preservation means indefinite data retention: respect access, privacy, retention and deletion requirements; preserve only what is necessary and authorized.

- Retirement ends learning: conduct a lifecycle retrospective and feed transferable knowledge back into later projects.

## Independent review and gate

1. Assemble a limited evidence kit (task/scope, applicable rules and acceptance criteria, relevant inputs and permissions, code and artifact versions, results, known limitations) — not the full producer conversation. See `mdlc-independent-review`.
2. Launch `mdlc-reviewer` in a fresh read-only child session; record any added evidence.
3. `python3 -m mdlc review request --stage 15 --kit '<json>'`
4. `python3 -m mdlc review record --stage 15 --reviewer reviewer:<session-id> --outcome pass|changes_requested|blocked --scope '...' --inputs '...' --checks '...'`
5. `python3 -m mdlc gate check --stage 15` then `python3 -m mdlc gate complete --stage 15` only when unblocked.

Budget exhaustion or an unresolved consequential discrepancy does not waive a critical control. Human release/definition approvals are enforced by `python3 -m mdlc approve` and are outside model discretion.
