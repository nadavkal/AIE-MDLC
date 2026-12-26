# Stage 4 — Adaptive Raw-Data Exploratory Data Analysis (EDA)

> Design baseline — specification only, not an implementation claim.

## Objective and rationale

Investigate what the raw data actually contains, what it represents, how observations behave, and whether it supports the scientific problems framed earlier. Generate empirical findings, hypotheses and traceable evidence-based recommendations to include, exclude, prioritize, acquire or investigate data. The user explicitly required a distinct raw-data sampling and EDA stage before preparation and feature engineering. Its central design is adaptive scientific investigation rather than a fixed checklist: observe, hypothesize, investigate, independently verify, learn and decide what to explore next. Stage 4 investigates and recommends; Stage 5 performs the justified cleaning, filtering, integration and dataset construction.

## Inputs

- Business rulebook, definition register, candidate scientific formulations, target semantics, observation and decision contexts and success criteria from Stage 1.

- Scientific knowledge base, hypothesized signals, feature/method requirements and evaluation approaches from Stage 2.

- Authorized raw-data sources and snapshots or reproducible references, catalog, entity and lineage maps, timing/availability evidence and preliminary targets, risks and known gaps from Stage 3.

- Resource budget, scientific acceptance and test-set protection policy. If no final partition is yet physically formed, establish an immutable exclusion rule or protected assignment before any target-informed analyses; Stage 5 formalizes the experimental dataset and evaluation partitions without exposing protected data.

## Phase 1 — Frame questions and investigation plan

Translate earlier business and scientific questions into empirical investigations by source, variable, entity, population and candidate target. Inherit literature-based hypotheses and feasibility uncertainties; identify expected patterns, alternative explanations, known selection and leakage risks, what evidence could refute a hypothesis and which findings would change a downstream decision. Specify first-pass analyses and priorities, resources and independent review needs. Maintain an adaptive investigation backlog; new evidence can trigger questions not known initially.

## Phase 2 — Representative, reproducible and adaptive raw-data sampling

Establish the relevant population, units, eligible time windows and source coverage. Use defensible sampling that reflects intended business populations, time periods, cohorts, customer types, rare events and relevant contexts. Consider random, stratified, grouped, temporal, targeted or full-population analyses where appropriate; no single sampling technique is mandated. Account for repeated entities, clustering, dependent events, seasonality and data-collection changes. Explicitly protect the final independent test set and avoid using it to guide sampling choices or conclusions.

Record snapshot/source versions, query/code, filters used solely to define exploration scope, sampling frame, eligibility, unit, seed, inclusion probabilities or weights where relevant, sample counts, coverage, observed representation and limitations. If deliberately oversampling rare cases, do not interpret oversampled distributions as population prevalences without appropriate weighting or a representative companion sample. Compare samples to the population using allowable aggregate information; investigate coverage bias and insufficient sample size. Adaptively expand or refine sampling when evidence suggests underrepresented groups, rare behavior, unstable patterns or weak precision. Preserve each sample version and reason for change. Repeated exploration is not independent confirmation: use fresh development samples or appropriate correction when consequential findings require corroboration.

## Phase 3 — Univariate and field-level investigation

For each relevant raw field or event examine type and semantic correspondence, ranges, units, distributions, quantiles, central tendency, dispersion, cardinality, frequency, sparsity and missingness. Check invalid/impossible values, suspicious extremes, duplicates, malformed records, conflicting units, inconsistent timestamp patterns and obvious instrumentation defects. Record counts and denominators, source/time/population context and reproducible visualizations or statistics. Distinguish actual observed values from defaults, sentinels, imputed values or missingness where identifiable. Investigate anomalies rather than automatically discard them.

Document suspected defects, evidence, frequency/severity, affected population and potential consequence. A missing value can convey behavior or collection effects; an extreme value can be valid. Identify when semantic clarification or source remediation is needed rather than assuming a particular correction.

## Phase 4 — Multivariate and relational analysis

Investigate relationships among raw variables, entities, events and sources: dependencies, nonlinear relationships, interactions, redundancy, conditional distributions, co-occurrence, temporal ordering, event sequences and cross-source consistency. Select analysis methods appropriate to measurement scales and dependence; examples include contingency tables, correlation measures, conditional summaries, graphical exploration and dependence analysis. Examine apparent relationships both overall and within relevant cohorts; aggregation can conceal or reverse relationships. Identify candidate signals and confounders, correlated or redundant measures and unusual relationships requiring further investigation. Do not treat exploratory association as causal effect or automatic feature selection.

## Phase 5 — Target-aware investigation and scientific feasibility

Where approved candidate labels/outcomes can be observed on development data, inspect associations between raw data and candidate targets, target frequency and class coverage, label reliability, separation across populations and time, ambiguity, delayed outcomes and plausible proxies. Use preliminary target constructions only for investigation, clearly versioned and linked to business definitions; Stage 5 creates formal labels and datasets. Investigate whether apparent associations are available at the intended prediction cutoff, including post-outcome events, target-derived fields, delayed or corrected data, entity overlap and selection bias. If labels are unavailable, formulate what evidence can be obtained without them, what collection or labeling is necessary, and whether the candidate problem remains investigable.

Target-aware exploration may suggest a candidate signal, not an unbiased model-performance estimate. Never use final test-set values to select data, tune hypotheses or decide treatments. If outcome definitions seem inconsistent with the business question or unusable at the required horizon, reopen Stage 1 and/or Stage 3 with the evidence.

## Phase 6 — Hidden subpopulations, behavioral patterns and temporal stability

Proactively discover populations with materially different behavior, distributions, data coverage or relationships to the candidate target rather than restricting analysis to predefined cohorts. Examine predefined business populations and evidence-driven segments, including rare cases, different channels/devices, purchase cycles, customer types and data-collection regimes where relevant. Distinguish a plausible separate scientific problem from noise or an arbitrary segmentation. Identify whether separate modeling approaches, revised definitions or tailored data acquisition might be useful; treat as hypotheses pending validation.

Investigate stability across chronological periods, seasons, business conditions, operational changes, data sources and populations. Examine distribution shift, prevalence, missingness, data collection changes, drift or breakpoints. Check whether patterns remain meaningful when conditions change or whether they arise only from a specific cohort or time slice. Quantify coverage and uncertainty; account for time dependence, repeated entities and confounding context. Identify representative versus unreliable or noncomparable periods, but recommend rather than execute exclusions. In churn, a seasonal clothing customer and a long-cycle hardware customer may have different target interpretations; Stage 4 evidence can motivate revisiting Stage 1 decomposition and definitions.

## Phase 7 — Data quality, anomaly, bias and leakage investigations

Distinguish objective errors from potentially meaningful anomalies. Objective defects can include confirmed duplicates, malformed values, invalid timestamps, incompatible units, inconsistent formats or instrumentation failure. Anomaly investigations can uncover rare but legitimate behavior, collection artifacts, system incidents, selection effects or genuinely predictive unusual activity. In fraud and cybersecurity rare or abnormal behavior may be precisely the desired signal. Do not equate outlier, rarity, missingness or non-normal distribution with a defect.

Investigate coverage gaps, missingness patterns and possible mechanisms, sample bias, survivorship or selection bias, measurement changes, population imbalance, label bias/reliability, and target/temporal/entity or train–validation contamination. Use conditional analyses to determine who or what is affected, the probable mechanism and, where possible, direction and magnitude of distortion. Compare evidence across sources and time; distinguish supported findings from speculative explanations. Record privacy or operational constraints in the rulebook and escalate deficiencies. Recommendations must explain consequences of inclusion or exclusion on coverage, scientific inference and business applicability. For structural gaps, propose repair, alternative source, additional instrumentation or label acquisition and route to Stage 3.

## Phase 8 — Iterative hypothesis-driven analysis and statistical rigor

Repeat observe → hypothesize → design a targeted investigation → execute → assess evidence → independently verify consequential findings → learn → decide next question. Each new investigation states its rationale, expected value, assumptions, sample version, method, relevant comparator, falsifiable expectation and decision relevance. Prioritize according to business relevance, expected information gain, unresolved risk and budget; stop low-value repetitive investigations.

Distinguish statistical significance from practical/scientific or business significance. Record effect sizes and uncertainty, relevant sample sizes and denominators, effective sample size or dependence assumptions, and appropriate uncertainty estimates. Consider clustered/repeated observations, temporal dependence, multiple comparisons and selection of exploratory hypotheses. Do not overclaim significance from adaptive searching; distinguish exploratory findings from confirmatory evidence and use fresh allowed development data or suitable corrections when necessary. No fixed p-value, effect threshold or sample size is assumed across all projects; choose methods and thresholds appropriate to the question, and record why. Negative, contradictory and unstable findings are valuable and should persist alongside positive ones.

## Phase 9 — Evidence synthesis, recommended actions and Stage 5 boundary

Produce a prioritized data-decision matrix. For each source, field, population, period or potential treatment, record scope, evidence and analysis references, quantitative or qualitative impact with uncertainty, business/scientific rationale, proposed action (include, exclude, prioritize, acquire, investigate, repair recommendation or retain alternative), severity, confidence, dependencies, risk and next owner. Include known defects and suspected issues; distinguish objective errors from uncertain treatments. Recommend alternative treatments where evidence is inconclusive rather than irrevocably selecting one before experiments.

Stage 4 must not silently modify raw data. Exploration may create read-only views or sample copies and quantify hypothetical treatments for evidence, but actual persistent cleaning, deduplication, corrections, filtering, joins, label construction and experimental dataset design belong to Stage 5. Learned imputations, normalization, class balancing, ambiguous outlier treatment or other modeled transformations may remain configurable experimental alternatives for later stages. Preserve immutable raw data and treatment rationale. Stage 5 must quantify material effects of its choices before and after on population coverage, distributions, target prevalence and potential selection bias, and return for additional Stage 4 EDA when changes materially alter the data.

## Phase 10 — Independent verification and completion routing

An independent agent challenges sampling representativeness, protected-test integrity, definition and source alignment, code and statistical methods, uncertainty, multiple comparisons, interpretation, population/temporal stability, leakage assessments and the connection between evidence and recommendations. Reproduce consequential analyses using recorded code, snapshot and seed, or independently investigate with equivalent permitted evidence; record matching results or discrepancies. Question alternative explanations and counterexamples. Confirm no objective data defect has been confused with valid uncommon behavior and no critical bias or target limitation was ignored. Reviewer assesses the analysis, not merely checks that a report exists. Unresolved consequential discrepancies trigger rework or blocking.

Stop when critical questions have sufficiently robust evidence for next-step decisions, independent review passes, and marginal investigation benefits diminish or budget is exhausted. Record the reason and residual uncertainty. A budget limit does not waive unresolved critical risks. Route: proceed to Stage 5 with evidence-backed recommendations; continue local EDA for unresolved informative questions; return to Stage 3 for structural gaps or malformed/missing data requiring source investigation; return to Stage 2 when findings suggest unexplored methods or scientific questions; return to Stage 1 if the objective, population, definition, target or decision timing is infeasible or needs revision; or document infeasibility. Later changes in distributions, cohort composition or target prevalence require reassessing Stage 4 conclusions.

## EDA evidence pack contract and deliverables

- Reproducible sampling recipes with physical or logical data version references, population/eligibility, temporal and entity rules, seeds, sample sizes, weighting/selection strategy, coverage, adaptive decisions, permissions and protected-test guarantees.

- Executable analysis code or notebook and configurations, source and sample references, reproducible summaries and visualizations with units, population, time, denominators and limitations.

- Scientific findings ledger distinguishing verified observations, tentative interpretations, hypotheses, possible source defects and uncertainty. Each finding records effect, supporting analyses, possible alternative explanations, confidence, reproduction and decision relevance.

- Statistical, quality, bias, leakage, coverage, missingness, target reliability and temporal/population stability assessments. Record observed anomalies, whether defective or potentially meaningful, and evidence for that judgment.

- Prioritized data inclusion/exclusion/prioritization/acquisition/investigation matrix, with evidence, confidence, rationale, proposed alternatives, consequences and owner; no irreversible cleaning applied.

- Candidate segments, behavioral patterns, scientific hypotheses and downstream experiment suggestions. Include negative and contradictory findings.

- Gap and remediation tickets for data discovery or business clarification, including source, issue, affected decision, severity, owner, required evidence, proposed resolution and revalidation condition.

- Independent verification findings and stage completion/routing decision.

Completion is evidence-backed and auditable, not a checklist of charts. Stage 5 receives enough information to make explicit, reproducible decisions without silently altering definitions or discarding potential signals.
