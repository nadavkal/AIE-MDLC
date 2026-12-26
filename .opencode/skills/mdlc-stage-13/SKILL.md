---
name: mdlc-stage-13
description: Manage Stage 13 flow, dependencies, review and gate for Stage 13 — Continuous production monitoring, observability and diagnosis
---

## Spec authority

`spec/stages/13-production-monitoring-observability-and-diagnosis.md` is authoritative. Shared rules: `spec/contracts.md`; architecture and roles: `spec/architecture.md`. If the current project has no `spec/` directory, read them from `~/repos/AIE-MDLC/spec/`.
This manager contains flow, entry/exit conditions, ordering, routing and handoff requirements, not the scientific procedure.

## Objective, inputs and operating boundary

Continuously establish whether the deployed production capability remains technically healthy, statistically valid, economically valuable, and aligned with the original business objectives. Monitoring must be diagnostic, not merely descriptive: a useful measurement narrows the search for a problem, its affected population, and the appropriate response.

Stage 13 receives the stage 12 release dossier, feature and inference contracts, monitoring hooks, business requirements, guardrails, evaluation evidence, baseline information, known risks, ownership and runbooks. It also uses production traffic, data, predictions, outcomes, incident records and deployment history as they become available. The monitoring process continues throughout production, including maintenance, changes, transitions and relevant retirement observation.

Stage 13 detects and investigates; it does not independently change models or production policies. It supplies evidence and actionable recommendations to operational owners and stage 14. Confirmed, sufficiently material concept drift can automatically initiate candidate development in stage 14 under authorized scope and budget. Automatic initiation is not approval or deployment.

## Ordered step skills

1. `mdlc-stage-13-step-01` — §13.1 — Business-driven monitoring design
2. `mdlc-stage-13-step-02` — §13.2 — Metric selection and diagnostic mapping
3. `mdlc-stage-13-step-03` — §13.3 — Baseline and threshold establishment
4. `mdlc-stage-13-step-04` — §13.4 — Monitoring implementation and verification
5. `mdlc-stage-13-step-05` — §13.5 — Continuous detection of anomalies, data drift and concept drift
6. `mdlc-stage-13-step-06` — §13.6 — Automated diagnostic investigation
7. `mdlc-stage-13-step-07` — §13.7 — Incident prioritization and escalation
8. `mdlc-stage-13-step-08` — §13.8 — Continuous improvement of monitoring

Execute in adaptive order per the step's own decision rules; route backward or repeat with a recorded rationale. Do not skip a step unless the stage spec permits it and the rationale is recorded.

Step outcomes: completed, repeat, return to an earlier step or stage, await information or human decision, blocked, infeasible.

## Stage 13 — Assumption and failure-mode register

- Fixed cadence applies everywhere: derive cadence and acceptable intervention delay from business risk and label timing per signal.

- A scalar drift score is operationally sufficient: use interpretable signals, relationships, affected populations and diagnostic paths; KL divergence is supplementary.

- Historical baseline is stationary: account for season, sources and populations; detect abnormal patterns against comparable contexts.

- Every metric movement is meaningful: enforce support, statistical uncertainty and business significance; twenty cases differ from a million.

- Aggregate performance represents every subgroup: segment by critical populations and examine counts and denominators.

- Ground truth is accurate and available: monitor label maturity, quality, selection and definition; qualify proxy evidence.

- Only abrupt incidents matter: detect both spikes and slow degradation.

- Feature drift equals concept drift or model harm: investigate influential changes, conditional target relationships and outcome consequences separately.

- The model caused every change: test upstream, traffic, policy, monitoring and downstream alternatives.

- Monitoring itself works: independently verify formulas and telemetry; expose stale or absent measurements.

- Automated anomaly detection proves root cause: use hypothesis testing and evidence with confidence and uncertainty.

- Alerting alone is enough: assign owners, runbooks, action windows and escalation; prioritize business impact.

- Monitoring ends after deployment: it continuously accompanies stages 14 and 15.

- A drift trigger approves model replacement: it initiates an authorized candidate workflow only; human approval governs deployment.

## Independent review and gate

1. Assemble a limited evidence kit (task/scope, applicable rules and acceptance criteria, relevant inputs and permissions, code and artifact versions, results, known limitations) — not the full producer conversation. See `mdlc-independent-review`.
2. Launch `mdlc-reviewer` in a fresh read-only child session; record any added evidence.
3. `python3 -m mdlc review request --stage 13 --kit '<json>'`
4. `python3 -m mdlc review record --stage 13 --reviewer reviewer:<session-id> --outcome pass|changes_requested|blocked --scope '...' --inputs '...' --checks '...'`
5. `python3 -m mdlc gate check --stage 13` then `python3 -m mdlc gate complete --stage 13` only when unblocked.

Budget exhaustion or an unresolved consequential discrepancy does not waive a critical control. Human release/definition approvals are enforced by `python3 -m mdlc approve` and are outside model discretion.
