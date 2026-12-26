---
name: mdlc-stage-02-step-04
description: Execute Stage 02 Phase 4 — Community research and publications on adjacent problems per spec/stages/02-literature-review.md
---

## Spec authority

Source: `spec/stages/02-literature-review.md`, section `## Phase 4 — Community research and publications on adjacent problems` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## Phase 4 — Community research and publications on adjacent problems

Search the same community source families for potentially adaptable work in other domains or scientific problem settings. In addition to techniques and features, identify practical implementations, data capture methods, operational constraints and lessons that may transfer. Validate applicability, licensing and reproducibility where relevant. Record why a finding belongs to an adjacent area and how a test would establish its value.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 2 --step mdlc-stage-02-step-04 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 2 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 2 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 2 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
