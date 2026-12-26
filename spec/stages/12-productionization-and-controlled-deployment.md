# Stage 12 — Productionization and controlled deployment

> Design baseline — specification only, not an implementation claim.

## Objective, inputs and completion boundary

Transform the accepted model into a reproducible, secure, integrated, observable, resilient and economically viable production capability. Offline acceptance in stage 11 validates the model in its evaluation context; stage 12 validates the entire real production system and business decision flow. Passing stage 11 is necessary, but not sufficient, for production acceptance.

Inputs include the accepted model artifact, preprocessing and feature pipelines, schema, training and evaluation evidence, version and lineage records, target and evaluation definitions, business constraints, data availability assumptions, and any relevant deployment restrictions. Confirm which upstream assumptions remain valid in production. A model is not presumed production-ready merely because its offline metrics are strong.

Stage 12 ends only when the authorized release has been executed, demonstrated sufficient initial stability against agreed criteria, and handed over to stage 13 with the required monitoring, ownership, recovery procedures and evidence. Long-term monitoring and improvement belong to stages 13 and 14. For delayed outcomes, initial stability may be established only for observable guardrails; unresolved longer-term performance remains recorded and monitored, not represented as verified.

## 12.1 Production context discovery

Establish the actual environment before prescribing an architecture or release strategy. Revisit the business case, decision frequency, cost of errors, decision users, business workflows, downstream actions, risk, constraints, infrastructure and stakeholders.

- Determine whether inference is real-time, scheduled batch, asynchronous, embedded, edge, stateful or human-assisted. Understand the decision timing, volume, peak workloads, availability and resource constraints.

- Map upstream sources, feature availability and freshness, production access, data processing, downstream consumers, thresholds and actions. Identify missing infrastructure and integrations rather than assuming they exist.

- Establish whether the production environment differs from training or validation: population, traffic acquisition, missing values, timing, feature definitions, distribution, source coverage, security boundaries, geography and operational context.

- Identify state, feedback loops and dependencies on historical information, caches or continuously updated features. Predictions may alter future inputs, labels or behavior (for example, fraud blocking, recommendations and pricing).

- Determine whether ground truth is available, how it arrives, whether it is delayed, incomplete, biased or absent, and which proxy signals may be usable. Record what cannot be verified at release time.

- Identify previous models, fallback options, human processes and alternatives. New capabilities may have no previous model. A fallback may be a safe rule, abstention, queue, manual review or controlled unavailability rather than a model.

- Establish which decisions or actions are irreversible, which can be recovered, and who has authority to approve, intervene or stop operation. Identify privacy, security, business and compliance constraints as applicable.

- Output: a production context record, dependency inventory, requirements, identified assumptions, risk register and proposed approach. Unknowns require evidence, mitigation, or explicit acceptance before progressing when material.

## 12.2 Production architecture and deployment design

Create the serving and integration design based on discovery, not a generic deployment pattern. Define the inference mechanism, interfaces, input/output contracts, schema and data flows, required infrastructure, feature computation or retrieval, state management, access model and dependency boundaries.

- Define service and business requirements: latency, throughput, availability, scalability, capacity, resource limits, cost ceilings, error tolerance, decision deadlines and business quality guardrails. Where appropriate, define expected and extreme workload scenarios and cost per unit of inference or decision.

- Define the complete production decision contract: prediction scores and types, calibration assumptions, thresholds, abstention or uncertainty policies, postprocessing, downstream business logic, and how invalid or missing outputs are handled. Test the action triggered by a prediction, not just the score.

- Specify version compatibility for schemas, features, models, pipelines and consumers; design migrations, backward compatibility or explicit coordinated upgrades when necessary. Include state and data migration where applicable.

- Select feasible release mode based on deployment architecture, business risk, traffic, state and reversibility: shadow mode, canary, limited population, phased rollout, or an immediate controlled cutover. Gradual release is preferred only when feasible and meaningful; it is not mandatory.

- Design rollback, fallback, interruption and recovery procedures. Identify irreversible downstream effects separately from recoverable model or service state. Establish guardrails, intervention triggers, owners and authority before release.

- Define telemetry and evidence needs to support stage 13, including prediction and feature lineage, downstream outcomes, costs, health and versions. Balance traceability, privacy, security, retention, storage cost and diagnostic usefulness.

- Output: architecture and release design, contracts, capacity/cost expectations, state and dependency plan, acceptance criteria, telemetry design, recovery design and risk controls.

## 12.3 Production implementation

Package and integrate the model, feature and preprocessing pipelines, inference code, postprocessing, business decision logic, data and state dependencies, and interfaces. Build required infrastructure if absent.

- Produce reproducible model and pipeline artifacts and versioned configuration; pin and check dependencies, establish artifact identity and provenance, and associate each release with tested code and data versions where feasible.

- Align feature transformations, schema, missing-value behavior, scaling, category handling, ordering and data freshness across training and serving. Shared code alone does not prove parity: timing, data availability and runtime semantics can still differ.

- Implement service or job lifecycle, load handling, resource limits, retries, idempotence and state consistency as relevant to the serving architecture. Ensure downstream consumers receive the expected outputs with compatible semantics.

- Ensure the production decision logic is configured and independently testable, including thresholds, fail-safe behavior and fallback. Avoid silently changing the originally approved business definition.

- Implement security controls appropriate to the context: access, authentication/authorization, secret handling, dependency checks, data protection and safe logging. Minimize sensitive information in telemetry.

- Output: versioned, reproducible production implementation and integration/configuration records with traceability to the accepted upstream model.

## 12.4 Operational safeguards

Implement the protections and operational mechanisms required to make the capability supportable, diagnosable and safe from its first production use.

- Install monitoring and observability hooks for service health, traffic, input quality, freshness, schema validity, predictions, model and pipeline versions, downstream actions, available labels/outcomes and business indicators. This is infrastructure and initial release monitoring; stage 13 defines the ongoing monitoring operation.

- Define and exercise failure handling for missing/stale features, invalid inputs and predictions, dependency outages, overload, failed jobs, cold starts and state corruption. Ensure technically valid but systematically wrong predictions can also be investigated.

- Provide alerting, runbooks, routing, escalation, intervention authority, and assigned ownership of service, model, data, business and incident decisions as appropriate. Confirm someone can receive and act on an alert in the relevant time window.

- Verify access controls, privacy protections, logging/retention and dependency/security checks. Record any special requirements and their evidence.

- Implement rollback, fallback and recovery; test whether restoring a previous version restores service, compatibility and state. Explicitly account for actions already taken that cannot be undone, and identify mitigation or remediation.

- Output: working telemetry, dashboards and initial alerts, operational runbooks, ownership, security and privacy safeguards, and recovery mechanisms.

## 12.5 Production readiness testing

Use staging or the strongest feasible representative pre-release validation environment. Evaluate the entire system end to end rather than merely rerunning the offline model test. Tests must be linked to acceptance requirements and reproducible evidence.

- Data and training-serving parity: validate feature availability, freshness, schema, timing, missingness, semantics, numerical consistency, and actual serving transformations against training expectations. Test realistic and extreme inputs and unusual populations.

- Integration and version compatibility: run the end-to-end flow across upstream sources and downstream actions. Verify compatibility of old/new consumers and boundary contracts, state migration, or coordinated updates. Test threshold behavior, postprocessing and business decision logic.

- Operational performance: latency, throughput, load, concurrency, capacity, spikes, cold starts, availability, batch deadlines, resource usage and economic viability. Validate that projected operating costs do not exceed justified business value or agreed limits.

- Reliability: exercise dependency outages, degraded inputs, missing features, invalid predictions, failing jobs, fallback and recovery. Verify rollback or alternative recovery, including compatibility with prior versions and state, and identify unrecoverable consequences.

- Security/privacy and ownership: test applicable controls, alert routing, runbooks, escalation, and authority to intervene. Check observability coverage and evidence quality; avoid an alerting system that cannot diagnose faults.

- Business and risk: test the impact of model-driven actions, including risk of silent, valid-looking errors and rare cases. Record which outcome metrics cannot yet be validated because production ground truth is delayed or missing.

- Output: test plan, results, failures and remediation, residual-risk register, readiness assessment and release evidence.

## 12.6 Independent verification and production release approval

A separate production acceptance gate is required after stage 11. An independent verifier reviews architecture, implementation, requirements, evaluation and test evidence, operational safeguards, deployment plan and accepted risks. Verification is not merely a successful code or pipeline run.

- Check that all material risks have a verified mitigation or explicit residual-risk acceptance by an authorized stakeholder; identify blockers and require remediation or escalation. Mandatory business/security guardrails cannot be silently relaxed.

- Verify the planned release mode is feasible and justified, that guardrails and intervention conditions are defined, and that recovery is understood (including irreversible effects and absence of previous model).

- Provide the human release decision-maker with the approved model and implementation version, readiness evidence, business and cost expectations, identified uncertainties, risks, operational ownership, release plan and recovery evidence.

- Obtain explicit human authorization before production deployment. The agent prepares the evidence and proposed release; the production release decision and authorization are human-controlled. If authorization is denied or evidence is insufficient, return to implementation or testing as appropriate.

- Output: independent verification report, resolved blockers or accepted risks, and recorded approval/rejection with conditions and version.

## 12.7 Controlled deployment

Execute the human-authorized deployment plan, using the appropriate release strategy rather than enforcing gradual rollout. Track version, configuration, state migrations, start/stop decisions and incident evidence.

- If supported, use shadow inference (no live decision effects), a canary, limited traffic, a restricted segment, or gradual rollout. Compare conditions and observed signals against predefined guardrails and consider sample size, feedback effects and label delays.

- If gradual release is not feasible, require the strongest feasible pre-release validation, an explicit cutover plan, verified fallback or recovery, readiness of owners and close post-release observation. A direct cutover is not permission to skip controls.

- Observe service health, data and feature validity, prediction and action patterns, business guardrails and cost. Define stopping/intervention criteria ahead of time; follow authorized recovery procedures if a guardrail is breached.

- Record results and any deviations, human decisions and recovery actions. Do not treat a technically successful release as proof of long-term business success.

- Output: deployed version and release record, observations, evidence of compliance with guardrails, and any incident or recovery record.

## 12.8 Stabilization and operational handover

Confirm sufficient initial stability for the specific business case. Establish a stabilization interval and acceptance criteria commensurate with workload, risk, label availability and outcome latency. Verify that service and inference are operating, that downstream decision behavior is understood, and that costs are within justified limits.

- Confirm that observability, dashboards, alerts, incident triage, owners, runbooks, fallback and rollback are in place and usable; ensure stage 13 can monitor production from the beginning.

- Record residual risks, unresolved hypotheses, unavailable labels and delayed business outcomes, and hand over explicit monitoring obligations. Verify that responsibility and intervention authority are understood.

- Provide the release dossier: model and pipeline versions, contracts, deployment record, test and verification reports, approval, monitoring and ownership record, recovery evidence, known risks, and production acceptance status.

- Exit condition: production deployment is human-authorized and complete, initial stability has been demonstrated to the feasible extent, material risk is addressed or accepted, and ongoing monitoring is operational.

## Stage 12 — Assumption and failure-mode register

- Offline performance transfers to production: challenge with contextual discovery, serving parity, integration tests and realistic traffic. Unknown long-term outcomes remain stage 13 obligations.

- Real-time, stateless serving is universal: test the actual architecture, state, data timing and dependencies; support batch, edge, embedded and human-assisted modes.

- Infrastructure exists: discover and build missing serving, integration and telemetry capabilities.

- Ground truth is promptly available: define lag, coverage, proxies and unresolved risks; do not confuse proxies with actual quality.

- Prior model provides fallback: verify whether it exists or devise a safe alternative; test state and downstream recovery.

- Predictions do not influence future data: map feedback effects and resulting label availability.

- Technical stability proves business value: require decision-level and economic validation.

- Deployment can always be gradual or automated: use feasible release methods and human approval; an immediate cutover still requires controls.

- Versions will remain compatible: explicitly verify schemas, pipelines, model interfaces and consumers.

- Shared code guarantees training-serving parity: validate actual values, timing, freshness and missingness in production.

- Silent failures will be visible: design diagnostic evidence and outcome monitoring from day one.

- Rare events and unusual populations can be ignored: test extreme loads, cold starts, failure scenarios and vulnerable/critical segments.

- Rollback undoes every effect: verify model and application recovery separately from already-triggered decisions.

- Someone will accept the risk: assign actual authority, obtain explicit acceptance and retain independent evidence.
