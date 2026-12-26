---
name: mdlc-stage-13-step-06
description: Execute Stage 13 §13.6 — Automated diagnostic investigation per spec/stages/13-production-monitoring-observability-and-diagnosis.md
---

## Spec authority

Source: `spec/stages/13-production-monitoring-observability-and-diagnosis.md`, section `## 13.6 Automated diagnostic investigation` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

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

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 13 --step mdlc-stage-13-step-06 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 13 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 13 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 13 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
