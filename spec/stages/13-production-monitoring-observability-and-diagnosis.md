# Stage 13 — Continuous production monitoring, observability and diagnosis

> Design baseline — specification only, not an implementation claim.

## Objective, inputs and operating boundary

Continuously establish whether the deployed production capability remains technically healthy, statistically valid, economically valuable, and aligned with the original business objectives. Monitoring must be diagnostic, not merely descriptive: a useful measurement narrows the search for a problem, its affected population, and the appropriate response.

Stage 13 receives the stage 12 release dossier, feature and inference contracts, monitoring hooks, business requirements, guardrails, evaluation evidence, baseline information, known risks, ownership and runbooks. It also uses production traffic, data, predictions, outcomes, incident records and deployment history as they become available. The monitoring process continues throughout production, including maintenance, changes, transitions and relevant retirement observation.

Stage 13 detects and investigates; it does not independently change models or production policies. It supplies evidence and actionable recommendations to operational owners and stage 14. Confirmed, sufficiently material concept drift can automatically initiate candidate development in stage 14 under authorized scope and budget. Automatic initiation is not approval or deployment.

## 13.1 Business-driven monitoring design

Begin with the business case, not a predefined monitoring interval or a fixed dashboard. Determine the decisions being made, decision volume and timing, value, cost of false positives and negatives, severity of failure, business criticality and the latest point at which intervention can still help.

- Define the maximum tolerable delay between a meaningful failure, its detection and its resolution or mitigation. Consider whether negative consequences are reversible, how quickly they accumulate, and who can respond.

- Assign monitoring frequencies independently for different signals. Some business cases require minute-level or near-real-time checks; others need hourly, daily, weekly, or event-driven measurements. Service health and feature freshness may require frequent checks while population drift may require sufficient traffic accumulated over a longer window; outcome metrics must account for label latency.

- Distinguish measurement frequency, aggregation window, alert evaluation frequency, reporting frequency and response deadline. More frequent computation does not necessarily create more reliable evidence. Ensure volume and sample size support meaningful conclusions.

- For each signal, document its business purpose, required freshness, minimum meaningful change, tolerance, relevant populations, acceptable lag, owner, response time and expected action. Remove unnecessary primary-alert metrics that have no defined diagnostic or business value.

- Determine label availability and outcome windows, coverage, delay and selection processes. Identify clearly qualified proxy signals where actual outcomes are unavailable. Do not claim a proxy proves performance or concept drift.

- Output: monitoring plan linked to decisions, harms, business objectives, expected value, monitoring cadence, intervention windows, measurement limitations and ownership.

## 13.2 Metric selection and diagnostic mapping

Prefer interpretable, actionable measurements and combinations of metrics that point toward plausible causes. A general-purpose divergence statistic such as Kullback–Leibler (KL) divergence can indicate that a distribution changed but, in isolation, does not readily explain what changed, whether it matters, which segments are affected or what to do. Such scores may support investigation; they should not replace understandable signals, localizations and evidence.

- Service and cost: latency, error rate, throughput, availability, workload, job timeliness, resource utilization, cost per unit and total operating costs, as relevant.

- Data and inputs: volume, source availability, freshness, schema violations, missingness, range and categories, duplication, outliers, training-serving skew, feature distribution and population composition by meaningful segments.

- Model and decision outputs: score distributions, positive prediction rate, confidence, abstention, invalid output rate, thresholds, downstream action rates, calibration and uncertainty where measured.

- Ground truth and performance: coverage and delay of labels, changes in labeling process, precision, recall, true/false positive/negative counts or appropriate regression/ranking/forecast metrics, calibration, error distributions and performance by population, time and business use case. No fixed metric set applies to every task.

- Business outcomes: metrics derived from the original business case; measure downstream actions, realized costs, value, failure harm, and economic viability where feasible. Separate operational service success from business success.

- Monitoring integrity: heartbeat and data arrival, processing failures, telemetry completeness, consistency, metric calculation/version and label availability. Missing instrumentation should raise an explicit unknown or impaired status rather than green/healthy.

- For each measure, define formula or computation, interpretation, unit, population and denominator, baseline, sensitivity, limits, expected relationships to other metrics, useful investigation dimensions, supporting evidence, next actions and escalation.

- Prioritize changes in influential features or business-critical populations. A drift statistic alone does not establish performance degradation; link the difference to prediction behavior, outcomes or business harm where possible.

### Worked diagnostic example: online traffic classification

Suppose precision drops while recall remains approximately stable. The initial investigation is not to conclude that the model is broken, or to immediately retrain. It is to check traffic volume and composition, including whether the traffic doubled, where the extra traffic originated, and whether the base rate of positive events changed. Stable recall means a similar fraction of actual positives is detected; it does not necessarily mean the absolute number of detected positives is unchanged. Lower precision means a smaller fraction of predicted positives are actual positives (or more false positives relative to true positives).

Illustrative example, not production evidence: in window A, 1,000 events include 100 positives. With 80 true positives, 20 false negatives, 20 false positives, and 880 true negatives, recall is 80% and precision is 80%. In window B, traffic doubles to 2,000 while actual positives stay at 100. If true positives stay at 80 and false positives grow to 40, recall is still 80%, but precision is approximately 66.7%. The base rate falls from 10% to 5%; the false-positive rate is roughly 2.22% in A and 2.11% in B. This is consistent with a larger negative population and little change in class-conditional performance. The aggregate precision decline is informative but does not prove that cause.

The diagnostic path is to compare total and class-specific volumes, prevalence, true/false counts, false-positive and true-positive rates, traffic sources, customers, geographies, devices, cohorts, time windows and label maturity. Compare within matched populations, standardize for composition where appropriate, check changes in source acquisition, feature availability, thresholds and labeling, and test whether the difference persists after controlling for the population mix. Use the results to distinguish population change, concept drift, technical or policy change, label bias or other explanations. Then estimate the business cost of the additional false positives and recommend a justified intervention, if needed.

The value of a metric combination is that it guides the next investigation. A signal is a clue, not a definitive root cause. The monitoring design should encode these interpretable diagnostic paths rather than merely displaying aggregate statistics.

## 13.3 Baseline and threshold establishment

Build contextual baselines from validated historical behavior and production evidence. Establish what constitutes expected variation for this business, not a generic stationary distribution.

- Account for time of day, weekday, annual seasonality, business cycles, holidays, traffic acquisition, geography, customer, cohort, model/pipeline version and other meaningful context. Use an appropriate history length and comparator that avoids mixing non-comparable deployments or populations.

- Define thresholds based on business tolerances and statistical properties. Use absolute guardrails where needed, contextual baselines and rate-of-change rules, minimum sample sizes, uncertainty intervals or appropriate statistical tests. Apply controls for repeated tests across many signals and segments where meaningful to reduce false alarms.

- Detect sudden anomalies, persistent deviations, gradual degradation and slow trends. Compare short and long windows, absolute counts and rates, rather than relying on one comparison.

- Define segmentation and minimum support to distinguish hidden degradation from noise. Aggregate improvement must not conceal critical subgroup deterioration.

- Treat baseline updates as governed changes. Do not let a slow degradation become accepted as the new normal without investigation. Preserve baseline versions and justify changes; keep agreed absolute guardrails intact unless explicitly revised.

- When data or validated history is insufficient, record uncertainty and select provisional controls. A missing baseline or insufficient sample is a limitation, not proof of normal operation.

- Output: contextual baseline definitions, threshold and significance rationale, sample and window rules, versioned guardrails and exception/uncertainty handling.

## 13.4 Monitoring implementation and verification

Implement continuous or scheduled measurement using the telemetry foundation from stage 12. Where new instrumentation is needed, verify proposed production changes and obtain the appropriate human authorization before modification.

- Collect reliable records of inputs, features, predictions, model and pipeline versions, decision/action information, time, segments and labels/outcomes as appropriate. Link measurements and outcomes without unnecessary sensitive data retention; preserve lineage sufficient for diagnosis where permitted.

- Implement deterministic statistical computations for high-frequency monitoring and anomaly detection. Invoke an intelligent reasoning agent when a meaningful anomaly, correlation or scheduled review warrants investigation. This avoids expensive agent calls every minute while retaining contextual interpretation.

- Establish dashboards, history, alerting, alert grouping, ownership, runbooks and reporting. Ensure measurements and explanations are reproducible and comparable across model or pipeline changes.

- Independently verify data extraction, aggregation, metric formulas, denominators, timing, labels, handling of missingness, threshold logic and alert delivery. Use representative scenarios, including faults and deliberately missing telemetry.

- Monitor the monitor: instrument heartbeat, expected arrivals, freshness and completeness; expose failed or stale calculations and missing data. A failed monitoring pipeline must never imply healthy production.

- Output: operational, independently verified monitoring system and calculation/diagnostic records, with documented limitations and cost controls.

## 13.5 Continuous detection of anomalies, data drift and concept drift

Run the plan at the defined cadences. Detect changes across infrastructure, data quality, input and population composition, feature distributions, predictions, labels, performance, downstream actions, business outcomes and costs. Compare against contextual baselines and absolute guardrails; distinguish expected movement from statistically or economically meaningful deviations.

Data drift concerns changes in input distributions or population composition (for example, traffic sources, feature frequencies, missingness). Concept drift concerns changes in the relationship between inputs and target outcomes. Changes in the target base rate, label collection, decision policies, or input composition can create similar symptoms and should be investigated separately. Drift does not automatically mean the model has deteriorated, and degradation does not prove concept drift.

- Conduct historical concept-drift analysis using recent and comparable historical labeled windows. Respect label maturation, time ordering and consistent label definitions. Examine conditional performance or outcome relationships over time and across comparable inputs/segments; distinguish covariate or population changes, target prevalence changes, changing label policy and true concept change.

- Monitor label quality, coverage, selection bias, delay and definition drift. A production model may affect which labels become observable. Investigate the consequences of that feedback when interpreting performance.

- If labels are missing or delayed, use available proxies and symptom patterns to identify candidate explanations, with explicit uncertainty. Do not assert confirmed concept drift solely on input or score drift.

- For confirmed, material concept drift that warrants a replacement candidate, automatically open stage 14's candidate-model build workflow under an authorized scope and budget. This starts investigation/retraining or the appropriate earlier lifecycle re-entry. It never authorizes production deployment. Other drift types or incidents may initiate other interventions after qualification.

- Output: time-stamped findings, affected metrics and segments, statistical and business significance, evidence of data or concept drift (confirmed or suspected), and links to investigations.

## 13.6 Automated diagnostic investigation

When a meaningful signal or pattern occurs, launch a bounded, hypothesis-driven investigation rather than indiscriminate reasoning on every observation.

- Establish the facts: verify data, label completeness, metric calculations, comparison windows and sample sizes. Rule out a monitoring failure or metric definition change.

- Correlate other metrics: inspect volume, rates, counts, input quality and freshness, score distribution, performance, label health, threshold behavior, infrastructure, costs and business outcomes.

- Localize: partition by source, customer, time, geography, cohort, model/pipeline version and influential feature or population characteristics. Check aggregate versus subgroup behavior and comparable denominators.

- Investigate recent changes: releases, infrastructure, feature computation, data sources, traffic acquisition, external events, business policy, thresholds, labeling and downstream actions. The model itself may not be the cause.

- Generate competing hypotheses and test them using available evidence, matched cohorts, appropriate historical comparisons, targeted data analyses and, if justified, further verification. Distinguish correlations and suggestive evidence from established causation.

- Estimate business impact and urgency, including absolute counts, population exposure, costs, criticality, duration and the intervention window. Identify what is known, hypothesized, disproved, unresolved and what further data is required.

- Present ranked explanations with supporting and contradicting evidence, confidence/uncertainty, affected segments, recommended next step and alternatives. Do not make unauthorized production changes.

- Output: investigation dossier and recommendation suitable for operational triage or stage 14 qualification. Log hypotheses and failed investigations as learning inputs.

## 13.7 Incident prioritization and escalation

Group correlated anomalies into a meaningful incident rather than flooding owners with disconnected alerts. Distinguish informational changes, actionable degradation and critical incidents. Severity depends on business impact and time to harm, not just statistical significance.

- Associate incidents with affected model versions, populations, monitoring signals, diagnosis, impact, urgency, accountable owners, response deadlines and runbooks. Escalate to appropriate owners when necessary.

- Use agreed operational response mechanisms for immediate safety or service issues, with human authority and audit records for production changes. Recommending rollback or fallback is not the same as autonomously deploying a change.

- Initiate stage 14 for confirmed material concept drift, other actionable issues, or justified improvement opportunities. Coordinate incidents so multiple alerts do not create contradictory work; pass the complete evidence and uncertainty.

- Keep open incidents tracked until an owner verifies resolution or accepts explicitly documented residual risk. Distinguish unresolved from recovered conditions.

- Output: prioritized incident record, evidence, escalation and recommended action or reason to take no action.

## 13.8 Continuous improvement of monitoring

Learn from missed incidents, false alarms, actual interventions, changes in the business case and feedback from investigation owners.

- Improve signal relevance, coverage, label integrity checks, baseline definitions, threshold logic, segmentation, cadence, statistical confidence, diagnostic splits, alert grouping and response runbooks.

- Verify changed calculations and monitor behavior; preserve versioning and evidence. Evaluate monitoring cost and usefulness; remove or demote non-actionable primary alerts rather than collect metrics indiscriminately.

- Do not silently weaken mandatory business guardrails, adjust away a genuine degradation or change production behavior. Escalate material policy or implementation changes for verification and appropriate human authorization.

- Output: versioned monitoring improvements, revised diagnostic paths, lessons and independently verified changes where required.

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
