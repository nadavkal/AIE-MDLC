---
name: mdlc-stage-14
description: Manage Stage 14 flow, dependencies, review and gate for Stage 14 — Production maintenance, adaptive learning and controlled model improvement
---

## Spec authority

`spec/stages/14-production-maintenance-and-controlled-improvement.md` is authoritative. Shared rules: `spec/contracts.md`; architecture and roles: `spec/architecture.md`. If the current project has no `spec/` directory, read them from `~/repos/AIE-MDLC/spec/`.
This manager contains flow, entry/exit conditions, ordering, routing and handoff requirements, not the scientific procedure.

## Objective, inputs and operating boundary

Maintain and improve the production model's business value through evidence-driven, controlled and independently verified interventions. This stage is a recurring, event-driven research and improvement loop, not a simplistic scheduled retraining function. It may also initiate proactive, scheduled challenger development even when the current production model appears healthy.

Inputs include stage 13 incidents and diagnosis, evidence and uncertainty, current model and pipeline lineage, business requirements, evaluation criteria, available labels and data, drift analysis, version registry, production risks and operational constraints. Proactive opportunities may arise from new data, new methods or business changes. The stage determines whether to intervene and which development work must be repeated. It can return a candidate model or non-model intervention, request additional data, recommend rollback/fallback, revise the problem via earlier stages, or conclude that no change is justified.

The agent may autonomously investigate, prepare training data, develop, retrain, evaluate and present candidates within explicitly authorized scope and compute/financial budget. Human decision-makers retain approval and control over production deployment. Stage 14 does not directly replace a production model: approved changes return to stage 12 for the appropriate production readiness checks and human-authorized release.

## Ordered step skills

1. `mdlc-stage-14-step-01` — §14.1 — Trigger identification and intervention qualification
2. `mdlc-stage-14-step-02` — §14.2 — Intervention strategy and diagnosis-driven lifecycle re-entry
3. `mdlc-stage-14-step-03` — §14.3 — Experimentation planning and coordination
4. `mdlc-stage-14-step-04` — §14.4 — Adaptive data preparation
5. `mdlc-stage-14-step-05` — §14.5 — Challenger development
6. `mdlc-stage-14-step-06` — §14.6 — Comprehensive independent evaluation
7. `mdlc-stage-14-step-07` — §14.7 — Human decision and approval
8. `mdlc-stage-14-step-08` — §14.8 — Lifecycle reintegration, closure and learning

Execute in adaptive order per the step's own decision rules; route backward or repeat with a recorded rationale. Do not skip a step unless the stage spec permits it and the rationale is recorded.

Step outcomes: completed, repeat, return to an earlier step or stage, await information or human decision, blocked, infeasible.

## Stage 14 — Assumption and failure-mode register

- Recent data represents the future: distinguish persistent changes from exceptional events and seasonality; verify temporal windows and retain critical history.

- All historical data is useful, or none is: experiment with sampling, weighting and windows; guard against stale concepts and catastrophic forgetting.

- Retraining the same model is always enough: use diagnosis-driven re-entry into the earliest relevant stage and consider non-model remedies.

- Production labels are unbiased: inspect feedback and selection mechanisms; blocked traffic may not be labeled. Seek independent evidence where feasible.

- The champion is a sufficient comparator: use independent baselines and absolute business requirements.

- Fixing one incident improves the system: regression-test historical periods, other and critical subgroups, and business outcomes.

- Repeated validation stays independent: use fresh, leakage-safe, independently protected evaluation windows.

- Greater complexity is free: compare marginal value with latency, compute, cost, reliability, interpretability and maintenance.

- Multiple triggers can run independently: track issues, experiments and releases in a common registry; prioritize and avoid incompatible changes.

- Improvement must be achievable: request data or conclude no change when evidence or value is insufficient.

- Unlimited experimentation is productive: constrain scope, spend, stopping rules, expected gain and verification.

- A better statistical metric authorizes deployment: require meaningful net business value, mandatory guardrails, independent review and human approval; return to stage 12.

- Emergency implies agent authority: use explicit human-authorized response, documentation and post-incident review.

## Independent review and gate

1. Assemble a limited evidence kit (task/scope, applicable rules and acceptance criteria, relevant inputs and permissions, code and artifact versions, results, known limitations) — not the full producer conversation. See `mdlc-independent-review`.
2. Launch `mdlc-reviewer` in a fresh read-only child session; record any added evidence.
3. `python3 -m mdlc review request --stage 14 --kit '<json>'`
4. `python3 -m mdlc review record --stage 14 --reviewer reviewer:<session-id> --outcome pass|changes_requested|blocked --scope '...' --inputs '...' --checks '...'`
5. `python3 -m mdlc gate check --stage 14` then `python3 -m mdlc gate complete --stage 14` only when unblocked.

Budget exhaustion or an unresolved consequential discrepancy does not waive a critical control. Human release/definition approvals are enforced by `python3 -m mdlc approve` and are outside model discretion.
