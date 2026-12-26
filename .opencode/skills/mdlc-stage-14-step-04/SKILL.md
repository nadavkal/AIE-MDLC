---
name: mdlc-stage-14-step-04
description: Execute Stage 14 §14.4 — Adaptive data preparation per spec/stages/14-production-maintenance-and-controlled-improvement.md
---

## Spec authority

Source: `spec/stages/14-production-maintenance-and-controlled-improvement.md`, section `## 14.4 Adaptive data preparation` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## 14.4 Adaptive data preparation

Choose training data deliberately rather than indiscriminately adding all historical records or discarding all history.

- Investigate the timing, persistence and scope of the concept or population change. Test plausible historical windows, recent windows, weighting strategies, sampling policies and combinations when the evidence supports them.

- All historical data may dilute a new concept; exclusively recent data may forget earlier or recurring seasonal populations. Balance adaptation with historical coverage, especially critical or rare cases. Consider representative baseline and regression evaluation periods.

- Assess data quality, feature and label availability, missingness, label lag, label definition changes and population representation. Apply the earlier lifecycle's agreed data discovery, cleaning, preprocessing and leakage controls as applicable.

- Account for feedback-loop bias: production predictions and interventions can influence future inputs and available labels. In traffic protection, blocked events may never receive trustworthy outcomes. Retraining only on observed outcomes can reinforce prior mistakes. Where permitted and feasible, investigate label-selection mechanisms, coverage changes, independent outcome sources, or appropriate controlled data collection; record unidentified effects and uncertainty.

- Respect time ordering, entity grouping and outcome windows when selecting training/evaluation splits. Keep independent fresh evaluation data separate from adaptive experimentation; prevent leakage and assess external validity.

- Preserve data provenance, window definitions, sampling and weighting, feature definitions, label maturity, split identity and limitations. If data is insufficient, propose appropriate new data collection instead of training an unsupported candidate.

- Output: reproducible datasets and data-selection rationale, quality/coverage evidence, bias and uncertainty assessment, or an explicit data gap request.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 14 --step mdlc-stage-14-step-04 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 14 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 14 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 14 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
