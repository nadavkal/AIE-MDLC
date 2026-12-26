# Stage 1 — Business Discovery and Scientific Problem Formulation

> Design baseline — specification only, not an implementation claim.

## Objective and rationale

Translate a real business need into one or more well-defined, scientifically investigable problems without prematurely choosing a dataset, model or method. Start with the business rather than the data. Establish what constitutes a useful decision, which outcomes matter, what actions are possible and what constraints govern the work. Feasibility is tested in later stages; do not require proof of solvability at this point.

## Inputs

- Initial business need, project sponsor or accountable owner, available company knowledge, product and process documentation, current decisions and metrics.

- Relevant policies, privacy, security and compliance boundaries, operational constraints and existing project decisions.

- Existing evidence and stakeholder knowledge, including gaps or conflicting definitions. A dataset is not required to begin business framing.

## Phase 1 — Business understanding

Understand the business model, customers, products, services, markets, channels, revenue drivers, costs, business processes and the decisions that affect the outcome. Map the relevant flow from customer behavior or operational event to business action and outcome. Identify entities and populations, their relationships, and how behavior may vary between products, channels or customer cohorts. Consult authoritative documentation and code where relevant; seek clarification from knowledgeable business owners rather than invent specifics. Record verified facts, competing interpretations and questions. The goal is context necessary for the project, not exhaustive mapping of the entire company.

## Phase 2 — Objective discovery and success criteria

Identify what the business actually wants to improve, why and over what timeframe: for example retention, net revenue, profit, risk reduction or operational efficiency. Determine the existing decision process, baseline performance, relevant population, opportunity size and estimated financial impact where evidence exists. Identify feasible interventions, timing, costs, capacity, expected benefit and adverse effects. A model metric such as AUC is a scientific measure, not the business objective. Define the business KPI, baseline, target or minimum meaningful change, unit, horizon, evaluation population, comparator, constraints and trade-offs. If the business cannot specify a numerical target or causal effect yet, explicitly retain the uncertainty and the evidence or stakeholder decision needed.

For churn, predicting a departure is not necessarily the useful decision. If the business can offer retention interventions, identify whether the objective is identifying likely churners, identifying customers whose behavior can actually be changed (uplift), or optimizing the cost-benefit of intervention. These formulations require different labels, evidence and evaluation. Incremental retention benefit and intervention cost matter; a predictive association alone does not establish treatment effect.

## Phase 3 — Governing project rulebook

Establish a persistent, versioned, enforceable rulebook before later stages proceed. It is not an optional list of suggestions. The orchestrator and reviewer check every relevant dataset, experiment and decision against it.

- Business objective, success measures, baseline, priority, scope and populations; permitted and explicitly prohibited use cases.

- Operational requirements such as decision timing, prediction latency, throughput, frequency, deployment context and intervention capacity where known.

- Data permissions and exclusions: allowed, forbidden, restricted and approval-dependent sources, fields, sensitive attributes and usages; purpose limitation and retention rules; privacy, security and compliance boundaries.

- Resource constraints: time, compute, monetary budget, acquisition cost, operational cost and acceptable delays; define budgets and stopping policies in collaboration with the owner.

- Approval authority for changes, exceptions, data acquisition or collection and consequential choices; specify when otherwise useful information must not be used. Record approvals, denied exceptions and superseded versions.

- Constraints and trade-offs among business value, risk, fairness, costs and operational suitability; assumptions and unresolved matters explicitly marked as such.

A change request identifies the proposed change, reason, evidence, owner, affected artifacts and required revalidation. The approved rulebook remains authoritative until a new version is approved. A promising method or source discovered later cannot override it.

## Phase 4 — Versioned business definition discovery

Create a first-class definition register, not an informal glossary. Define relevant terms, entities, behaviors, events, states, outcomes and metrics in their business context. Each definition records a stable ID/version, term, operational meaning, accountable owner, scope and applicable entity, time window and effective dates, inclusions, exclusions, edge cases and exceptions, examples and counterexamples, supporting evidence and unresolved ambiguity. Define what is observed and how it could plausibly be measured; separate business meaning from its eventual implementation as a label or feature.

The user specifically pointed out that churn is context-dependent, not a reusable label:

- SaaS: account cancellation or non-renewal, and possibly declining seat usage or changes in contract/expansion behavior. Distinguish account from individual user and cancellation from inactivity.

- Online clothing e-commerce: a failure to return within a meaningful purchasing cycle may be informative; frequency and seasonality affect what inactivity means.

- Online hardware or tools: purchasing and replacement cycles may be long and irregular, so a year without purchase could be normal rather than churn.

These are illustrative possibilities, not universal definitions or fixed windows. Different populations and behaviors can be separate scientific problems. Define entity, behavior, horizon and intervention context before labeling or modeling. The register should prevent accidental semantic drift: datasets, labels, metrics, feature interpretations and experiments cite the exact relevant definition version. Resolve conflicting or incomplete definitions with evidence and accountable owners; changes reopen affected work.

## Phase 5 — Problem decomposition

Examine whether the objective actually comprises multiple populations, distinct behaviors, interventions or outcomes requiring different solutions. Separate modeling tasks only when business context or later evidence supports the distinction; do not over-segment before evidence. Identify candidate observation units (customer, account, session, transaction, entity at an as-of time), prediction/decision contexts, populations and alternative problem boundaries. Consider behavior-specific purchasing cycles, existing policies and actionability. Specify the links between subproblems and the shared business objective, including conflicts or interactions. Keep candidate decomposition provisional until discovery and EDA establish feasibility.

## Phase 6 — Scientific problem formulation

Translate the business objective into a prioritized portfolio of candidate scientific formulations. Consider prediction, classification, regression, segmentation, causal inference, uplift, forecasting or optimization where appropriate; these are options, not mandatory models. For each candidate specify the business decision, population and observation unit, candidate outcome/target and definition version, observation window, prediction horizon, as-of decision time, target availability, candidate evaluation strategy, business success link, expected data needs, assumptions, known risks and alternatives. Distinguish scientific performance metrics from business impact. Specify positive, negative or ambiguous outcome semantics conceptually, including potential delayed or censored outcomes where relevant. Avoid committing to a model family, feature representation or dataset merely because it is familiar or available. Rank candidates by business alignment, potential value, actionability, constraints and unresolved feasibility; later evidence can change ranks.

## Phase 7 — Independent verification and business approval

Review alignment between the actual business goal, definitions, rulebook and every proposed formulation. Check for silent assumptions, missing populations, definition conflicts, inconsistent timing, impossible interventions, proxy objectives, unsupported baselines and unrealistic claims of business impact. Independently challenge whether an alternative formulation better addresses the objective. Determine which questions remain material and route them to the relevant business owner. Obtain explicit approval where the decision affects governing scope, definition, permitted data, constraint or business objective. Record review evidence and outstanding feasibility questions; do not approve a formulation as empirically feasible merely because it is coherent.

## Deliverables and acceptance gate

- Structured business context with entity/process/decision map, baseline and business facts with sources.

- Governing business rulebook with rule IDs, restrictions, rationale, evidence, version and approvals.

- Versioned business definition register, context-specific examples and open questions.

- Prioritized portfolio of candidate scientific formulations and subproblems, each with business linkage, target semantics, unit, horizon, hypotheses, constraints and feasibility questions.

- Business success and evaluation framework: KPIs, baselines, comparators, anticipated interventions and costs, operational constraints, scientific evaluation candidates and uncertainty.

- Independent review verdict, approval log, decision record and handoff questions for literature review.

Completion requires explicit governing objectives and definitions, documented rulebook and priorities, testable candidate formulations, decision owners and independent review. Material ambiguities that change the objective, label, permissions or evaluation block progression. Lack of proven data availability does not block Stage 2; document it as a discovery question. Reopen Stage 1 if literature, data discovery or EDA reveals a more appropriate formulation, infeasible outcome, contradictory definitions, materially different population or unavailable decision-time data. Only approved material changes replace the baseline.
