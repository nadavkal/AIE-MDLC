# Stage 7 — Feature and Target Exploratory Data Analysis

> Design baseline — specification only, not an implementation claim.

## Objective

Understand the generated feature space, target and underlying populations before feature selection and modeling. Discover deficiencies and new hypotheses, not a definitive reduced feature subset. Separate verified empirical observations, plausible hypotheses requiring experiments, and potential data or implementation defects.

## Inputs

Validated feature datasets and catalog, target definitions, modeling grain, split design, business framing, literature findings and raw-data EDA. Use development data exclusively; preserve the independent test set untouched.

## Execution contract

**1. Analyze the target first.** Profile distributions, class balance and rare classes/outcomes; regression skewness, censoring and spread; multiple targets and their dependencies where present. Assess label accuracy, noise, ambiguity, missing ground truth, delayed outcomes and selection bias in which observations are labeled. Compare targets across populations, entities and time periods. Investigate whether alternative label definitions, thresholds or horizons better serve the business objective. Estimate plausible predictability limitations due to label quality and information coverage without claiming a precise irreducible error absent evidence.

**2. Analyze entity representation explicitly.** Count observations per user, account, device, session or other relevant entity. Identify heavy entities and concentration, coverage, repeated observations and overrepresented subpopulations. Compare record-weighted and entity-weighted statistics and feature–target relationships. Investigate whether a few high-activity users dominate apparent predictive power. Recommend entity-aware sampling, aggregation, weighting or split changes for later experiments when justified. Effective sample size may be far smaller than row count; quantify dependence using appropriate methods.

**3. Perform univariate analysis.** Profile feature distributions, missingness, invalid values, cardinality, variance, constant or near-constant patterns, rare values and extreme observations. Distinguish genuine defects from unusual but potentially meaningful behavior.

**4. Perform multivariate analysis.** Examine correlations, nonlinear dependencies, redundancy, interactions and combinations of features. Consider feature-family-level analysis rather than only individual columns. Investigate cross-family complementarity, coverage where sources are absent, and whether individual low importance may be misleading due to interactions or shared information.

**5. Investigate feature–target relationships.** Examine linear and nonlinear signal, conditional contribution beyond other predictors, subpopulation-specific relationships, target correlations and suspiciously strong associations. Consider confounding, proxies for geography or season, demographic effects and instrumentation artifacts. Association does not establish causality. Investigate possible leakage even if Stage 6 checks passed.

**6. Examine missingness as a signal.** Compare missing versus observed patterns and relationships to the target, including structurally absent data and missingness caused by collection or coverage. Determine whether missing patterns are likely to recur in production, rather than merely identify a historical data pipeline artifact.

**7. Assess temporal stability whenever a valid time field exists.** Use appropriate fixed or rolling time windows. Compare distributions, variance, coverage, missingness, prevalence and feature–target relationships over time. Examine seasonality, abrupt shifts, drift and transient predictive effects. A stable input distribution does not imply stable conditional target relationships. Investigate different observation/prediction horizons and feature–target lags with strict time correctness. Flag unstable features; do not automatically discard them. If no valid temporal field exists, document that this assessment is unavailable.

**8. Analyze populations and robustness.** Compare relevant segments, devices, geography, customer groups and rare cases. Test sensitivity to measurement errors, missing events, outliers, sampling rate changes and potential source outages. Assess train–production consistency using authorized representative information; where production data is unavailable, explicitly mark assumptions or tests as simulations rather than observed facts.

**9. Apply statistical safeguards.** Account for repeated entities, effective sample size, uncertainty and multiple comparisons across potentially thousands of features. Quantify confidence and distinguish chance correlations from reproducible observations. Avoid using the independent test set for exploratory validation or to decide feature exclusions.

**10. Identify improvement opportunities.** Recommend normalization, log transforms, binning, missingness indicators, alternative representations and entirely new feature families. Distinguish a fundamentally bad feature from an implementation defect or a promising concept with a poor representation. Classify findings by severity, certainty and recommended action.

**11. Conduct independent verification.** Challenge surprising effects, statistical validity, entity weighting, temporal conclusions, leakage warnings and unsupported claims. Confirm material findings with reproducible analyses on appropriate development partitions.

## Outputs and handoff

- Reproducible EDA code, sampling rules, statistics and visualizations.

- Target quality, label reliability, target distribution and alternative-formulation report.

- Feature distributions and family analysis, dependencies, conditional associations and leakage warnings.

- Entity representation, effective sample size, concentration, coverage and population bias reports.

- Temporal stability, drift, robustness and train–production consistency assessments.

- Prioritized findings (severity, confidence, evidence type), transformation candidates, further generation hypotheses and model experiments.

- Confirmed defects, upstream gap/remediation tickets and independent review.

## Feedback and completion

Return to Stage 6 for new or redesigned features, Stage 5 for label or dataset construction problems, Stage 3 for missing data and unreliable instrumentation, Stage 2 for unfamiliar phenomena or methods, and Stage 1 when the target is not aligned with the business. Resolve confirmed leakage and critical defects before proceeding. Complete when independent review confirms sufficient understanding of target, population and feature space. Weak individual signal, redundancy or temporal instability are ordinarily experimental questions, not automatic rejection criteria; confirmed defective or prohibited features may be repaired or excluded with evidence.
