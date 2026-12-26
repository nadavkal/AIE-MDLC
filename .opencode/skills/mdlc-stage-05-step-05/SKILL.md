---
name: mdlc-stage-05-step-05
description: Execute Stage 05 Execution 5 — Construct labels and targets per spec/stages/05-data-preparation-and-experimental-dataset-design.md
---

## Spec authority

Source: `spec/stages/05-data-preparation-and-experimental-dataset-design.md`, section `**5. Construct labels and targets.** Translate business definitions into reproducible label logic including event definitions, observation and prediction windows, delayed outcomes, ambiguous labels, uncertain ground truth and incomplete follow-up. Distinguish a true negative from a still-unobserved outcome; handle right-censoring or delayed labeling where relevant. Support alternative plausible horizons and definitions without silently changing the business objective.` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

**5. Construct labels and targets.** Translate business definitions into reproducible label logic including event definitions, observation and prediction windows, delayed outcomes, ambiguous labels, uncertain ground truth and incomplete follow-up. Distinguish a true negative from a still-unobserved outcome; handle right-censoring or delayed labeling where relevant. Support alternative plausible horizons and definitions without silently changing the business objective.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 5 --step mdlc-stage-05-step-05 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 5 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 5 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 5 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
