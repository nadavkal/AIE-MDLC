# Stage 8 — Feature Selection and Optimization

> Design baseline — specification only, not an implementation claim.

## Objective

Identify robust, complementary, economical feature subsets that maximize generalizable predictive value while minimizing unnecessary dependencies and complexity. The primary algorithm is iterative backward elimination with early stopping. It is a model-aware, budget-conscious search, not a definitive commitment to one model or subset. Retain several candidate subsets for joint optimization in Stage 10.

## Inputs

Feature datasets and catalog, Stage 7 feature/target/entity analyses, candidate tasks and targets, observation/split definitions, business success criteria, provisional evaluation metrics, production requirements, resource limits and feature acquisition costs.

## Execution contract

**1. Apply a cheap initial elimination pass.** Identify all-null or nearly all-null columns, constant columns and then low-variance or near-constant columns using configurable thresholds. Fit any data-dependent filters exclusively on training folds. Preserve exceptions where a rare signal, a missingness indicator, or a specific high-value subgroup may justify retaining or representing the feature. Record removed columns, thresholds, evidence and rationale. A rare binary fraud signal may have low variance and still be valuable.

**2. Establish comparison baselines.** Evaluate all eligible features, simple filter-based selection and regularization-based selection, using representative inexpensive models and common validation rules. The iterative search must justify its extra computation and complexity against these baselines.

**3. Establish nested, leakage-safe experimental design.** Use the appropriate training, evaluation/validation and outer development assessment divisions, with grouped and/or time-aware splits as required. Perform all feature ranking, filtering, subset choice, learned preprocessing and tuning within inner training/validation. Outer evaluation measures the resulting selection procedure, not a repeated source of feedback for the inner loop. The final independent test set remains untouched. Preliminary model-compatible preprocessing may be required here; fit it within folds. Stage 9 formalizes reusable configurations after this stage. Metrics at Stage 8 must be consistent with the business aim and later Stage 10 contract; if the definitive metric changes, re-evaluate selection rather than inheriting a mismatched result.

**4. Run iterative backward elimination.** Start with eligible features, train a representative model on each inner fold, measure task-relevant validation performance, aggregate feature importance across folds, and rank the weakest or zero-importance features. Remove a batch of the lowest-ranked features, retrain, and reevaluate using the same partitions and metric. Continue along the elimination path while performance improves or remains statistically comparable, retaining checkpoints. Early iterations may discard larger batches; as the feature space shrinks, reduce the batch sizes to avoid overshooting.

**5. Implement patience and recovery.** Default patience is ten iterations with no meaningful improvement in score or justified efficiency, configurable for budget and problem complexity. A plateau can still justify further pruning if useful simplification occurs; compare to retained checkpoints rather than only the immediately preceding result. Define practical score tolerance and account for cross-validation noise. A temporary decline may justify bounded further exploration, but do not overwrite the best checkpoint with an inferior subset. Stop on patience, budget, minimum feature count or other configured limits. Retain the best-performing and efficient alternatives.

**6. Investigate feature dominance.** A feature with an unusually high model-specific importance may indicate leakage, target proxies, an instrumentation shortcut, high dependency on a single source or a genuine powerful signal. Do not automatically discard it. Temporarily ablate it, retrain and compare performance, time stability, subgroup generalization and operational resilience. If performance is similar, prefer the less dependent solution where appropriate; if it falls materially, investigate before retaining or excluding. Configure thresholds by importance measure and model family. High importance is not itself evidence of leakage.

**7. Reduce the greediness of a single elimination path.** Explore a bounded number of alternative batch sizes, thresholds, orderings and elimination paths. Periodically recover previously eliminated features or feature groups, especially when correlated predictors or interactions may have masked importance. Test removal and reintroduction of entire correlated or semantic families; interchangeable features may distribute importance across many columns.

**8. Diversify models and importance methods.** Compare representative model families (e.g. linear and tree-based) to capture different signal types. Where appropriate, use model-native importance, validation permutation importance and SHAP-based attribution, recognizing limitations and biases of each. Aggregate across folds, seeds and samples rather than trusting a single fit. Do not select using attribution computed on the independent test set. Model configuration affects importance; periodically retune within the inner loop when the feature space changes substantially.

**9. Protect rare signals and entity fairness.** Investigate features that matter for small but commercially relevant populations. Test how selection changes under entity-balanced sampling or weighting where appropriate. Evaluate important signals across time, populations, random seeds and sample perturbations. Report feature and family selection consistency and changing importance.

**10. Optimize multiple objectives.** Compare predictive performance, statistical uncertainty, time and subgroup stability, calibration where relevant, operational availability, cost of acquiring data, compute, memory and inference latency. Prefer the cheaper or simpler subset when performance is equivalent. Fewer features do not necessarily mean lower cost if the remaining features need an expensive source. Evaluate resilience to missing entire feeds or feature families.

**11. Preserve diversity among finalists.** Keep the best-performing, most stable, and most operationally efficient candidate subsets (which may overlap). Record performance and trade-offs, not only a single top validation score. Scale extra checks, alternative paths, recovery and model diversity to dataset complexity, observed weaknesses and budget. Do not run every expensive strategy blindly.

**12. Independently verify methodology, leakage safeguards, elimination rationale, confidence, stability and comparison with baselines.** Identify promising but weakly represented families for upstream redesign and document any unresolved uncertainty.

## Algorithm contract (conceptual)

- Initialize eligible set S after fold-local quality filtering. Initialize experiment history, checkpoints and configurable patience (default 10). Evaluate all-feature and simple selection baselines.

- For each elimination path: obtain fold-local rankings using models trained only on inner training partitions; use inner validation results to evaluate the selection procedure. When producing a final subset from development data, aggregate compatible rankings using development evidence without consulting outer assessment data for adaptive changes.

- Propose removal of a batch of lowest-importance features; optionally perform dominance ablations, family ablations or recovery rounds. Retrain, measure score and uncertainty on the same inner validation design. Save the feature set, model, configuration, importance, costs and metrics.

- Retain checkpoints for practically meaningful predictive improvement and for statistically comparable but simpler/cheaper candidates. Reset patience only on predefined meaningful improvement; otherwise increment it. Allow a configured period of non-improving exploration. Stop at patience, resource limit or search exhaustion.

- Evaluate the completed selection process in outer development folds. Compare alternative procedures and baseline strategies with comparable data and metrics. Preserve final untouched test data. Emit ranked candidate subsets and complete decisions, not an independently accepted production model.

## Outputs and handoff

- Versioned selection workflow and configurations; complete elimination, ablation, recovery and ranking history.

- Baseline comparison and feature/family importance and selection stability reports.

- Dominance analysis, leakage findings and documented rare-feature exceptions.

- Candidate feature subsets optimized for accuracy, robustness, and efficiency, with uncertainty and estimated production dependencies/costs.

- Recommendations for feature redesign, further experiments and independent review findings.

## Feedback and completion

Return to Stage 6 for alternative representations and promising missing families; Stage 7 for unexpected relationships, instability or entity skew; Stage 5 or 3 for structural defects or availability/leakage issues; Stage 1 or 2 when task assumptions or scientific methods need reconsideration. Complete when independent verification confirms a justified performance/stability/complexity/cost balance within budget. Leave definitive feature subset choice to Stage 10; feature selection must remain compatible with the model family and evaluation framework.
