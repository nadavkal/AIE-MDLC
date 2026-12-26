---
name: mdlc-stage-03
description: Manage Stage 03 flow, dependencies, review and gate for Stage 3 — Data Discovery and Feasibility Assessment
---

## Spec authority

`spec/stages/03-data-discovery-and-feasibility-assessment.md` is authoritative. Shared rules: `spec/contracts.md`; architecture and roles: `spec/architecture.md`. If the current project has no `spec/` directory, read them from `~/repos/AIE-MDLC/spec/`.
This manager contains flow, entry/exit conditions, ordering, routing and handoff requirements, not the scientific procedure.

## Objective and rationale

Discover, understand, validate and expand the data available for the candidate scientific problems from Stage 1, informed by Stage 2. The agent must understand not merely what data exists, but how reality is represented by that data, what is missing from the representation, and how that representation could be improved. It is an active contributor to the company's data infrastructure, not merely a consumer. Distinguish three acquisition paths: discover existing internal data, acquire already available external data, and propose generation of genuinely new first-party data.

## Inputs

- Approved business context, rulebook, definition register, candidate problem portfolio, evaluation goals and operational constraints.

- Scientific knowledge base, data requirements, candidate signals, representations, methods and hypotheses, including adjacent-domain insights.

- Authorized access to candidate data systems, schemas, application code, documentation, logs, APIs, metadata catalogs and relevant business owners. Record sources that are unavailable and why.

## Ordered step skills

1. `mdlc-stage-03-step-01` — Phase 1 — Recursive data discovery
2. `mdlc-stage-03-step-02` — Phase 2 — Semantic understanding and validation
3. `mdlc-stage-03-step-03` — Phase 3 — Entity mapping and integration assessment
4. `mdlc-stage-03-step-04` — Phase 4 — Data and target feasibility assessment
5. `mdlc-stage-03-step-05` — Phase 5 — External data discovery
6. `mdlc-stage-03-step-06` — Phase 6 — New data generation opportunities
7. `mdlc-stage-03-step-07` — Phase 7 — Gap analysis and prioritization
8. `mdlc-stage-03-step-08` — Phase 8 — Independent verification and routing

Execute in adaptive order per the step's own decision rules; route backward or repeat with a recorded rationale. Do not skip a step unless the stage spec permits it and the rationale is recorded.

Step outcomes: completed, repeat, return to an earlier step or stage, await information or human decision, blocked, infeasible.

## Data catalog and feasibility contracts

Every source record should contain a stable source ID/version, owner, system/location and access method, permissions, provenance and upstream/downstream dependencies, entity/grain, key semantics, candidate fields or events, business definition references, collection mechanism and populations, coverage/history/retention, event/ingestion/availability/revision timing, initial profiling evidence, limitations and risks, linkage feasibility, data classification, use restrictions, scientific hypotheses and relevant literature references, status and reviewer confidence.

Entity-map records identify entity definitions and versions, keys, source relationships, cardinality, matching logic, confidence, temporal constraints, unresolved identity gaps and intended model observation. Feasibility records link a candidate formulation to required signals, labels and operational context; classify each requirement and provide evidence, gaps and next action. Data acquisition and new collection proposals identify hypothesis, expected value with uncertainty, source or collection method, feasibility, cost, time, compliance, dependencies, owner, authorization state and subsequent evaluation.

## Deliverables and completion

- Living source catalog, data semantics and business-definition mapping, discovery ledger and source coverage assessment.

- Entity and lineage maps, integration feasibility and timing/availability evidence.

- Candidate signals, target/ground-truth alternatives and formulation-specific preliminary feasibility findings.

- Known limitations, quality concerns, missing populations, collection and integration risks, bias/leakage/privacy constraints.

- Prioritized data gaps, external acquisition and new collection recommendations with rationale, costs, timing, authorization and validation plans.

- Independent review verdict, routing decision and explicit investigation questions for Stage 4.

Complete when sufficient authorized relevant data is understood to support meaningful raw-data investigation, key semantic and timing assumptions are documented, important requirements and gaps have been assessed, and independent verification passes or identifies nonblocking limitations. An infeasible candidate is not concealed; state why and whether alternative framing or collection can resolve it. Discovery is a living process; unanticipated gaps in Stage 4 or later reopen Stage 3 without requiring unrelated discovery to restart.

## Independent review and gate

1. Assemble a limited evidence kit (task/scope, applicable rules and acceptance criteria, relevant inputs and permissions, code and artifact versions, results, known limitations) — not the full producer conversation. See `mdlc-independent-review`.
2. Launch `mdlc-reviewer` in a fresh read-only child session; record any added evidence.
3. `python3 -m mdlc review request --stage 3 --kit '<json>'`
4. `python3 -m mdlc review record --stage 3 --reviewer reviewer:<session-id> --outcome pass|changes_requested|blocked --scope '...' --inputs '...' --checks '...'`
5. `python3 -m mdlc gate check --stage 3` then `python3 -m mdlc gate complete --stage 3` only when unblocked.

Budget exhaustion or an unresolved consequential discrepancy does not waive a critical control. Human release/definition approvals are enforced by `python3 -m mdlc approve` and are outside model discretion.
