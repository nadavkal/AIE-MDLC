# Stage 6 — Feature Generation and Representation Design

> Design baseline — specification only, not an implementation claim.

## Objective

Generate the widest practical diversity of meaningful candidate features before predictive selection. Broad generation is deliberate: a weak individual signal may be highly valuable in combination with another feature. Optimize for coverage and meaningful novelty, not predictive score or a single favored model. Do not confuse systematic breadth with unbounded brute-force feature spam.

## Inputs

Validated base datasets and split definitions, business knowledge and definitions, literature knowledge base, raw-data EDA findings, permitted data and production/computational constraints.

## Execution contract

**1. Plan generation systematically.** Cover relevant data sources, entities, levels of granularity, time windows, transformation families and aggregation functions. Track which plausible behavior families are represented and which remain unexplored. The plan should allow inexpensive expansion and prioritize diversity.

**2. Generate multiple levels of representation.** Where meaningful, construct features at event, session, device, customer, account, peer group and population levels. Align all representations to the modeling grain and as-of cutoff. Respect entity relationships when rolling up lower-level behavior.

**3. Generate broad statistical and behavioral families.** Consider counts, sums, rates, ratios, proportions, frequency, recency, duration, variability, quantiles, trends, changes, streaks, transitions, sequences, interactions, distributions, event timing and differences between windows. Explore alternative aggregation functions and window lengths when justified. Generate history-relative deviations, peer-relative comparisons and population-relative behavior.

**4. Combine automated synthesis with creative research.** Convert business hypotheses, literature findings and EDA observations into features. Transfer techniques across domains that use similar data or behavioral signals even when the original business task differs. For example, touch gesture and mouse movement features from cybersecurity or behavioral biometrics may be adapted to predict repeat shopping in e-commerce. Transfer the representation or technique, not the source domain’s outcome assumptions.

**5. Support different representation types.** Include handcrafted scalar features, sequence representations, embeddings and other learned feature families when relevant and affordable. Learned parameters and population reference statistics must be fitted only on permitted training data; a representation trained on the entire dataset can leak information.

**6. Define the feature catalog as features are created.** For each candidate, record its identifier, semantic definition, entity/grain, source dependencies, computation, aggregation window, availability/as-of rules, output type, lineage, family, hypothesis and cost. Preserve semantic distinctions between similar candidates.

**7. Enforce point-in-time and leakage safety as hard gates.** Validate source availability, training boundaries, label separation, historical corrections, feature cutoff dates, aggregation windows and computation correctness. A feature must not depend on forbidden inputs, unavailable future information or outcome-derived signals. These are mandatory generation checks, not postponed EDA questions.

**8. Manage computation and dependencies.** Reuse shared intermediates, factor repeated aggregations, version dependency graphs and avoid unnecessary recomputation. Support adding new families without rewriting the pipeline. Evaluate storage, feature acquisition, training cost, serving compute and latency. Flag promising but nondeployable candidates instead of presenting them as ready.

**9. Perform implementation verification.** Use tests of known examples, required time boundaries, grain and joins, reproducibility and feature definitions. Independently challenge missed feature families, errors and leakage risks. Defer distributional feature analysis, redundancy, predictive value and stability comparisons to Stage 7, and predictive subset decisions to Stage 8.

**10. Stop generation based on coverage, diversity, diminishing novelty and budget.** Maintain an explicit list of unexplored promising families and why they were deferred. The objective is not to generate an arbitrary number of features.

## Outputs and handoff

- Versioned, extensible feature generation pipeline with reusable intermediates and dependency graph.

- Comprehensive candidate feature catalog and family definitions, data lineage, availability rules and generation rationale.

- Candidate feature datasets (or reproducible materialization recipes), aligned to the base observation grain and split assignments.

- Leakage and correctness tests, cost and production feasibility estimates, unresolved dependencies and independent review findings.

- Coverage assessment and deferred feature generation hypotheses.

## Feedback and completion

Return to Stage 2 for unfamiliar approaches or transferable techniques; to Stage 3 for new data or instrumentation; to Stage 5 for representation or base dataset defects. Stage 7 EDA, Stage 8 selection and Stage 10 model error analysis can all trigger new families or alternative representations. Complete after independent review confirms broad meaningful coverage, correctness and point-in-time safety within budget. Do not eliminate features solely for weak solo signal.
