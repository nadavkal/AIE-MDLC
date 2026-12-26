---
name: mdlc-stage-12
description: Manage Stage 12 flow, dependencies, review and gate for Stage 12 — Productionization and controlled deployment
---

## Spec authority

`spec/stages/12-productionization-and-controlled-deployment.md` is authoritative. Shared rules: `spec/contracts.md`; architecture and roles: `spec/architecture.md`. If the current project has no `spec/` directory, read them from `~/repos/AIE-MDLC/spec/`.
This manager contains flow, entry/exit conditions, ordering, routing and handoff requirements, not the scientific procedure.

## Objective, inputs and completion boundary

Transform the accepted model into a reproducible, secure, integrated, observable, resilient and economically viable production capability. Offline acceptance in stage 11 validates the model in its evaluation context; stage 12 validates the entire real production system and business decision flow. Passing stage 11 is necessary, but not sufficient, for production acceptance.

Inputs include the accepted model artifact, preprocessing and feature pipelines, schema, training and evaluation evidence, version and lineage records, target and evaluation definitions, business constraints, data availability assumptions, and any relevant deployment restrictions. Confirm which upstream assumptions remain valid in production. A model is not presumed production-ready merely because its offline metrics are strong.

Stage 12 ends only when the authorized release has been executed, demonstrated sufficient initial stability against agreed criteria, and handed over to stage 13 with the required monitoring, ownership, recovery procedures and evidence. Long-term monitoring and improvement belong to stages 13 and 14. For delayed outcomes, initial stability may be established only for observable guardrails; unresolved longer-term performance remains recorded and monitored, not represented as verified.

## Ordered step skills

1. `mdlc-stage-12-step-01` — §12.1 — Production context discovery
2. `mdlc-stage-12-step-02` — §12.2 — Production architecture and deployment design
3. `mdlc-stage-12-step-03` — §12.3 — Production implementation
4. `mdlc-stage-12-step-04` — §12.4 — Operational safeguards
5. `mdlc-stage-12-step-05` — §12.5 — Production readiness testing
6. `mdlc-stage-12-step-06` — §12.6 — Independent verification and production release approval
7. `mdlc-stage-12-step-07` — §12.7 — Controlled deployment
8. `mdlc-stage-12-step-08` — §12.8 — Stabilization and operational handover

Execute in adaptive order per the step's own decision rules; route backward or repeat with a recorded rationale. Do not skip a step unless the stage spec permits it and the rationale is recorded.

Step outcomes: completed, repeat, return to an earlier step or stage, await information or human decision, blocked, infeasible.

## Stage 12 — Assumption and failure-mode register

- Offline performance transfers to production: challenge with contextual discovery, serving parity, integration tests and realistic traffic. Unknown long-term outcomes remain stage 13 obligations.

- Real-time, stateless serving is universal: test the actual architecture, state, data timing and dependencies; support batch, edge, embedded and human-assisted modes.

- Infrastructure exists: discover and build missing serving, integration and telemetry capabilities.

- Ground truth is promptly available: define lag, coverage, proxies and unresolved risks; do not confuse proxies with actual quality.

- Prior model provides fallback: verify whether it exists or devise a safe alternative; test state and downstream recovery.

- Predictions do not influence future data: map feedback effects and resulting label availability.

- Technical stability proves business value: require decision-level and economic validation.

- Deployment can always be gradual or automated: use feasible release methods and human approval; an immediate cutover still requires controls.

- Versions will remain compatible: explicitly verify schemas, pipelines, model interfaces and consumers.

- Shared code guarantees training-serving parity: validate actual values, timing, freshness and missingness in production.

- Silent failures will be visible: design diagnostic evidence and outcome monitoring from day one.

- Rare events and unusual populations can be ignored: test extreme loads, cold starts, failure scenarios and vulnerable/critical segments.

- Rollback undoes every effect: verify model and application recovery separately from already-triggered decisions.

- Someone will accept the risk: assign actual authority, obtain explicit acceptance and retain independent evidence.

## Independent review and gate

1. Assemble a limited evidence kit (task/scope, applicable rules and acceptance criteria, relevant inputs and permissions, code and artifact versions, results, known limitations) — not the full producer conversation. See `mdlc-independent-review`.
2. Launch `mdlc-reviewer` in a fresh read-only child session; record any added evidence.
3. `python3 -m mdlc review request --stage 12 --kit '<json>'`
4. `python3 -m mdlc review record --stage 12 --reviewer reviewer:<session-id> --outcome pass|changes_requested|blocked --scope '...' --inputs '...' --checks '...'`
5. `python3 -m mdlc gate check --stage 12` then `python3 -m mdlc gate complete --stage 12` only when unblocked.

Budget exhaustion or an unresolved consequential discrepancy does not waive a critical control. Human release/definition approvals are enforced by `python3 -m mdlc approve` and are outside model discretion.
