# Stage 11 — Final Model Evaluation, Validation and Acceptance

> Design baseline — specification only, not an implementation claim.

## Objective

Independently determine whether frozen finalist solutions are scientifically valid, aligned with original business objectives, robust enough for intended use and operationally viable. Challenge the solution, not improve it. Scientific performance and business impact are distinct and must receive distinct verdicts.

## Inputs

Original Stage 1 business framing, objectives, definitions and constraints; locked Stage 10 evaluation framework and acceptance criteria; independent previously untouched test datasets and baselines; fully fitted frozen finalist artifacts; development experiment history and evidence; operational, risk and regulatory constraints.

## Execution contract

**1. Verify evaluation integrity before running models.** Check artifact identity, hashes/versions as available, split independence, representativeness for intended deployment, label reliability, outcome completeness, rare case coverage, effective sample size, entity dependence and potential train/test contamination. Independence alone is insufficient. If the test population is not suitable or evidence is too sparse, record limitations or insufficient evidence, rather than infer reliability. Freeze the test protocol, eligible candidates, scoring and treatment of multiple comparisons before exposure.

**2. Scientific evaluation, first layer.** Apply frozen pipelines unchanged. Calculate task-appropriate pure data science metrics for discrimination, prediction error, calibration, generalization, cluster quality/stability or other relevant measures. Compare against predefined baselines on consistent populations. Use the locked primary and secondary metrics and thresholds; do not adjust criteria to favor finalists. Evaluate multi-target outcomes and constraints individually as well as aggregated when the locked contract requires it.

**3. Statistical validation.** Quantify uncertainty, confidence intervals and appropriate significance tests; account for practical significance, correlated observations, repeated entities and multiple comparisons across candidates and segments. Compare differences with the predefined minimum meaningful improvement. If evaluating several finalists, use prespecified comparison rules and qualify any post-test winner choice to avoid an optimistic claim. The stage must distinguish genuine improvement, noise and inconclusive evidence.

**4. Granular performance analysis.** Assess generalization across relevant unseen entities or repeat-entity scenario, time periods, geographic or commercial segments, customer types, rare cases and important subpopulations. Aggregate metrics can mask high-impact failures. Report denominators, uncertainty, representativeness and where evidence is insufficient.

**5. Error analysis and failure consequences.** Identify systematic errors, problematic populations, failure mechanisms and severity. Determine how different errors translate into risk, financial and operational consequences, rather than merely counting them. Do not tune any component on this test data; diagnostic analysis exposes it for subsequent revisions.

**6. Robustness and stress testing.** Examine frozen solutions under shifts in distributions and populations, unavailable data feeds, missing and corrupted inputs, unseen categories or out-of-range values, measurement error and other plausible failures. Distinguish observed historical conditions from synthetic stress scenarios. Check safe handling according to the predefined pipeline contract, not by retraining to fix failures.

**7. Explainability, fairness and risk.** Investigate model dependencies, learned relationships, suspicious shortcuts, proxies and biases; assess whether risks and compliance requirements are satisfied or require expert review. Analyze failure consequences and limitations of explanations. Do not claim legal compliance merely from an automated check.

**8. Business evaluation, second layer.** Return to Stage 1 and measure the model as a component of a decision process, against the current business process as well as statistical baselines. Translate outputs into decisions, actions, costs, revenue, operational savings, impact on customers and risks. For fraud, assess fraud prevented, legitimate transactions or customers incorrectly blocked, investigations saved and net financial benefit; a high AUC alone does not establish value. For churn, distinguish predicting departure from the incremental retention benefit of a feasible intervention and its cost. Account for capacity, timing, thresholds, action costs and consequences of false positives and negatives. Do not silently substitute a model metric for an outcome metric.

**9. Validate business impact and uncertainty.** When direct business measurement is unavailable offline, use historical replay, simulations or appropriate causal estimation with explicit assumptions, identification limits and sensitivity analysis. Compare alternative economic scenarios and report ranges, not unsupported precision. Historical decision data may be selected or affected by previous interventions; observational association does not establish incremental value. Identify which impact claims require controlled production validation or further data.

**10. Operational evaluation.** Measure or realistically benchmark inference latency, throughput, memory, feature availability, resource consumption, reproducibility, reliability, infrastructure compatibility and operating cost. Verify serialization, stateful preprocessing consistency and ability to handle intended inputs. Assess maintenance complexity; document assumptions if actual serving conditions are unavailable.

**11. Long-term sustainability.** Examine sensitivity to changed customer populations, time drift, data collection or data-source loss, economics, decision costs, business rules, and long-term maintenance or monitoring effort. Distinguish likely risks from measured degradation. Identify requirements for later monitoring and real-world evaluation without designing those out-of-scope stages.

**12. Apply an explicit evidence and uncertainty framework.** Classify every material conclusion as directly measured, statistically inferred, simulated or assumed; specify evidence provenance, confidence, applicability and unresolved gaps. Insufficient evidence is distinct from a negative result or an actual model failure. A strong headline metric cannot conceal unsupported conclusions.

**13. Conduct independent adversarial review.** Have a separate reviewer actively attempt to overturn acceptance conclusions, investigating test integrity, calculations, implementation, business assumptions and causal limitations, hidden leakage, label construction and the entire upstream methodology. Review must challenge, not rubber-stamp, the producing agent. Preserve dissent and its resolution.

**14. Identify production validation requirements.** Specify conclusions that can be supported offline, and those requiring shadow testing, A/B testing, a controlled rollout or additional collection in later lifecycle stages. Shadow testing can support operational and prediction behavior, but does not by itself prove incremental business effects when decisions are not acted upon.

**15. Make acceptance decisions.** Apply predefined must-pass requirements versus desirable improvements. Issue separate scientific, business, risk and operational verdicts, followed by overall verdict, with evidence, uncertainty, exceptions and unresolved assumptions. Do not offset a failed mandatory requirement with an unrelated strong score. Conflicts must be resolved by the agreed acceptance rules, not arbitrary after-the-fact weighting. A conditionally accepted solution must identify required additional evidence or controls before consequential use.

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
