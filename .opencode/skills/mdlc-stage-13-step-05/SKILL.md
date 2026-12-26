---
name: mdlc-stage-13-step-05
description: Execute Stage 13 §13.5 — Continuous detection of anomalies, data drift and concept drift per spec/stages/13-production-monitoring-observability-and-diagnosis.md
---

## Spec authority

Source: `spec/stages/13-production-monitoring-observability-and-diagnosis.md`, section `## 13.5 Continuous detection of anomalies, data drift and concept drift` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## 13.5 Continuous detection of anomalies, data drift and concept drift

Run the plan at the defined cadences. Detect changes across infrastructure, data quality, input and population composition, feature distributions, predictions, labels, performance, downstream actions, business outcomes and costs. Compare against contextual baselines and absolute guardrails; distinguish expected movement from statistically or economically meaningful deviations.

Data drift concerns changes in input distributions or population composition (for example, traffic sources, feature frequencies, missingness). Concept drift concerns changes in the relationship between inputs and target outcomes. Changes in the target base rate, label collection, decision policies, or input composition can create similar symptoms and should be investigated separately. Drift does not automatically mean the model has deteriorated, and degradation does not prove concept drift.

- Conduct historical concept-drift analysis using recent and comparable historical labeled windows. Respect label maturation, time ordering and consistent label definitions. Examine conditional performance or outcome relationships over time and across comparable inputs/segments; distinguish covariate or population changes, target prevalence changes, changing label policy and true concept change.

- Monitor label quality, coverage, selection bias, delay and definition drift. A production model may affect which labels become observable. Investigate the consequences of that feedback when interpreting performance.

- If labels are missing or delayed, use available proxies and symptom patterns to identify candidate explanations, with explicit uncertainty. Do not assert confirmed concept drift solely on input or score drift.

- For confirmed, material concept drift that warrants a replacement candidate, automatically open stage 14's candidate-model build workflow under an authorized scope and budget. This starts investigation/retraining or the appropriate earlier lifecycle re-entry. It never authorizes production deployment. Other drift types or incidents may initiate other interventions after qualification.

- Output: time-stamped findings, affected metrics and segments, statistical and business significance, evidence of data or concept drift (confirmed or suspected), and links to investigations.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 13 --step mdlc-stage-13-step-05 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 13 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 13 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 13 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
