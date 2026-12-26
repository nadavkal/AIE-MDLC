---
name: mdlc-stage-05-step-11
description: Execute Stage 05 Execution 11 — Implement and test the pipeline per spec/stages/05-data-preparation-and-experimental-dataset-design.md
---

## Spec authority

Source: `spec/stages/05-data-preparation-and-experimental-dataset-design.md`, section `**11. Implement and test the pipeline.** Version raw source snapshots or references, code, dataset definitions, filters, joins, label logic and split assignments. Add automated schema, key, cardinality, time integrity, business-rule and statistical expectation tests. Record lineage, test results and remaining issues. Have an independent reviewer verify sampling, labels, joins, representativeness, leakage and reproducibility.` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

**11. Implement and test the pipeline.** Version raw source snapshots or references, code, dataset definitions, filters, joins, label logic and split assignments. Add automated schema, key, cardinality, time integrity, business-rule and statistical expectation tests. Record lineage, test results and remaining issues. Have an independent reviewer verify sampling, labels, joins, representativeness, leakage and reproducibility.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 5 --step mdlc-stage-05-step-11 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 5 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 5 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 5 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
