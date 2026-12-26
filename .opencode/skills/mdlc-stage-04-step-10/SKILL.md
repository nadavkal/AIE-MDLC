---
name: mdlc-stage-04-step-10
description: Execute Stage 04 Phase 10 — Independent verification and completion routing per spec/stages/04-adaptive-raw-data-eda.md
---

## Spec authority

Source: `spec/stages/04-adaptive-raw-data-eda.md`, section `## Phase 10 — Independent verification and completion routing` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## Phase 10 — Independent verification and completion routing

An independent agent challenges sampling representativeness, protected-test integrity, definition and source alignment, code and statistical methods, uncertainty, multiple comparisons, interpretation, population/temporal stability, leakage assessments and the connection between evidence and recommendations. Reproduce consequential analyses using recorded code, snapshot and seed, or independently investigate with equivalent permitted evidence; record matching results or discrepancies. Question alternative explanations and counterexamples. Confirm no objective data defect has been confused with valid uncommon behavior and no critical bias or target limitation was ignored. Reviewer assesses the analysis, not merely checks that a report exists. Unresolved consequential discrepancies trigger rework or blocking.

Stop when critical questions have sufficiently robust evidence for next-step decisions, independent review passes, and marginal investigation benefits diminish or budget is exhausted. Record the reason and residual uncertainty. A budget limit does not waive unresolved critical risks. Route: proceed to Stage 5 with evidence-backed recommendations; continue local EDA for unresolved informative questions; return to Stage 3 for structural gaps or malformed/missing data requiring source investigation; return to Stage 2 when findings suggest unexplored methods or scientific questions; return to Stage 1 if the objective, population, definition, target or decision timing is infeasible or needs revision; or document infeasibility. Later changes in distributions, cohort composition or target prevalence require reassessing Stage 4 conclusions.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 4 --step mdlc-stage-04-step-10 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 4 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 4 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 4 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
