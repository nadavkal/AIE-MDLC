# Stage 2 — Literature Review

> Design baseline — specification only, not an implementation claim.

## Objective and rationale

Discover, assess and extract existing scientific and practical knowledge relevant to the framed problems. The goal is useful transferable scientific knowledge per unit of time and cost, not maximum paper count or a static literature report. The review must explicitly search beyond the business domain: analogous problems may expose features, representations and models that direct-domain research misses.

The user's example is a core design requirement: over roughly a year they researched how to use touch gestures to predict e-commerce customer segments and whether customers would become repeat shoppers. Direct e-commerce literature was insufficient; techniques, features and models from cybersecurity research were adapted. The adjacent-domain searches must therefore be deliberate, not optional fallback after a narrow search.

## Inputs and review framing

Use approved Stage 1 context, candidate formulations, business success criteria, definitions, constraints and initial data facts. Convert each into research questions: what problem or behavior is being modeled, what signal or data class may be available, which approach or evaluation is unknown, and what would constitute a useful finding. Identify synonyms, domain-specific terminology, analogous scientific tasks, relevant data modalities and alternative representations. Record query rationale, covered areas, search budget and source access limitations. Do not assume known data exists merely because a paper uses it.

## Exactly four research phases

The four phases are the Cartesian product of two source families and two relevance categories. The distinction is preserved in the knowledge base; common workflow steps are applied within each phase, not substituted for the four phases. Exact and adjacent relevance are assessed against scientific and business formulation, not merely keyword coincidence.

## Phase 1 — Academic articles on the same problem

Search peer-reviewed journals, conferences, preprints and other academic sources addressing the same or substantively equivalent scientific problem. Identify established formulations, reported performance, meaningful baselines, methods, data requirements, successful and unsuccessful approaches and limitations. Distinguish peer-reviewed findings from preprints and avoid assuming publication implies correctness.

## Phase 2 — Academic articles on adjacent problems

Search academic work in related or seemingly unrelated fields that share relevant data types, behavior, prediction or representation challenge, statistical structure, scientific problem or methodology. For the touch-gesture example, the business target may differ while the event sequence and behavioral features are transferable. Evaluate the scientific commonality, not merely the industry name. Record exactly which components might transfer, what changes are required and which assumptions do not survive the transfer.

## Phase 3 — Community research and publications on the same problem

Search relevant practitioner publications, technical blogs, industry reports, open-source implementations, community research, experiment write-ups, discussions and other practical prior art addressing the same problem. Capture useful engineering approaches, implementation lessons, datasets, benchmarks and failure cases. Determine whether a claim is evidence-backed, anecdotal, a vendor claim or an unverified demonstration; do not grant community claims the same evidentiary weight automatically.

## Phase 4 — Community research and publications on adjacent problems

Search the same community source families for potentially adaptable work in other domains or scientific problem settings. In addition to techniques and features, identify practical implementations, data capture methods, operational constraints and lessons that may transfer. Validate applicability, licensing and reproducibility where relevant. Record why a finding belongs to an adjacent area and how a test would establish its value.

## Common review methodology — applied to every phase

1\. Identify candidate publications using targeted queries, citations, references, related terminology and relevant repositories or communities. Deduplicate versions and record search scope, date, source link and accessibility. Screen title/abstract or summary sufficiently to identify candidate relevance.

2\. Read results and conclusions first. This was the user's explicit method. Inspect the magnitude and meaningfulness of reported outcomes, whether improvements appear significant enough in scientific or practical terms, comparison baseline, uncertainty and plausibility. An apparently impressive result is not itself verified. Defer full methodological review until a finding appears worth the time; retain useful negative findings and methodological warnings even when headline performance is weak.

3\. For promising or otherwise informative work, deeply inspect datasets, population, collection and target definitions, feature-generation methods, representations, algorithms/models, training and validation design, metrics, comparators, statistical methods and assumptions. Check for leakage, unfair comparisons, selection bias, weak baselines, small or dependent samples, overfitting, reporting bias, missing uncertainty, robustness, omitted costs and reproducibility limitations. Classify evidentiary confidence, not just reported performance.

4\. Determine relevance after understanding results and methods. Identify directly reusable components, adaptable components and unsuitable components. Specify the shared underlying scientific properties, necessary data/label requirements, original versus target context, adaptation rationale, assumptions to verify, integration feasibility, implementation effort and compute cost. Do not import reported performance as a guarantee of performance in this project. Extract hypotheses with an expected observable effect and proposed falsification or comparison.

5\. Extract actionable knowledge: features and feature families, representations, feature-generation techniques, models and algorithms, candidate formulations, data needs and sources, labeling strategies, evaluation and experiment designs, benchmarks with comparison conditions, negative results, pitfalls and failure modes. Record uncertainty, limitations, contradictory evidence and sources.

6\. Recursively search promising new techniques, terminology and references; trace citations backward to foundational work and forward to replications, improvements and criticisms where accessible. Seek independent corroboration and contrary evidence, including findings that challenge the leading approach. Track unresolved questions and diminishing returns; allocate the next research effort according to anticipated useful scientific value and remaining resources.

7\. Synthesize and rank findings by evidence quality, scientific fit, expected business contribution, applicability, data requirements and feasibility, implementation complexity, computational requirements and cost. Retain alternatives and reasons for exclusion or deprioritization. Record whether evidence comes from academic or community and exact or adjacent research. Rank uncertain value as a hypothesis, not a promise.

## Structured knowledge base contract

A living knowledge base is the primary output. Each source record includes source ID, citation/link, title, authors or organization, date/version, phase, question/query, access status, evidence class, reviewed sections, reported metric/result with baseline and population context, limitations, and confidence. Each extracted candidate has a stable ID/version, linked sources, scientific concept, candidate use, direct/adaptable/unsuitable classification, adaptation steps and assumptions, required data and target semantics, evaluation approach, costs and prerequisites, conflicting evidence and priority. A hypothesis links the candidate to a business formulation and proposes a test capable of rejecting it. A research gap specifies what is unknown, why it matters, potential further queries and downstream owner.

The knowledge base must support retrieval by business problem, scientific problem, data modality, behavior, feature, representation, technique, method, target, evidence confidence and adaptation status. Consumers must be able to trace any experiment recommendation back to sources and original assumptions. Maintain a search ledger and revisions; mark superseded, contradicted or inaccessible findings rather than silently deleting them.

## Independent verification

Challenge search coverage across all four phases; question whether the agent searched only around familiar techniques or favored positive results. Review consequential source claims against original evidence, inspect methodology where relevant, verify attribution and transfer reasoning, compare contradictory findings, and check that benchmark comparisons retain their conditions. Require additional targeted review if high-impact claims lack support. Record review results, unresolved research gaps and confidence.

## Deliverables and completion

- Versioned scientific knowledge base spanning all four phases and a search/review ledger with traceable sources, evidence quality and coverage.

- Prioritized candidate features, feature-generation techniques, representations, methods, algorithms and models, with direct/adjacent transfer rationale.

- Candidate data requirements and sources, labeling approaches, testable hypotheses and scientific formulations.

- Recommended experiment and evaluation designs, conditional benchmarks, required adaptations, implementation and compute considerations.

- Known pitfalls, risks, unsuccessful approaches, contradictory evidence and open research questions.

- Independent review verdict and prioritized handoff to data discovery.

Complete when key research questions are sufficiently covered, all four phases have been addressed or documented as inapplicable/inaccessible, additional search offers diminishing useful insight or the budget is reached, and review establishes whether remaining gaps are critical. Do not claim exhaustiveness or guaranteed solvability. If critical gaps remain, mark blocked or conditional as appropriate. Reopen after data discovery or later experiments expose unfamiliar phenomena, unexpected results, missing requirements or a promising new direction. Literature findings that materially change business framing reopen Stage 1 for approval.
