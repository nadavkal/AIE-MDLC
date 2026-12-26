---
name: mdlc-stage-12-step-05
description: Execute Stage 12 §12.5 — Production readiness testing per spec/stages/12-productionization-and-controlled-deployment.md
---

## Spec authority

Source: `spec/stages/12-productionization-and-controlled-deployment.md`, section `## 12.5 Production readiness testing` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## 12.5 Production readiness testing

Use staging or the strongest feasible representative pre-release validation environment. Evaluate the entire system end to end rather than merely rerunning the offline model test. Tests must be linked to acceptance requirements and reproducible evidence.

- Data and training-serving parity: validate feature availability, freshness, schema, timing, missingness, semantics, numerical consistency, and actual serving transformations against training expectations. Test realistic and extreme inputs and unusual populations.

- Integration and version compatibility: run the end-to-end flow across upstream sources and downstream actions. Verify compatibility of old/new consumers and boundary contracts, state migration, or coordinated updates. Test threshold behavior, postprocessing and business decision logic.

- Operational performance: latency, throughput, load, concurrency, capacity, spikes, cold starts, availability, batch deadlines, resource usage and economic viability. Validate that projected operating costs do not exceed justified business value or agreed limits.

- Reliability: exercise dependency outages, degraded inputs, missing features, invalid predictions, failing jobs, fallback and recovery. Verify rollback or alternative recovery, including compatibility with prior versions and state, and identify unrecoverable consequences.

- Security/privacy and ownership: test applicable controls, alert routing, runbooks, escalation, and authority to intervene. Check observability coverage and evidence quality; avoid an alerting system that cannot diagnose faults.

- Business and risk: test the impact of model-driven actions, including risk of silent, valid-looking errors and rare cases. Record which outcome metrics cannot yet be validated because production ground truth is delayed or missing.

- Output: test plan, results, failures and remediation, residual-risk register, readiness assessment and release evidence.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 12 --step mdlc-stage-12-step-05 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 12 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 12 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 12 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
