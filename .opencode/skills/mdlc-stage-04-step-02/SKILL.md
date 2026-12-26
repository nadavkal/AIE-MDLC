---
name: mdlc-stage-04-step-02
description: Execute Stage 04 Phase 2 — Representative, reproducible and adaptive raw-data sampling per spec/stages/04-adaptive-raw-data-eda.md
---

## Spec authority

Source: `spec/stages/04-adaptive-raw-data-eda.md`, section `## Phase 2 — Representative, reproducible and adaptive raw-data sampling` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## Phase 2 — Representative, reproducible and adaptive raw-data sampling

Establish the relevant population, units, eligible time windows and source coverage. Use defensible sampling that reflects intended business populations, time periods, cohorts, customer types, rare events and relevant contexts. Consider random, stratified, grouped, temporal, targeted or full-population analyses where appropriate; no single sampling technique is mandated. Account for repeated entities, clustering, dependent events, seasonality and data-collection changes. Explicitly protect the final independent test set and avoid using it to guide sampling choices or conclusions.

Record snapshot/source versions, query/code, filters used solely to define exploration scope, sampling frame, eligibility, unit, seed, inclusion probabilities or weights where relevant, sample counts, coverage, observed representation and limitations. If deliberately oversampling rare cases, do not interpret oversampled distributions as population prevalences without appropriate weighting or a representative companion sample. Compare samples to the population using allowable aggregate information; investigate coverage bias and insufficient sample size. Adaptively expand or refine sampling when evidence suggests underrepresented groups, rare behavior, unstable patterns or weak precision. Preserve each sample version and reason for change. Repeated exploration is not independent confirmation: use fresh development samples or appropriate correction when consequential findings require corroboration.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 4 --step mdlc-stage-04-step-02 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 4 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 4 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 4 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
