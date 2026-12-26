---
name: mdlc-stage-06-step-04
description: Execute Stage 06 Execution 4 — Combine automated synthesis with creative research per spec/stages/06-feature-generation-and-representation-design.md
---

## Spec authority

Source: `spec/stages/06-feature-generation-and-representation-design.md`, section `**4. Combine automated synthesis with creative research.** Convert business hypotheses, literature findings and EDA observations into features. Transfer techniques across domains that use similar data or behavioral signals even when the original business task differs. For example, touch gesture and mouse movement features from cybersecurity or behavioral biometrics may be adapted to predict repeat shopping in e-commerce. Transfer the representation or technique, not the source domain’s outcome assumptions.` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

**4. Combine automated synthesis with creative research.** Convert business hypotheses, literature findings and EDA observations into features. Transfer techniques across domains that use similar data or behavioral signals even when the original business task differs. For example, touch gesture and mouse movement features from cybersecurity or behavioral biometrics may be adapted to predict repeat shopping in e-commerce. Transfer the representation or technique, not the source domain’s outcome assumptions.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 6 --step mdlc-stage-06-step-04 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 6 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 6 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 6 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
