---
name: mdlc-stage-01-step-04
description: Execute Stage 01 Phase 4 — Versioned business definition discovery per spec/stages/01-business-discovery-and-scientific-formulation.md
---

## Spec authority

Source: `spec/stages/01-business-discovery-and-scientific-formulation.md`, section `## Phase 4 — Versioned business definition discovery` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## Phase 4 — Versioned business definition discovery

Create a first-class definition register, not an informal glossary. Define relevant terms, entities, behaviors, events, states, outcomes and metrics in their business context. Each definition records a stable ID/version, term, operational meaning, accountable owner, scope and applicable entity, time window and effective dates, inclusions, exclusions, edge cases and exceptions, examples and counterexamples, supporting evidence and unresolved ambiguity. Define what is observed and how it could plausibly be measured; separate business meaning from its eventual implementation as a label or feature.

The user specifically pointed out that churn is context-dependent, not a reusable label:

- SaaS: account cancellation or non-renewal, and possibly declining seat usage or changes in contract/expansion behavior. Distinguish account from individual user and cancellation from inactivity.

- Online clothing e-commerce: a failure to return within a meaningful purchasing cycle may be informative; frequency and seasonality affect what inactivity means.

- Online hardware or tools: purchasing and replacement cycles may be long and irregular, so a year without purchase could be normal rather than churn.

These are illustrative possibilities, not universal definitions or fixed windows. Different populations and behaviors can be separate scientific problems. Define entity, behavior, horizon and intervention context before labeling or modeling. The register should prevent accidental semantic drift: datasets, labels, metrics, feature interpretations and experiments cite the exact relevant definition version. Resolve conflicting or incomplete definitions with evidence and accountable owners; changes reopen affected work.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 1 --step mdlc-stage-01-step-04 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 1 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 1 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 1 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
