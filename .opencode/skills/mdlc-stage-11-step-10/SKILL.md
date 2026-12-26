---
name: mdlc-stage-11-step-10
description: Execute Stage 11 Execution 10 — Operational evaluation per spec/stages/11-final-model-evaluation-validation-and-acceptance.md
---

## Spec authority

Source: `spec/stages/11-final-model-evaluation-validation-and-acceptance.md`, section `**10. Operational evaluation.** Measure or realistically benchmark inference latency, throughput, memory, feature availability, resource consumption, reproducibility, reliability, infrastructure compatibility and operating cost. Verify serialization, stateful preprocessing consistency and ability to handle intended inputs. Assess maintenance complexity; document assumptions if actual serving conditions are unavailable.` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

**10. Operational evaluation.** Measure or realistically benchmark inference latency, throughput, memory, feature availability, resource consumption, reproducibility, reliability, infrastructure compatibility and operating cost. Verify serialization, stateful preprocessing consistency and ability to handle intended inputs. Assess maintenance complexity; document assumptions if actual serving conditions are unavailable.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 11 --step mdlc-stage-11-step-10 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 11 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 11 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 11 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
