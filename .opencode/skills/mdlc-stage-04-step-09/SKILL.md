---
name: mdlc-stage-04-step-09
description: Execute Stage 04 Phase 9 — Evidence synthesis, recommended actions and Stage 5 boundary per spec/stages/04-adaptive-raw-data-eda.md
---

## Spec authority

Source: `spec/stages/04-adaptive-raw-data-eda.md`, section `## Phase 9 — Evidence synthesis, recommended actions and Stage 5 boundary` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## Phase 9 — Evidence synthesis, recommended actions and Stage 5 boundary

Produce a prioritized data-decision matrix. For each source, field, population, period or potential treatment, record scope, evidence and analysis references, quantitative or qualitative impact with uncertainty, business/scientific rationale, proposed action (include, exclude, prioritize, acquire, investigate, repair recommendation or retain alternative), severity, confidence, dependencies, risk and next owner. Include known defects and suspected issues; distinguish objective errors from uncertain treatments. Recommend alternative treatments where evidence is inconclusive rather than irrevocably selecting one before experiments.

Stage 4 must not silently modify raw data. Exploration may create read-only views or sample copies and quantify hypothetical treatments for evidence, but actual persistent cleaning, deduplication, corrections, filtering, joins, label construction and experimental dataset design belong to Stage 5. Learned imputations, normalization, class balancing, ambiguous outlier treatment or other modeled transformations may remain configurable experimental alternatives for later stages. Preserve immutable raw data and treatment rationale. Stage 5 must quantify material effects of its choices before and after on population coverage, distributions, target prevalence and potential selection bias, and return for additional Stage 4 EDA when changes materially alter the data.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 4 --step mdlc-stage-04-step-09 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 4 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 4 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 4 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
