# Stage 9 — Automated Feature Preprocessing and Pipeline Construction

> Design baseline — specification only, not an implementation claim.

## Objective

Construct reproducible, leakage-safe and production-ready candidate preprocessing configurations automatically from selected raw feature columns, their semantic meaning, distributions and operational requirements. Build the first portion of a scikit-learn-style pipeline; do not choose the final configuration solely from distributions. Model-dependent transformations must remain alternatives for joint evaluation.

## Inputs

Candidate feature subsets, feature catalog, Feature and Target EDA findings, target definitions, development split rules, candidate estimator families and production constraints.

## Execution contract

**1. Identify semantic types before selecting transforms.** Distinguish numerical, ordinal, categorical, binary, free text, identifier-like, temporal, cyclical and vector/embedding features. A string dtype might be an entity ID, timestamp, numeric string, category or natural text. Use content, cardinality, length, distribution and business context; preserve semantic information and flag ambiguity.

**2. Handle empty, invalid and missing values.** Differentiate actual nulls, empty strings, malformed values, sentinel tokens and structurally absent inputs. Propose mean, median, mode, constant or other justified imputation, missingness flags or native estimator missing-value support. Missingness may itself be a strong predictor. Fit imputers only on training portions. Define behavior for columns that were previously complete but are missing at inference.

**3. Select candidate numerical treatments.** Evaluate StandardScaler, RobustScaler, MinMaxScaler, appropriate normalization, log transforms, power or quantile transformations and passthrough. Consider distribution, range, skew, units, sparsity, outliers, semantics and estimator requirements. Tree-based models may need no scaling; linear and neural models often benefit. Distinguish per-feature scaling from per-vector normalization.

**4. Handle outliers and unusual values conservatively.** Propose robust scaling, clipping, winsorization or no treatment depending on semantics and evidence. Fit thresholds on training data only. Preserve extreme but genuine signals where possible; do not silently sanitize fraud or behavioral anomalies.

**5. Encode categorical features.** Consider one-hot encoding, ordinal encoding only when meaningful, frequency encoding and leakage-safe supervised target encoding. Detect high-cardinality categories, rare categories and identifier-like inputs. Limit representation explosion through justified encoding strategies; handle new categories explicitly. Any supervised encoder must be cross-fitted appropriately within training data and fitted without validation labels. Very high cardinality or identity memorization merits special review.

**6. Route free text separately from categorical strings.** Consider text cleaning appropriate to language and semantics, language detection if beneficial, word and character n-grams, TF-IDF and suitable pretrained or domain-specific embeddings. Choose candidate pipelines by text length, language, semantic complexity, sample size, model compatibility, compute and footprint. Preserve meaningful tokens and avoid indiscriminate cleaning. Vocabulary, IDF weights, learned embeddings and text-specific selection must obey training boundaries. Frozen pretrained representation generation can be cached when independent of fold data and otherwise authorized.

**7. Support specialized representations.** Preserve binaries when appropriate; encode cycles (e.g. hour or season) using sine and cosine; handle temporal components, vector normalization and candidate dimensionality reduction where justified. Support domain-specific transformers, interactions and feature lineage.

**8. Handle targets separately.** For classification, support stable label encoding and reversible class mappings (including multiple outputs and multilabel structure). For regression, consider target transforms such as logs when scientifically valid, including correct inverse transformations before scoring/prediction. Never mix targets into ordinary predictor transforms or infer transformations from validation/test labels.

**9. Define out-of-sample policies for every semantic type.** For numbers outside training range, choose permissible extrapolation, robust transformation or justified clipping; handle invalid values separately. For categories, map unseen values to unknown/other or use compatible encoders that safely handle them. For text, handle unfamiliar words, characters, languages and empty strings. For missing columns or unexpected nulls, define schema-aware defaults/fallback or explicit rejection rather than crashing or silently corrupting inputs. Detect and flag out-of-distribution conditions instead of making all anomalies appear normal. Never refit on inference data.

**10. Construct configurable scikit-learn Pipeline/ColumnTransformer components.** Route columns by semantics, order operations correctly (e.g. compatible imputation and transformation), and verify downstream estimator compatibility. Provide a recommended default and a bounded, justified search space of preprocessing alternatives rather than one irrevocable pipeline. Use adapters for estimators or representations outside native scikit-learn. Keep training-only dependencies and inference interfaces clear.

**11. Manage representation size and cost.** Choose sparse/dense output, precision, dimensionality and memory/latency trade-offs. Preserve feature-to-output mappings for one-hot, vectorized text and embeddings, including group lineage for interpretation, importance and ablation. If representation expansion generates thousands of new features, allow in-pipeline fold-local selection or a loop back to feature EDA and selection.

**12. Enforce leakage and state consistency.** Fit every learned transform inside the relevant training fold, with correct supervised encoding and calibration boundaries. Serialize the exact fitted state in the eventual complete estimator so imputation parameters, scaler state, category mappings, vocabularies and model state are consistent from training through inference. No independent recalculation in production.

**13. Validate the pipeline.** Automate tests for schema, input and output dimensionality, sparse/dense format, finite or estimator-supported missing values, correct feature lineage, transformation correctness, deterministic behavior where expected, serialization and estimator compatibility. Run historical and intentionally synthetic stress inputs covering out-of-range values, unseen categories, unfamiliar vocabulary, unexpected nulls, malformed records and absent columns. Verify fallback or rejection behavior, anomaly flags and resource limits.

**14. Independently review type inference, transformation choices, data leakage, implementation, production viability and unexpected-input policy.** Statistical properties suggest defaults; predictive optimization remains Stage 10’s responsibility.

## Outputs and handoff

- Versioned configurable scikit-learn-compatible preprocessing pipeline templates; recommended defaults and justified search space.

- Semantic feature-type catalog, feature-to-transformed-column lineage and decision rationale.

- Missing-value, unknown-category, out-of-range, text and schema fallback/rejection policies.

- Target transformation specifications; compatibility and cost assessments.

- Automated unit, integration, serialization, historical and synthetic stress tests; independent review findings.

## Feedback and completion

Return to Stage 6 for new representations, Stage 7 for statistical anomalies, Stage 8 for selection after substantial transformed-feature expansion, or Stage 5 for structural data issues. Complete when independent verification confirms reproducibility, leakage safety, model compatibility, feasible computation and robust out-of-sample behavior. Definitive fitted production state is assembled during Stage 10; no independent test data is used here.
