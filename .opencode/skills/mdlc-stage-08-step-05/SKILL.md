---
name: mdlc-stage-08-step-05
description: Execute Stage 08 Execution 5 — Implement patience and recovery per spec/stages/08-feature-selection-and-optimization.md
---

## Spec authority

Source: `spec/stages/08-feature-selection-and-optimization.md`, section `**5. Implement patience and recovery.** Default patience is ten iterations with no meaningful improvement in score or justified efficiency, configurable for budget and problem complexity. A plateau can still justify further pruning if useful simplification occurs; compare to retained checkpoints rather than only the immediately preceding result. Define practical score tolerance and account for cross-validation noise. A temporary decline may justify bounded further exploration, but do not overwrite the best checkpoint with an inferior subset. Stop on patience, budget, minimum feature count or other configured limits. Retain the best-performing and efficient alternatives.` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

**5. Implement patience and recovery.** Default patience is ten iterations with no meaningful improvement in score or justified efficiency, configurable for budget and problem complexity. A plateau can still justify further pruning if useful simplification occurs; compare to retained checkpoints rather than only the immediately preceding result. Define practical score tolerance and account for cross-validation noise. A temporary decline may justify bounded further exploration, but do not overwrite the best checkpoint with an inferior subset. Stop on patience, budget, minimum feature count or other configured limits. Retain the best-performing and efficient alternatives.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 8 --step mdlc-stage-08-step-05 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 8 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 8 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 8 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
