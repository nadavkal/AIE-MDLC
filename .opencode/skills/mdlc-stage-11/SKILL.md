---
name: mdlc-stage-11
description: Manage Stage 11 flow, dependencies, review and gate for Stage 11 — Final Model Evaluation, Validation and Acceptance
---

## Spec authority

`spec/stages/11-final-model-evaluation-validation-and-acceptance.md` is authoritative. Shared rules: `spec/contracts.md`; architecture and roles: `spec/architecture.md`. If the current project has no `spec/` directory, read them from `~/repos/AIE-MDLC/spec/`.
This manager contains flow, entry/exit conditions, ordering, routing and handoff requirements, not the scientific procedure.

## Objective

Independently determine whether frozen finalist solutions are scientifically valid, aligned with original business objectives, robust enough for intended use and operationally viable. Challenge the solution, not improve it. Scientific performance and business impact are distinct and must receive distinct verdicts.

## Inputs

Original Stage 1 business framing, objectives, definitions and constraints; locked Stage 10 evaluation framework and acceptance criteria; independent previously untouched test datasets and baselines; fully fitted frozen finalist artifacts; development experiment history and evidence; operational, risk and regulatory constraints.

## Ordered step skills

1. `mdlc-stage-11-step-01` — Execution 1 — Verify evaluation integrity before running models
2. `mdlc-stage-11-step-02` — Execution 2 — Scientific evaluation, first layer
3. `mdlc-stage-11-step-03` — Execution 3 — Statistical validation
4. `mdlc-stage-11-step-04` — Execution 4 — Granular performance analysis
5. `mdlc-stage-11-step-05` — Execution 5 — Error analysis and failure consequences
6. `mdlc-stage-11-step-06` — Execution 6 — Robustness and stress testing
7. `mdlc-stage-11-step-07` — Execution 7 — Explainability, fairness and risk
8. `mdlc-stage-11-step-08` — Execution 8 — Business evaluation, second layer
9. `mdlc-stage-11-step-09` — Execution 9 — Validate business impact and uncertainty
10. `mdlc-stage-11-step-10` — Execution 10 — Operational evaluation
11. `mdlc-stage-11-step-11` — Execution 11 — Long-term sustainability
12. `mdlc-stage-11-step-12` — Execution 12 — Apply an explicit evidence and uncertainty framework
13. `mdlc-stage-11-step-13` — Execution 13 — Conduct independent adversarial review
14. `mdlc-stage-11-step-14` — Execution 14 — Identify production validation requirements
15. `mdlc-stage-11-step-15` — Execution 15 — Make acceptance decisions

Execute in adaptive order per the step's own decision rules; route backward or repeat with a recorded rationale. Do not skip a step unless the stage spec permits it and the rationale is recorded.

Step outcomes: completed, repeat, return to an earlier step or stage, await information or human decision, blocked, infeasible.

## Acceptance outcomes

- Accepted: sufficient evidence supports the required scientific, business, risk and operational criteria.

- Conditionally accepted: explicitly identified requirements or production-validation hypotheses remain; authorization is limited to the stipulated next step, not unrestricted approval.

- Rejected: sufficient evidence establishes that required criteria are not met or unacceptable risks remain.

- Insufficient evidence: the available evaluation cannot support a reliable verdict, even if observed scores look strong.

- Returned upstream: evidence identifies a remediable issue or opportunity that warrants a defined earlier-stage investigation and fresh independent evaluation of any revised artifact.

## Outputs and handoff

- Independent scientific evaluation report, metric values, comparisons, calibration and confidence.

- Separate business impact evaluation, decision/cost model, counterfactual assumptions, scenario and sensitivity findings.

- Statistical uncertainty, granular cohort and entity results with sample sufficiency.

- Error severity and business consequences, robustness, explainability, bias and risk assessment.

- Operational readiness and sustainability assessments.

- Evidence register distinguishing measured, inferred, simulated and assumed claims.

- Independent adversarial review, scientific/business/risk/operational verdicts, and overall acceptance decision with rationale.

- Production validation requirements, unresolved evidence gaps and recommendations for upstream work or the subsequent stages.

## Test-exposure policy, feedback and completion

No preprocessing fit, model training, hyperparameter optimization, ensemble learning, recalibration, threshold adjustment or feature selection is permitted using independent evaluation data. This stage receives frozen artifacts; evaluation and diagnostics do not modify them. If test failures motivate material changes, return to the appropriate upstream stage and treat exposed data as development evidence, not a fresh independent holdout. Revised artifacts require new independent validation before an equivalent acceptance claim. Preserve the original evaluation result and version history.

Completion requires an independent review confirming that mandatory criteria have been assessed, evidence supports the verdict, unresolved risks and assumptions are explicit, and test exposure is governed correctly. Scientific excellence cannot substitute for business value; predicted economic value cannot substitute for adequate scientific evidence.

## Independent review and gate

1. Assemble a limited evidence kit (task/scope, applicable rules and acceptance criteria, relevant inputs and permissions, code and artifact versions, results, known limitations) — not the full producer conversation. See `mdlc-independent-review`.
2. Launch `mdlc-reviewer` in a fresh read-only child session; record any added evidence.
3. `python3 -m mdlc review request --stage 11 --kit '<json>'`
4. `python3 -m mdlc review record --stage 11 --reviewer reviewer:<session-id> --outcome pass|changes_requested|blocked --scope '...' --inputs '...' --checks '...'`
5. `python3 -m mdlc gate check --stage 11` then `python3 -m mdlc gate complete --stage 11` only when unblocked.

Budget exhaustion or an unresolved consequential discrepancy does not waive a critical control. Human release/definition approvals are enforced by `python3 -m mdlc approve` and are outside model discretion.
