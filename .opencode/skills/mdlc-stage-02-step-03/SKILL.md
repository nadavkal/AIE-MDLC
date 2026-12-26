---
name: mdlc-stage-02-step-03
description: Execute Stage 02 Phase 3 — Community research and publications on the same problem per spec/stages/02-literature-review.md
---

## Spec authority

Source: `spec/stages/02-literature-review.md`, section `## Phase 3 — Community research and publications on the same problem` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## Phase 3 — Community research and publications on the same problem

Search relevant practitioner publications, technical blogs, industry reports, open-source implementations, community research, experiment write-ups, discussions and other practical prior art addressing the same problem. Capture useful engineering approaches, implementation lessons, datasets, benchmarks and failure cases. Determine whether a claim is evidence-backed, anecdotal, a vendor claim or an unverified demonstration; do not grant community claims the same evidentiary weight automatically.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 2 --step mdlc-stage-02-step-03 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 2 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 2 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 2 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
