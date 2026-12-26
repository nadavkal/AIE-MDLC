---
name: mdlc-stage-11-step-09
description: Execute Stage 11 Execution 9 — Validate business impact and uncertainty per spec/stages/11-final-model-evaluation-validation-and-acceptance.md
---

## Spec authority

Source: `spec/stages/11-final-model-evaluation-validation-and-acceptance.md`, section `**9. Validate business impact and uncertainty.** When direct business measurement is unavailable offline, use historical replay, simulations or appropriate causal estimation with explicit assumptions, identification limits and sensitivity analysis. Compare alternative economic scenarios and report ranges, not unsupported precision. Historical decision data may be selected or affected by previous interventions; observational association does not establish incremental value. Identify which impact claims require controlled production validation or further data.` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

**9. Validate business impact and uncertainty.** When direct business measurement is unavailable offline, use historical replay, simulations or appropriate causal estimation with explicit assumptions, identification limits and sensitivity analysis. Compare alternative economic scenarios and report ranges, not unsupported precision. Historical decision data may be selected or affected by previous interventions; observational association does not establish incremental value. Identify which impact claims require controlled production validation or further data.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 11 --step mdlc-stage-11-step-09 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 11 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 11 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 11 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
