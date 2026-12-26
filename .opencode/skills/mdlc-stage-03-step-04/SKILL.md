---
name: mdlc-stage-03-step-04
description: Execute Stage 03 Phase 4 — Data and target feasibility assessment per spec/stages/03-data-discovery-and-feasibility-assessment.md
---

## Spec authority

Source: `spec/stages/03-data-discovery-and-feasibility-assessment.md`, section `## Phase 4 — Data and target feasibility assessment` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## Phase 4 — Data and target feasibility assessment

Perform preliminary profiles of coverage, sample availability, historical depth, population, granularity, formats, missingness, source freshness, quality indicators and relevant data distributions when necessary to establish initial feasibility. Identify obvious broken instrumentation, unreliable sources or inconsistent time periods. Avoid duplicating comprehensive Stage 4 exploration.

Assess each candidate target: Does a reliable ground-truth signal exist? How was it generated, by whom and why? Does it match the approved business definition, intended observation unit and time horizon? Are labels human judgments, observed outcomes, operational proxies, weak heuristics or retrospective constructs? Which cases are ambiguous, delayed, censored, unavailable or selectively labeled? Can negative outcomes be distinguished from unobserved events? Are alternative acquisition or labeling mechanisms required? Record uncertainties and candidate label constructions; Stage 5 performs reproducible label construction.

Investigate operational availability: distinguish historical availability from actual prediction-time availability. Identify event, ingestion, processing, scoring-availability and revision timestamps where relevant; check latency, downstream dependencies, retention, access frequency, compute and production constraints, feature or target leakage and whether proxies become available only after the outcome. A historical record may have existed at event time but not been accessible at the as-of cutoff. Identify the intended prediction context and whether each source can actually support it. Treat unverified timings as risks, not established facts.

Check privacy, security, allowed/forbidden data, access controls, licensing, usage restrictions and operational cost. For each scientific formulation identify which data requirements appear satisfied, partially satisfied, unsupported, unknown or prohibited. A preliminary feasibility finding is provisional and can be overturned by EDA; do not equate source availability with predictive usefulness.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 3 --step mdlc-stage-03-step-04 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 3 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 3 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 3 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
