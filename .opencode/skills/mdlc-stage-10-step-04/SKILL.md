---
name: mdlc-stage-10-step-04
description: Execute Stage 10 Execution 4 — Establish baselines before complex exploration per spec/stages/10-model-exploration-training-and-optimization.md
---

## Spec authority

Source: `spec/stages/10-model-exploration-training-and-optimization.md`, section `**4. Establish baselines before complex exploration.** Compare naive rules, historical or current business heuristics, simple statistics and simple ML models. For churn, a simple recency rule or frequency baseline may be informative; for classification compare relevant prevalence or heuristic baselines. Baselines must use comparable information and populations. More complex methods must demonstrate practically meaningful improvements.` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

**4. Establish baselines before complex exploration.** Compare naive rules, historical or current business heuristics, simple statistics and simple ML models. For churn, a simple recency rule or frequency baseline may be informative; for classification compare relevant prevalence or heuristic baselines. Baselines must use comparable information and populations. More complex methods must demonstrate practically meaningful improvements.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 10 --step mdlc-stage-10-step-04 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 10 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 10 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 10 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
