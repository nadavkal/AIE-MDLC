---
name: mdlc-stage-08-step-08
description: Execute Stage 08 Execution 8 — Diversify models and importance methods per spec/stages/08-feature-selection-and-optimization.md
---

## Spec authority

Source: `spec/stages/08-feature-selection-and-optimization.md`, section `**8. Diversify models and importance methods.** Compare representative model families (e.g. linear and tree-based) to capture different signal types. Where appropriate, use model-native importance, validation permutation importance and SHAP-based attribution, recognizing limitations and biases of each. Aggregate across folds, seeds and samples rather than trusting a single fit. Do not select using attribution computed on the independent test set. Model configuration affects importance; periodically retune within the inner loop when the feature space changes substantially.` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

**8. Diversify models and importance methods.** Compare representative model families (e.g. linear and tree-based) to capture different signal types. Where appropriate, use model-native importance, validation permutation importance and SHAP-based attribution, recognizing limitations and biases of each. Aggregate across folds, seeds and samples rather than trusting a single fit. Do not select using attribution computed on the independent test set. Model configuration affects importance; periodically retune within the inner loop when the feature space changes substantially.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 8 --step mdlc-stage-08-step-08 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 8 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 8 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 8 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
