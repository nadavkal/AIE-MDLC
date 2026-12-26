---
name: mdlc-stage-09-step-05
description: Execute Stage 09 Execution 5 — Encode categorical features per spec/stages/09-automated-preprocessing-and-pipeline-construction.md
---

## Spec authority

Source: `spec/stages/09-automated-preprocessing-and-pipeline-construction.md`, section `**5. Encode categorical features.** Consider one-hot encoding, ordinal encoding only when meaningful, frequency encoding and leakage-safe supervised target encoding. Detect high-cardinality categories, rare categories and identifier-like inputs. Limit representation explosion through justified encoding strategies; handle new categories explicitly. Any supervised encoder must be cross-fitted appropriately within training data and fitted without validation labels. Very high cardinality or identity memorization merits special review.` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

**5. Encode categorical features.** Consider one-hot encoding, ordinal encoding only when meaningful, frequency encoding and leakage-safe supervised target encoding. Detect high-cardinality categories, rare categories and identifier-like inputs. Limit representation explosion through justified encoding strategies; handle new categories explicitly. Any supervised encoder must be cross-fitted appropriately within training data and fitted without validation labels. Very high cardinality or identity memorization merits special review.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 9 --step mdlc-stage-09-step-05 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 9 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 9 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 9 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
