# Stage 3 — Data Discovery and Feasibility Assessment

> Design baseline — specification only, not an implementation claim.

## Objective and rationale

Discover, understand, validate and expand the data available for the candidate scientific problems from Stage 1, informed by Stage 2. The agent must understand not merely what data exists, but how reality is represented by that data, what is missing from the representation, and how that representation could be improved. It is an active contributor to the company's data infrastructure, not merely a consumer. Distinguish three acquisition paths: discover existing internal data, acquire already available external data, and propose generation of genuinely new first-party data.

## Inputs

- Approved business context, rulebook, definition register, candidate problem portfolio, evaluation goals and operational constraints.

- Scientific knowledge base, data requirements, candidate signals, representations, methods and hypotheses, including adjacent-domain insights.

- Authorized access to candidate data systems, schemas, application code, documentation, logs, APIs, metadata catalogs and relevant business owners. Record sources that are unavailable and why.

## Phase 1 — Recursive data discovery

Search accessible internal databases, warehouses, lakes, application logs, telemetry, event streams, APIs, documents, third-party integrations, existing pipelines, source code and system dependencies. Begin from authorized sources and follow relationships: schema references and keys, code that emits or reads events, pipeline inputs and outputs, integrations, service dependencies, documentation references and discovered source metadata. Each discovery may reveal further sources. Track investigated sources, candidate sources, inaccessible sources, reasons for exclusion, unexplored areas and discovery coverage. Record evidence and ownership; respect access restrictions and request permission only where material. Do not equate lack of access with data nonexistence or silently bypass controls.

Map sources to the scientific questions and business entities. Search for signals not explicitly mentioned in the initial request, including historical data, unused fields, logs and operational events, if within the rulebook. Use the company's codebase and business environment to understand instrumentation and processes, not simply rely on schema names.

## Phase 2 — Semantic understanding and validation

Resolve what discovered fields, events and source tables actually represent. Cross-reference source code, observed records, data documentation, business definitions, owners and collection mechanisms. Record mismatches between names, types, documentation and actual meaning. Distinguish directly observed phenomena from inferred representations, operational proxies and derived values. Validate units, types, timestamps, business definitions and source-of-truth relationships at an initial level.

Investigate the data-generating process: why and when a record is emitted, whether it is automatic or human-entered, business events triggering collection, eligible population, collection coverage, instrument changes, sampling or consent behavior, data retention, operational failures, and which behaviors or populations are not observed. Missing behavioral data could mean inactivity, technical failure, unsupported device, consent not granted, or another unknown cause; do not treat these as interchangeable. Record possible collection bias, missingness mechanisms and confidence, using preliminary checks rather than comprehensive Stage 4 statistics. Ask the appropriate owner when a material semantic question remains unresolved.

## Phase 3 — Entity mapping and integration assessment

Discover the business entities, identifiers, relationships, granularity and cardinalities of source data. Map keys and identifier namespaces; assess identity stability, collision risks, missing identifiers, relationship history, anonymous versus authenticated identities and potential identity-resolution alternatives. Determine whether sources can be meaningfully linked across time and grain, with what matching confidence. For example session-level touch events may need linking to customer-level purchase histories; multiple sessions from one customer are not independent observations and anonymous identities can be partial.

Investigate one-to-one, one-to-many and many-to-many relationships, preliminary match coverage, join feasibility, potential duplication/explosion, temporal alignment, provenance and entity leakage risks. Record whether mapping is verified, estimated or unknown. Map physical records to approved definition versions and candidate observation units. Do not construct the final integrated dataset here; Stage 5 implements justified joins and validates the results.

## Phase 4 — Data and target feasibility assessment

Perform preliminary profiles of coverage, sample availability, historical depth, population, granularity, formats, missingness, source freshness, quality indicators and relevant data distributions when necessary to establish initial feasibility. Identify obvious broken instrumentation, unreliable sources or inconsistent time periods. Avoid duplicating comprehensive Stage 4 exploration.

Assess each candidate target: Does a reliable ground-truth signal exist? How was it generated, by whom and why? Does it match the approved business definition, intended observation unit and time horizon? Are labels human judgments, observed outcomes, operational proxies, weak heuristics or retrospective constructs? Which cases are ambiguous, delayed, censored, unavailable or selectively labeled? Can negative outcomes be distinguished from unobserved events? Are alternative acquisition or labeling mechanisms required? Record uncertainties and candidate label constructions; Stage 5 performs reproducible label construction.

Investigate operational availability: distinguish historical availability from actual prediction-time availability. Identify event, ingestion, processing, scoring-availability and revision timestamps where relevant; check latency, downstream dependencies, retention, access frequency, compute and production constraints, feature or target leakage and whether proxies become available only after the outcome. A historical record may have existed at event time but not been accessible at the as-of cutoff. Identify the intended prediction context and whether each source can actually support it. Treat unverified timings as risks, not established facts.

Check privacy, security, allowed/forbidden data, access controls, licensing, usage restrictions and operational cost. For each scientific formulation identify which data requirements appear satisfied, partially satisfied, unsupported, unknown or prohibited. A preliminary feasibility finding is provisional and can be overturned by EDA; do not equate source availability with predictive usefulness.

## Phase 5 — External data discovery

Use scientific requirements, prior-art findings and business context to identify publicly available or otherwise authorized external datasets, open-data repositories, external APIs, public signals and third-party data sources. Search for potentially useful data beyond the company's current systems, including free online sources when suitable. Explain the value hypothesis, relevance to the target or behavior, coverage, granularity, freshness, reliability and provenance, entity alignment, historical and future availability, licensing, lawful usage, restrictions, acquisition and integration cost, and operational dependencies. Document sources that are inaccessible, unverified or disallowed. External data may differ in population, timing or semantic definitions; assess transferability rather than assuming comparability. Acquisition, purchase or disclosure requires the proper authorization; do not silently incur costs or violate the rulebook.

## Phase 6 — New data generation opportunities

Explicitly reason about data not yet generated in the organization. Analyze the business environment and application code to understand where useful information could be observed or collected. Use the knowledge base to suggest additional instrumentation, behavioral events, touch or interaction measurements where appropriate, surveys, business process signals, human annotation or novel ground-truth collection mechanisms. For each proposal specify the scientific question and data gap it addresses, what entity/event/value would be captured, measurement and timestamp semantics, how and where collection could occur, intended coverage, estimated cost and effort, time to accumulate enough history or labels, privacy/consent and operational implications, expected value and proposed validation experiment. Do not claim benefit without evidence; estimate and rank as a hypothesis.

For example, literature may reveal that touch-gesture sequences are useful, while the product currently logs only page views. The discovery agent can propose an authorized first-party event schema to record gestures and link them at an appropriate grain, rather than pretending missing interaction signals are recoverable. The actual design and implementation of instrumentation or acquisition is a separately authorized action, not a hidden side effect of discovery.

## Phase 7 — Gap analysis and prioritization

Compare source coverage and proposed acquisitions with every candidate formulation and candidate method's requirements. Classify gaps: existing but undiscovered or inaccessible data; broken or unreliable instrumentation; incompatible granularity or identifiers; insufficient historical/label/population coverage; data not available when needed in production; prohibited data; external data opportunity; entirely new first-party collection opportunity. Distinguish blocking gaps from desirable enhancements. Identify overlooked signals and alternative problem formulations suggested by discovery.

Rank sources, collection and acquisition proposals by expected incremental scientific contribution, business value, reliability, integration and operational feasibility, cost, implementation effort, acquisition/collection time, risk and constraint compliance. Avoid false precision where information is inadequate; record qualitative or quantitative estimates with uncertainty and assumptions. Define an experiment or future evidence check to validate the value. Decide if the expected marginal value justifies further discovery or acquisition. Do not assume expensive data is preferable to free or existing data, or vice versa.

## Phase 8 — Independent verification and routing

Review discovery coverage, source provenance, semantics, data generation, entity mapping and join feasibility, label and production-time assumptions, collection bias, rulebook compliance, acquisition/collection proposals and gap prioritization. Check consequential claims against source records/code, metadata and owner confirmation. Identify unsupported assertions and hidden assumptions. Independently challenge whether a different available signal or framing is better. Record the verdict, unresolved blockers and recommended routing.

Possible outcomes: proceed to Stage 4 with sufficient access and understood risks; continue recursive discovery if valuable questions remain; request access or authorized acquisition/new data generation; return to Stage 2 for methods or data needs uncovered; return to Stage 1 when the objective, definition, permissible data or candidate formulation needs material revision; or document current infeasibility with evidence. Discovery may proceed in parallel for already approved independent questions, but unresolved critical access, semantic or leakage risks prevent dependent analysis.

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
