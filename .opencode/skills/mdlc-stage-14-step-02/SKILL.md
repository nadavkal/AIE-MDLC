---
name: mdlc-stage-14-step-02
description: Execute Stage 14 §14.2 — Intervention strategy and diagnosis-driven lifecycle re-entry per spec/stages/14-production-maintenance-and-controlled-improvement.md
---

## Spec authority

Source: `spec/stages/14-production-maintenance-and-controlled-improvement.md`, section `## 14.2 Intervention strategy and diagnosis-driven lifecycle re-entry` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## 14.2 Intervention strategy and diagnosis-driven lifecycle re-entry

Determine the least extensive adequate intervention and the earliest relevant stage of model development to revisit. Do not assume a new training run using the existing architecture and recent data solves every problem. A new model may be necessary when a real, material concept change invalidates the learned relationship; however, the appropriate remedy still depends on evidence.

- Data or pipeline fault: correct data processing, feature availability, freshness, schema or integration if that is the root cause. Prove that the fix addresses the actual issue rather than compensating for bad input with retraining.

- Population drift: reconsider raw sampling, population representation, weighting, historical versus recent data, training window and feature distributions. Evaluate within comparable segments; changes in prevalence may sometimes justify recalibration or revised thresholds rather than a new architecture.

- Concept drift: investigate what conditional relationships have changed. Re-enter relevant feature engineering/selection, model design or training stages; test alternative architectures, new features and temporal data strategies when justified.

- Feature degradation: reopen feature engineering and selection or source integration. Consider whether previously useful features are no longer trustworthy or whether replacement signals exist.

- Calibration change: examine probability calibration, thresholds or decision rules; test a simpler recalibration where appropriate rather than default full retraining. Business thresholds may need explicit approval.

- Changed business objectives: return as far back as original business framing, target/label definition, metrics and constraints. A new target cannot be treated as a routine maintenance tweak.

- New data sources: investigate data quality, coverage, costs, permissions and value; reopen feature discovery/engineering or other relevant stages.

- Insufficient evidence or data: propose additional data collection, improved labeling or further research. Do not force a model where the available information cannot support a meaningful solution.

- Produce a re-entry plan identifying the earlier stage(s), inputs to reuse or invalidate, necessary downstream stages and gates, and tests relevant to the proposed remedy. Preserve the original lifecycle's verification and acceptance requirements.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 14 --step mdlc-stage-14-step-02 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 14 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 14 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 14 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
