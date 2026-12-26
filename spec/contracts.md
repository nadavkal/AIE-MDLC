# Shared lifecycle and execution contracts

> Design baseline — specification only, not an implementation claim.

> Collected from the frozen source specifications. See README.md for precedence.

## Lifecycle topology

Stages are logically ordered but not a one-way waterfall. Stage 1 establishes the business rulebook and definitions before data is allowed to define the problem. Stage 2 reviews literature before formal data discovery. Stage 3 discovers and evaluates existing, external and potentially generatable data. Stage 4 investigates raw data and recommends treatments. Stage 5 consumes the evidence and executes justified preparation. New evidence can reopen any upstream stage; avoid redoing unaffected work. Preserve versions, rationale and dependency references and invalidate or reverify downstream artifacts when an upstream assumption or definition materially changes.

- Stage 1: business context, rulebook, definition register, candidate scientific formulations, business success framework.

- Stage 2: living scientific knowledge base with four literature review phases, transferable candidates, evidence and research gaps.

- Stage 3: living data catalog, entity and lineage maps, candidate signals and targets, source feasibility, prioritized acquisition and collection opportunities.

- Stage 4: reproducible adaptive raw-data EDA evidence pack, prioritized include/exclude/acquire/investigate decisions, hypotheses, quality and risk findings, gap/remediation requests.

## Agent responsibilities and controls

The producing agent plans and executes investigations, records source evidence and uncertainty, and submits stage outputs. An independently tasked reviewer challenges consequential assumptions, reproduces findings as appropriate, and tests compliance with the business rulebook, scientific integrity and the completion criteria. Review is not a second ungrounded assertion: it records checked evidence, reproduction results, defects, severity and a reasoned verdict. The orchestrator maintains durable project state, dependencies, stage budgets, work queues, review status and routing; it enforces gates and permission boundaries outside model discretion. Agents may use specialized workers and cost-appropriate models where useful, but the division of labor and model selection are implementation choices.

Search available authorized evidence first; ask the relevant decision owner only when a material ambiguity cannot be resolved reliably. Clarifications specify the uncertainty, evidence already inspected, options and downstream consequence; record the owner, answer, date and decision. Significant rulebook or business-definition changes require the relevant business owner's approval. No agent may redefine the objective to make a weak result appear successful or assume permission to collect, purchase, disclose or modify data.

## Scientific integrity

- Preserve immutable raw data and reproducible snapshots or version references. Treat exploratory findings and inferred semantics as provisional until supported.

- Use data available at the intended prediction or decision cutoff: consider event time, ingestion time, actual availability, revisions, delayed labels and post-outcome signals. Protect against target, temporal, entity and train–validation leakage.

- Plan protected independent evaluation data before target-informed exploration. Do not explore, tune, select features, estimate data-driven treatment thresholds or change decisions using the final test set. If protection fails, quarantine the contaminated evaluation partition and define a new independently valid protocol, recording the breach.

- Use appropriate temporal and/or grouped partitions based on the intended deployment scenario. Repeated observations of the same entity may not be independent; legitimate repeat-entity forecasting requires point-in-time integrity, whereas evaluation on unseen entities demands entity separation. If target or population changes materially, reassess the split design.

- Distinguish objective defects from valid unusual observations. In fraud and cybersecurity, unusual behavior may be the signal. Do not irreversibly delete valid data only because it is extreme, sparse, rare or inconvenient.

- Document what is empirically verified, what is supported by literature, what is a plausible hypothesis, and what is unknown. Correlation does not establish causation; estimates of potential incremental business or acquisition value must be tested later.

## Persistent records and completion conventions

Every material artifact should have an ID and version, project and stage, producer and timestamp, referenced upstream artifact versions, scope, provenance, method/configuration and applicable budget, assumptions, uncertainties, limitations, review state and change history. Store exact queries, code, input snapshot identifiers, sampling rules, seeds, results and references where applicable. Sensitive content remains within authorized access and is not copied into evidence packs needlessly. Record decisions as proposed, approved, rejected, superseded or unresolved. Record completion as pass, conditional pass with noncritical limitations, return for rework, blocked pending information or permission, or infeasible, with evidence, owner and next action. A budget exit is not a scientific pass: unresolved critical questions block downstream work.


# Lifecycle contracts and shared rules

- Stage 5 — Data Preparation and Experimental Dataset Design: produces versioned, validated base datasets and experimental splits.

- Stage 6 — Feature Generation and Representation Design: produces a broad catalog and pipeline of candidate feature families.

- Stage 7 — Feature and Target EDA: produces scientific understanding, defect findings and experiment recommendations.

- Stage 8 — Feature Selection and Optimization: produces several scientifically justified candidate feature subsets.

- Stage 9 — Automated Feature Preprocessing and Pipeline Construction: produces configurable, validated preprocessing pipelines and transformation alternatives.

- Stage 10 — Model Exploration, Training and Optimization: produces frozen, fully fitted end-to-end finalist pipelines or a documented infeasibility finding.

- Stage 11 — Final Model Evaluation, Validation and Acceptance: delivers independent scientific, business, risk and operational verdicts.

Each stage has inputs, execution steps, outputs, feedback loops and a completion gate. The orchestrator should support revisiting earlier stages, conditional execution, and independent experiments rather than treating the stages as a one-way waterfall. Every material change must be traceable to a hypothesis, evidence or constraint. Record versions and dependencies so downstream artifacts affected by upstream changes can be invalidated and regenerated. Significant project-rule or definition changes require the relevant business owner’s approval; do not silently override the Stage 1 rulebook, permitted data or exclusions.

Scientific integrity is non-negotiable. Preserve raw data; avoid future information, target leakage, train–validation contamination and entity leakage. Use point-in-time availability, including delays and corrections, not only event timestamps. Keep the final independent test set sequestered from exploration, feature selection, preprocessing fitting, training, tuning, calibration and threshold selection. Fit learned operations within the appropriate training partition. For repeated entities or temporal data, design splits around the intended deployment situation; the correct split may be chronological, grouped, or both. Statistical uncertainty matters, particularly when observations are dependent.

Independent verification is a gate at every stage. A reviewer should challenge implementation, methodology, assumptions, evidence and conclusions, not merely repeat the producing agent’s assertions. The producing agent must retain code, data versions, configurations, seeds, outputs, rationale, limitations and unresolved issues. Scope and compute budgets constrain exploration; avoid spending more merely because another experiment is possible. Weak evidence, infeasibility and insufficient information are legitimate outcomes.


# Cross-stage operating rules

- Business-case first: interpret requirements, metrics, risk, response times and investment through the intended business decisions and their consequences.

- Evidence first: distinguish observed facts, statistical signals, proxy measures, diagnostic hypotheses, confirmed findings and unresolved uncertainties. Record negative findings and competing explanations.

- No universal architecture: real-time, batch, edge, embedded, stateful, and human-assisted systems require different controls. Choose the simplest sufficient design.

- Reproducibility and traceability: version code, models, data references, configurations, features, schemas, thresholds, decisions and evaluation evidence where relevant and permitted.

- Independent verification: the agent responsible for performing the work may not be the sole verifier of its completion. Verification must cover the objective, agreed scope, evidence, risk and budget, not only whether code or jobs run.

- Human-controlled production: autonomous research, diagnosis and candidate development do not confer authority to approve or deploy production changes. Humans retain that decision and execution responsibility. A supported automated deployment mechanism may execute an explicitly human-authorized release; no agent may independently decide to release.

- Proportional controls: risk, cost, traffic, business criticality, reversibility and operational constraints determine the degree of testing, monitoring and intervention. Missing evidence is not evidence of safety.

- Explicit residual risk: material risks must have verified mitigations or documented, explicit acceptance by an authorized human. Not all residual risks can be accepted; mandatory guardrails remain binding.

- No forced activity: a trigger does not require a new model, and a successful deployment does not justify keeping a model indefinitely.

- Controlled improvement: retain the original business requirements and mandatory guardrails unless formally revised. Learn from false alarms, failed experiments, incidents and retirement.


# Interface to Stage 5 and implementation acceptance

This is an interface specification only; the separate Stages 5–11 document remains unchanged. Stage 5 consumes the Stage 1 rulebook, objectives, constraints, allowed/forbidden data, approved definitions and candidate target semantics; Stage 2 knowledge base, supported methods and hypotheses; Stage 3 catalog, entity and lineage information, accessible raw sources and gaps; Stage 4 sampling recipes, empirical findings, quality/bias assessments, prioritized include/exclude/investigate recommendations and cohort/behavioral hypotheses.

The Stage 5 boundary is deliberate: investigate raw data and establish evidence in Stage 4; perform versioned cleaning, filtering, integration, label construction and experimental split design in Stage 5. If Stage 5 finds a local confirmed defect, fix it within Stage 5 with an auditable pipeline. If structural gaps or unreliable ground truth are exposed, return to discovery. If treatment materially changes distributions, populations, cohort composition or prevalence, repeat relevant raw-data/derived-data EDA before using the findings. If business objective, target or timing becomes infeasible, revisit Stage 1 and where appropriate Stage 2. Treat ambiguous transformations as alternatives and preserve raw data.

## Implementation acceptance scenarios

These are proposed tests for the future implementation of the agreed design, not evidence of implemented functionality.

- Context-specific churn: given SaaS, clothing retail and hardware examples, the system produces distinct versioned definitions and candidate horizons with unresolved assumptions, not one generic churn label.

- Governance: a prohibited source is discovered or a candidate method requires restricted data; the system records the conflict and refuses unauthorized use, escalating any exception to the owner.

- Literature coverage: a direct-domain query yields little; the system searches both academic and community sources across exact and adjacent problems; identifies an adaptable cross-domain method; screens results first, then records detailed methods, evidence and adaptation hypotheses.

- Literature challenge: conflicting evidence or a weak baseline appears; the knowledge base preserves both, qualifies claims and does not promise the reported benchmark in the new domain.

- Recursive discovery: an application event references another system; discover its authorized source and record lineage, semantics, availability and missingness without assuming permission or unverified meanings.

- New-data opportunity: a promising signal is not collected; produce an instrumentation proposal with scientific rationale, costs, authorization and validation plan, rather than pretending the data exists.

- Prediction-time risk: a corrected or delayed field exists historically but is unavailable at scoring time; flag the risk and prevent unsupported feasibility conclusions.

- Sample bias and rare behavior: representative sampling misses a rare cohort; adaptively expand sampling, record selection probabilities/limitations and do not report oversampled prevalence as representative.

- EDA anomaly: unusual but valid behavior is associated with a possible target; recommend further investigation, not automatic deletion, and protect the final independent test set.

- Independent verification: a consequential finding fails reproduction; record discrepancy and block the dependent completion gate pending resolution.

- Feedback: a data gap returns to Stage 3, an invalid definition to Stage 1, an unfamiliar phenomenon to Stage 2, or a changed distribution to Stage 4 with versioned downstream invalidation.

## Configurable choices not yet fixed

No specific frameworks, storage backends, agent count, model vendor, source access method, statistical thresholds, sampling sizes, iteration counts, budget amounts, review severity cutoffs or stakeholder identities were selected for the lifecycle. The project must configure those according to its business context, infrastructure, data, scientific questions and risk. The document is an implementation-ready conceptual contract, not a claim that code or empirical validation exists. The original conversation recovery was not verbatim; the finalized stage framings, explicit user examples and corrections, and the subsequently agreed refinements are incorporated, while exact implementation choices remain open.

# Implementation handoff and decisions still open

The agreed lifecycle is a specification rather than a selected implementation stack. scikit-learn-style stateful pipelines and estimator adapters are central design requirements, but storage, orchestration, infrastructure and library selections beyond illustrative candidates remain open.

- Define configurable budgets, per-stage stopping thresholds, quality thresholds, elimination batch schedule and patience tolerance, model/importance diversity and the degree of expensive verification. Ten iterations is the agreed default patience, not a universal constant.

- Define task-specific metric contracts, split policies, significance procedures, rare-subgroup obligations and minimum evidence requirements per project; lock the final metric in Stage 10 and reconcile earlier Stage 8 selection decisions.

- Choose concrete artifact schemas, version identifiers, experiment store, cache implementation, orchestration state model, review independence mechanism, and resource scheduling. These are implementation decisions; the required behaviors and outputs are described in this document.

- Define explicit business approval/exception rules and acceptance gate conflict resolution per project. Fresh test data, sufficient outcomes, and actual business impact evidence cannot be assumed available.

- Prioritize reuse of AIE principles: ambiguity resolution when objectives or definitions are unclear, independent verification, explicit scope/budget gates, versioned evidence and adaptive feedback. The ML lifecycle is experimentally driven and can validly end without a deployable model.

# Cross-stage handoffs and acceptance evidence

## Required handoff records

- Stage 11 to 12: accepted model, preprocessing/feature pipeline, evaluation and validation evidence, business objectives and requirements, schemas, lineage and known assumptions.

- Stage 12 to 13: production version, serving and decision contracts, release and approval record, readiness testing and independent verification, recovery/fallback evidence, monitoring hooks, dashboards and alerts, owners, runbooks, limitations and residual risks.

- Stage 13 to 14: qualified incident or opportunity, metrics and contextual baselines, affected population and version, diagnosis and alternative hypotheses, statistical and business impact, uncertainty, evidence including label maturity, urgency and recommendation. Confirmed material concept drift may automatically trigger the authorized candidate build.

- Stage 14 to 12: independently evaluated and human-approved intervention with versioned candidate or remedy, re-entry methodology, comparative evidence, regression and guardrail performance, expected value and costs, residual risks, scope and budget record, and release/recovery implications. Stage 12 verifies production readiness independently.

- Stage 14 to 13: monitoring improvement requests, experiment learning, expected behavioral changes and candidate/version context; after stage 12 release, observe actual behavior and resolve the originating incident.

- Stages 13/14 to 15: retirement justification, lifetime health and business evidence, risk, costs, feasibility of continued improvement, alternatives, obligations and successor status.

- Stage 15 to future projects: preserved, authorized lineage and historical evidence, retrospective, transferable lessons, known limitations, validated operating assumptions, reusable diagnostic and testing guidance.

## Decision gates and authority

Each decision requires evidence tied to the current model, pipeline, data, policies and configuration. Independent verification assesses fulfillment of requirements and agreed scope, objective and budget. Authorization must identify the decision, owner, version/scope, conditions, risks and rationale. The project has not selected named individuals or a universal organizational approval policy; these are assigned in context.

- Stage 12 production-readiness and release gate: separate from offline model acceptance. Independent verification and explicit human authorization for production release; initial stabilization must be verified for completion.

- Stage 13 investigation and workflow trigger: deterministic detection plus agent reasoning may automatically initiate an authorized stage 14 workflow once evidence meets the agreed trigger. It is not a production authorization. Critical issues route to the designated human authority and runbook.

- Stage 14 challenger/intervention acceptance gate: independent verification of research and evaluation; explicit human decision on whether to pursue production change. Return approved work to stage 12, with production authorization and checks still required. Rejection or no change may be valid.

- Stage 15 first gate: independently verified, human-authorized withdrawal, preferably reversible with recovery where feasible.

- Stage 15 second gate: independently verified, separately human-authorized permanent decommissioning after observation, preservation and dependency checks.

## Configuration parameters to determine for each business case

The design intentionally does not specify universal threshold values, interval lengths, budgets or infrastructure products. The actual case must define and verify: serving mode and contract; traffic and outcome timing; cost of errors and harm window; latency, throughput, availability, resource and cost guardrails; feasible release modes; fallback and recovery; label availability and lag; diagnostic segments, metrics, denominators and baselines; cadence, window, sample size and uncertainty; minimum meaningful improvement; experiment scope/budget and stopping rules; stabilization and retirement observation periods; human decision authorities; data retention, deletion and audit requirements. Revisit these when the business context materially changes and record approved revisions.

## Final specification status

The four-stage design covers the production portion of the MDLC from acceptance of a trained model through operationalization, ongoing diagnosis, controlled improvement, retirement and learning. Its recurring loop preserves the ability to adapt as concepts, populations, conditions and business goals change. The distinction remains constant: autonomous analysis and development create evidence and candidates, independent verification challenges the work, and humans retain authority over introducing, changing or removing production capabilities.
