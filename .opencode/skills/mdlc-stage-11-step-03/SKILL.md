---
name: mdlc-stage-11-step-03
description: Execute Stage 11 Execution 3 — Statistical validation per spec/stages/11-final-model-evaluation-validation-and-acceptance.md
---

## Spec authority

Source: `spec/stages/11-final-model-evaluation-validation-and-acceptance.md`, section `**3. Statistical validation.** Quantify uncertainty, confidence intervals and appropriate significance tests; account for practical significance, correlated observations, repeated entities and multiple comparisons across candidates and segments. Compare differences with the predefined minimum meaningful improvement. If evaluating several finalists, use prespecified comparison rules and qualify any post-test winner choice to avoid an optimistic claim. The stage must distinguish genuine improvement, noise and inconclusive evidence.` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

**3. Statistical validation.** Quantify uncertainty, confidence intervals and appropriate significance tests; account for practical significance, correlated observations, repeated entities and multiple comparisons across candidates and segments. Compare differences with the predefined minimum meaningful improvement. If evaluating several finalists, use prespecified comparison rules and qualify any post-test winner choice to avoid an optimistic claim. The stage must distinguish genuine improvement, noise and inconclusive evidence.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 11 --step mdlc-stage-11-step-03 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 11 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 11 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 11 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
