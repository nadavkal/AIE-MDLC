---
name: mdlc-stage-03-step-06
description: Execute Stage 03 Phase 6 — New data generation opportunities per spec/stages/03-data-discovery-and-feasibility-assessment.md
---

## Spec authority

Source: `spec/stages/03-data-discovery-and-feasibility-assessment.md`, section `## Phase 6 — New data generation opportunities` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## Phase 6 — New data generation opportunities

Explicitly reason about data not yet generated in the organization. Analyze the business environment and application code to understand where useful information could be observed or collected. Use the knowledge base to suggest additional instrumentation, behavioral events, touch or interaction measurements where appropriate, surveys, business process signals, human annotation or novel ground-truth collection mechanisms. For each proposal specify the scientific question and data gap it addresses, what entity/event/value would be captured, measurement and timestamp semantics, how and where collection could occur, intended coverage, estimated cost and effort, time to accumulate enough history or labels, privacy/consent and operational implications, expected value and proposed validation experiment. Do not claim benefit without evidence; estimate and rank as a hypothesis.

For example, literature may reveal that touch-gesture sequences are useful, while the product currently logs only page views. The discovery agent can propose an authorized first-party event schema to record gestures and link them at an appropriate grain, rather than pretending missing interaction signals are recoverable. The actual design and implementation of instrumentation or acquisition is a separately authorized action, not a hidden side effect of discovery.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 3 --step mdlc-stage-03-step-06 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 3 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 3 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 3 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
