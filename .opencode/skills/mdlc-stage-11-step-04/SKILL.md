---
name: mdlc-stage-11-step-04
description: Execute Stage 11 Execution 4 — Granular performance analysis per spec/stages/11-final-model-evaluation-validation-and-acceptance.md
---

## Spec authority

Source: `spec/stages/11-final-model-evaluation-validation-and-acceptance.md`, section `**4. Granular performance analysis.** Assess generalization across relevant unseen entities or repeat-entity scenario, time periods, geographic or commercial segments, customer types, rare cases and important subpopulations. Aggregate metrics can mask high-impact failures. Report denominators, uncertainty, representativeness and where evidence is insufficient.` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

**4. Granular performance analysis.** Assess generalization across relevant unseen entities or repeat-entity scenario, time periods, geographic or commercial segments, customer types, rare cases and important subpopulations. Aggregate metrics can mask high-impact failures. Report denominators, uncertainty, representativeness and where evidence is insufficient.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 11 --step mdlc-stage-11-step-04 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 11 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 11 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 11 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
