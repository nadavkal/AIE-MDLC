---
name: mdlc-stage-13-step-02
description: Execute Stage 13 §13.2 — Metric selection and diagnostic mapping per spec/stages/13-production-monitoring-observability-and-diagnosis.md
---

## Spec authority

Source: `spec/stages/13-production-monitoring-observability-and-diagnosis.md`, section `## 13.2 Metric selection and diagnostic mapping` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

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

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 13 --step mdlc-stage-13-step-02 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 13 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 13 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 13 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
