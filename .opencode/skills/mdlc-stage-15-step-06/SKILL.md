---
name: mdlc-stage-15-step-06
description: Execute Stage 15 §15.6 — Reversible withdrawal from production per spec/stages/15-model-retirement-and-lifecycle-learning.md
---

## Spec authority

Source: `spec/stages/15-model-retirement-and-lifecycle-learning.md`, section `## 15.6 Reversible withdrawal from production` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## 15.6 Reversible withdrawal from production

Execute the human-authorized transition. Stop the specified model from active inference and decision-making, redirect or remove consumers and migrate required state. Where feasible, preserve a recoverable state and required artifacts while ensuring the withdrawn model cannot unexpectedly execute or affect new decisions.

- Verify that routing, scheduled execution, cached outputs, external/embedded copies and downstream policies are appropriately migrated, disabled or governed. Confirm that successor or alternative business processes are functioning.

- Track state migration, pending decisions, consumer notifications, version changes and verification. Maintain a clear distinction between archived historical outputs and current authorized predictions.

- Retain only the recovery and operational capabilities permitted by the approved plan and relevant policies. Test or otherwise verify feasible recovery; document irreversible limitations and activation authority.

- Output: withdrawal record, migration/compatibility evidence, current consumer and service status, retained recovery capability and unresolved obligations.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 15 --step mdlc-stage-15-step-06 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 15 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 15 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 15 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
