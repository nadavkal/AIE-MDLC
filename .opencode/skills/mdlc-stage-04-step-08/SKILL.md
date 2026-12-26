---
name: mdlc-stage-04-step-08
description: Execute Stage 04 Phase 8 — Iterative hypothesis-driven analysis and statistical rigor per spec/stages/04-adaptive-raw-data-eda.md
---

## Spec authority

Source: `spec/stages/04-adaptive-raw-data-eda.md`, section `## Phase 8 — Iterative hypothesis-driven analysis and statistical rigor` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## Phase 8 — Iterative hypothesis-driven analysis and statistical rigor

Repeat observe → hypothesize → design a targeted investigation → execute → assess evidence → independently verify consequential findings → learn → decide next question. Each new investigation states its rationale, expected value, assumptions, sample version, method, relevant comparator, falsifiable expectation and decision relevance. Prioritize according to business relevance, expected information gain, unresolved risk and budget; stop low-value repetitive investigations.

Distinguish statistical significance from practical/scientific or business significance. Record effect sizes and uncertainty, relevant sample sizes and denominators, effective sample size or dependence assumptions, and appropriate uncertainty estimates. Consider clustered/repeated observations, temporal dependence, multiple comparisons and selection of exploratory hypotheses. Do not overclaim significance from adaptive searching; distinguish exploratory findings from confirmatory evidence and use fresh allowed development data or suitable corrections when necessary. No fixed p-value, effect threshold or sample size is assumed across all projects; choose methods and thresholds appropriate to the question, and record why. Negative, contradictory and unstable findings are valuable and should persist alongside positive ones.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 4 --step mdlc-stage-04-step-08 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 4 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 4 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 4 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
