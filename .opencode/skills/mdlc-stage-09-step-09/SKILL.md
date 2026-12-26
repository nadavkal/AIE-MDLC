---
name: mdlc-stage-09-step-09
description: Execute Stage 09 Execution 9 — Define out-of-sample policies for every semantic type per spec/stages/09-automated-preprocessing-and-pipeline-construction.md
---

## Spec authority

Source: `spec/stages/09-automated-preprocessing-and-pipeline-construction.md`, section `**9. Define out-of-sample policies for every semantic type.** For numbers outside training range, choose permissible extrapolation, robust transformation or justified clipping; handle invalid values separately. For categories, map unseen values to unknown/other or use compatible encoders that safely handle them. For text, handle unfamiliar words, characters, languages and empty strings. For missing columns or unexpected nulls, define schema-aware defaults/fallback or explicit rejection rather than crashing or silently corrupting inputs. Detect and flag out-of-distribution conditions instead of making all anomalies appear normal. Never refit on inference data.` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

**9. Define out-of-sample policies for every semantic type.** For numbers outside training range, choose permissible extrapolation, robust transformation or justified clipping; handle invalid values separately. For categories, map unseen values to unknown/other or use compatible encoders that safely handle them. For text, handle unfamiliar words, characters, languages and empty strings. For missing columns or unexpected nulls, define schema-aware defaults/fallback or explicit rejection rather than crashing or silently corrupting inputs. Detect and flag out-of-distribution conditions instead of making all anomalies appear normal. Never refit on inference data.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 9 --step mdlc-stage-09-step-09 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 9 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 9 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 9 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
