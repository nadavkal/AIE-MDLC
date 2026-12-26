---
name: mdlc-stage-10-step-18
description: Execute Stage 10 Execution 18 — Stop and assess feasibility per spec/stages/10-model-exploration-training-and-optimization.md
---

## Spec authority

Source: `spec/stages/10-model-exploration-training-and-optimization.md`, section `**18. Stop and assess feasibility.** Define configurable stopping criteria based on diminishing returns, meaningful improvements, statistical uncertainty, remaining compute/time/cost budget and expected business value. A valid outcome is evidence that no tested solution meets required thresholds or that available evidence is insufficient; do not claim impossibility merely because a search ended. Recommend targeted upstream work or stopping rather than endlessly searching.` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

**18. Stop and assess feasibility.** Define configurable stopping criteria based on diminishing returns, meaningful improvements, statistical uncertainty, remaining compute/time/cost budget and expected business value. A valid outcome is evidence that no tested solution meets required thresholds or that available evidence is insufficient; do not claim impossibility merely because a search ended. Recommend targeted upstream work or stopping rather than endlessly searching.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 10 --step mdlc-stage-10-step-18 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 10 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 10 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 10 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
