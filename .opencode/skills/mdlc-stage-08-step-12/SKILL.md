---
name: mdlc-stage-08-step-12
description: Execute Stage 08 Execution 12 — Independently verify methodology, leakage safeguards, elimination rationale, confidence, stability and comparison with baselines per spec/stages/08-feature-selection-and-optimization.md
---

## Spec authority

Source: `spec/stages/08-feature-selection-and-optimization.md`, section `**12. Independently verify methodology, leakage safeguards, elimination rationale, confidence, stability and comparison with baselines.** Identify promising but weakly represented families for upstream redesign and document any unresolved uncertainty.` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

**12. Independently verify methodology, leakage safeguards, elimination rationale, confidence, stability and comparison with baselines.** Identify promising but weakly represented families for upstream redesign and document any unresolved uncertainty.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 8 --step mdlc-stage-08-step-12 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 8 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 8 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 8 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
