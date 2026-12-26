# Stage 5 — Data Preparation and Experimental Dataset Design

> Design baseline — specification only, not an implementation claim.

## Objective

Transform discovered raw data into reproducible, validated, leakage-safe base datasets for feature engineering and modeling. Correct genuine defects while preserving potentially meaningful unusual behavior. Define the experimental unit, label construction and evaluation partitions without prematurely choosing a single dataset formulation or statistical treatment.

## Inputs

- Stage 1 business rulebook, objectives, constraints, allowed and forbidden data, business definitions and proposed target semantics.

- Stage 2 literature knowledge base, supported methods and hypotheses.

- Stage 3 data catalog, entity and lineage information, accessible raw sources and known data gaps.

- Stage 4 sampling recipes, empirical findings, quality and bias assessments, prioritized include/exclude/investigate recommendations, cohort and behavioral hypotheses.

- Intended prediction context, operational constraints and candidate business decision horizons.

## Execution contract

**1. Define the modeling observation.** Establish grain (customer, session, transaction, account, or an entity at an as-of time), keys, cardinalities, eligible population, inclusion/exclusion criteria and any meaningful subpopulations. Define observation windows, prediction horizons and target eligibility. Avoid confusing a session-level record with an independent customer-level outcome.

**2. Clean objectively defective data.** Resolve duplicates, malformed records, incompatible formats, inconsistent units, invalid values, obvious instrumentation failures and other confirmed defects. Specify which records are repaired versus quarantined. Preserve immutable raw data and implement all changes as code.

**3. Filter data according to justified relevance and reliability.** Exclude irrelevant populations, unreliable sources, invalid observations and unsuitable time periods only when supported by EDA or business rules. Measure the effects before and after on record and entity coverage, target prevalence, distributions, cohort composition and potential selection bias. Do not treat rare behavior as inherently bad; in fraud and cybersecurity, an unusual observation can be the strongest signal.

**4. Integrate sources and resolve identity.** Define entity matching, timestamps, relationship cardinality and join keys; align grain and time. Audit joins for many-to-many explosions, accidental duplicates, mismatches, rows lost or unexpectedly added, and missing coverage. Preserve data provenance to source records and transformations.

**5. Construct labels and targets.** Translate business definitions into reproducible label logic including event definitions, observation and prediction windows, delayed outcomes, ambiguous labels, uncertain ground truth and incomplete follow-up. Distinguish a true negative from a still-unobserved outcome; handle right-censoring or delayed labeling where relevant. Support alternative plausible horizons and definitions without silently changing the business objective.

**6. Enforce temporal integrity.** Distinguish event time from ingestion, availability and revision time. Point-in-time joins must use only information available at the actual scoring cutoff. A retrospectively corrected field or delayed event may be unavailable even if its event timestamp is earlier. Prevent future aggregation, post-outcome records and target proxies from leaking into predictors.

**7. Design experimental partitions.** Define training, validation and protected independent test populations. Account for chronological order, entity dependence, rare outcomes, representative populations and production scoring scenario. If the same entity must not appear across partitions, enforce that rule. If repeat-entity forecasting is legitimate, enforce as-of integrity and test the intended scenario. Support grouped, temporal or other appropriate validation strategies. Do not use the independent test set to learn cleaning thresholds or make experimental choices.

**8. Preserve alternative formulations.** Compare or retain justified alternatives in eligibility, sampling, observation window, label horizon, granularity and dataset configuration. Avoid silently committing to one plausible interpretation. Document their likely impact, assumptions and dependencies.

**9. Separate data repair from learned statistical preprocessing.** Correction of confirmed data defects and justified inclusion rules belongs here. Imputation, normalization, class balancing, ambiguous outlier treatment and learned transformations generally remain experimental choices for later stages and are fitted only on training data. Never permanently delete unusual but potentially valid observations merely because they are statistically extreme.

**10. Verify production compatibility.** Ensure the dataset construction logic is feasible at serving time, given source availability, time lag, identity matching, computation, costs and current business permissions. Flag offline-only inputs rather than silently treating them as deployable.

**11. Implement and test the pipeline.** Version raw source snapshots or references, code, dataset definitions, filters, joins, label logic and split assignments. Add automated schema, key, cardinality, time integrity, business-rule and statistical expectation tests. Record lineage, test results and remaining issues. Have an independent reviewer verify sampling, labels, joins, representativeness, leakage and reproducibility.

## Outputs and handoff

- Versioned base dataset(s) with immutable source references, stable observation identifiers and reproducible construction code.

- Data cleaning and filtering rules, decisions, reasons, before/after statistics, exclusion counts and bias assessment.

- Entity resolution and integration logic with join integrity checks and lineage.

- Label definitions, construction code, as-of cutoffs, ambiguity/censoring policies and target eligibility.

- Versioned train/validation/test split definitions and assignments, with intended generalization scenario.

- Alternative dataset formulations and documented assumptions.

- Automated validation tests, unresolved data issues, remediation proposals and independent review report.

## Feedback and completion

Return to Stage 3 when missing sources, broken instrumentation, unreliable ground truth or structural data defects cannot be resolved locally. Repeat relevant Stage 4 EDA when filtering, cleaning or joining materially alters distributions, populations or target prevalence. Return to Stage 1 when the feasible label, population or timing no longer serves the business objective; revisit Stage 2 when the formulation requires unfamiliar methods. Minor recoverable defects can remain within Stage 5. Complete only when independent review confirms integrity, reproducibility, appropriate representativeness and leakage prevention, and critical defects have been resolved or an explicitly justified limitation has been accepted.
