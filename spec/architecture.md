25 December 2026 \| Design baseline \| Not an implementation claim

> Design baseline — specification only, not an implementation claim.

# 1. Purpose, scope and design status

This document frames the agreed AIE-MDLC technology stack, plugin hierarchy, execution model, independent review, project artifacts, and relationship to all 15 stages. It complements the 15 stage specifications in `spec/stages/` and the shared rules in `spec/contracts.md`; it does not replace their detailed scientific and operational contracts. The design is a working baseline, not evidence that the plugin, integrations, controls, or infrastructure are implemented.

The objective is an autonomous, adaptive data-science workflow that can investigate a business problem, build and evaluate a model, support controlled human-approved deployment, monitor results and improve or retire the model. Decisions must be supported by evidence, reproducible where feasible, budget-aware and independently challenged. Insufficient evidence and infeasibility are legitimate outcomes.

# 2. Architecture and boundaries

AIE-MDLC is a runtime-agnostic plugin/skill pack, runnable in OpenCode v2 and Claude Code, with a local-first default stack. Its Markdown-based orchestrator skills manage the lifecycle, stage manager skills manage their children, and step skills perform domain work. Review is performed by a review skill in a separate session with deliberately limited context, enforced by the runtime rather than by skill text alone. The plugin operates within each project’s authorized systems. AIE itself is not a prerequisite; reuse an AIE capability only if it solves a demonstrated need, without making AIE mandatory.

Manager skills contain flow definitions, entry conditions, ordering and dependencies, routing and feedback rules, handoff requirements and completion conditions. They are not repositories for the detailed scientific procedure. Step skills contain the scientific and operational instructions, required evidence, expected outputs and applicable checks. Shared cross-cutting rules may be referenced from a common policy so they do not drift across skills.

Skills alone cannot guarantee durability, authorization or safety. Project-local state and logs, operating-system and cloud permissions, separate session execution, approved credentials, data access controls and a release controller enforce relevant boundaries. If the runtime does not supply a necessary capability, add a narrowly scoped plugin utility or use an existing project platform. Exact integration mechanisms remain to be validated.

# 3. Lifecycle hierarchy and execution contract

## Lifecycle orchestrator

Initialize or resume the project; determine the active stage and dependencies; route to a stage manager; record status and cross-stage re-entry; enforce budget and approval state through the available runtime; track stage handoffs, blocked decisions and completion.

## Stage manager

Check prerequisites and relevant rules; select and invoke child step skills; route conditionally, sequentially or iteratively; manage local feedback and independent review; assemble the stage evidence pack; return a structured outcome to the lifecycle orchestrator.

## Step skill

Read the necessary project context and inputs; inspect and reuse existing project code; create or modify project-specific code where needed; execute permitted work; document methods, findings, artifacts, limitations and recommended routing; hand results to the stage manager.

## Review skill

Start in a separate session; examine a deliberately bounded evidence package and relevant project artifacts; test methods and assertions independently; document findings and an explicit outcome. It can request further evidence, reproduce work or block progress.

Step outcomes include completed, repeat, return to an earlier step or stage, await information or human decision, blocked, and infeasible. A step can be skipped only where permitted, with a documented rationale. The flow is adaptive rather than a fixed waterfall. Repeated investigations must have a rationale and stop when expected information gain is insufficient or the budget is exhausted; budget exhaustion does not waive a critical control.

# 4. Project ownership and code

Each project stands alone and starts without pre-existing project-specific modeling code. A new project is initialized with its own configuration and directory or repository; skills write its research, data, training and deployment code as needed. For existing steps or later runs, the plugin reads and extends that project’s code. New stages or new needs may introduce new code within the same project. The plugin provides instructions, flow and contracts, not a required shared implementation of project modeling.

Use Git or an equivalent project versioning system where available. Record code revisions and dirty working-tree state for material executions. Do not overwrite raw source data. Changes to definitions, rules, source permissions or project scope are versioned and require the relevant business owner’s approval when significant. Keep credentials in the customer’s secret-management environment, never in the project package or logs.

# 5. Technology stack and integration roles

## Runtime skills (OpenCode v2 default; Claude Code supported)

Runtime-agnostic Markdown skills supply lifecycle, stage, step and reviewer instructions. OpenCode v2 is the primary local target; Claude Code uses equivalent skill definitions. Implementation of session creation, separate review sessions, context isolation, tool permissions and recovery must be validated in the deployed runtime.

## Optional BigQuery and Athena adapters

Not part of the local-first default; used only when a customer project requires them. Alternative customer-specific data platforms. Discover authorized datasets and use source-native SQL and compute where practical. Athena is a query service over configured underlying storage and catalog, not itself a database or storage engine. Record source identifiers, snapshot or reproducible references, query text, billing limits, schema and access constraints. Do not assume all data can or should be copied locally.

## Optional dbt and Feast adapters

Not part of the local-first default; used only when a customer project requires them. dbt defines and executes project-specific transformations that create validated feature tables or views in the selected warehouse or underlying Athena-queryable storage. Feast defines and manages features and supports appropriate feature retrieval over configured sources and stores. Confirm actual provider, offline and online store compatibility before implementation. Feast is not assumed to create dbt transformations or automatically guarantee correct features. Choose online serving and materialization only where needed.

## Local MLflow (default) and remote MLflow (optional adapter)

Default: a local MLflow tracking server and file-backed model registry for experiment runs, parameters, metrics, code or artifact references, model lineage and candidate model versions; identify the champion by alias and link server identity, experiment, run, registered model, version and alias back to the project manifest. Remote hosted MLflow is an optional customer adapter subject to the organization’s artifact-store and retention policy. MLflow is not the complete lifecycle state, approval system or canary controller.

## Local execution and notebooks (default); remote execution optional

Default: local CPU/GPU resources in project-owned Conda environments. Authorized remote servers or warehouse compute may be added as optional adapters for queries, analysis, training and tuning. Jupyter notebooks are executable research artifacts containing code, results and interpretation. Record notebook and source versions, environment, job IDs, parameters, input references, logs and output locations. Verify notebooks execute reproducibly in the intended environment; avoid treating a saved interactive state as proof of reproducibility.

## Conda environments

Default: define project-owned Conda environment specifications and record resolved dependencies, Python and package versions, platform and execution identity. Use reproducible environment exports or lock files where supported, and document platform-specific limitations. Different experiments may require separately versioned environments.

## Modeling and optimization

Use project-specific Python and suitable libraries, such as scikit-learn and gradient-boosting frameworks; consider PyTorch or other frameworks for suitable modalities and problems. Optuna is a possible tuning tool, not mandatory. Choose methods and compute according to evidence, constraints and budget.

## Project state and interface

Default: project-local structured files for state, manifests, ledgers and generated reports, with SQLite where concurrency, locking and recovery require it; a CLI is the initial interface and a UI is optional. PostgreSQL or another database is an optional future choice if those needs require it.

# 6. Data and feature lifecycle

Data discovery identifies authorized sources, entities, lineage, label availability, timestamps, corrections and prediction-time availability. Stage 4 explores approved development data and preserves sampling recipes. Stage 5 creates the modeling observation, labels and protected evaluation assignments and produces versioned base datasets. Raw sources remain unchanged.

By default, project-owned code derives features from the validated bases into local, versioned datasets; optionally, dbt models create feature tables or views in BigQuery or storage queryable through Athena, and Feast feature definitions reference compatible sources, entities, timestamps, features and retrieval behavior. Project-owned dbt definitions include source declarations, transformation logic and appropriate tests. Offline training retrieval must respect event time, as-of time, availability delays and corrections; online materialization is added only when the serving pattern requires it.

Validate parity between training and serving feature logic, freshness, missingness, entity joins and historical point-in-time retrieval. Record source and (where used) dbt versions, feature definitions, data snapshot or reference, query parameters and retrieval configuration. The named tools do not by themselves prevent leakage; independent evidence and enforceable data boundaries remain necessary.

# 7. Independent reviews and evidence

The producer writes the work and evidence before review. The manager starts a separate reviewer session and supplies a limited package: task and scope, applicable business and scientific rules, acceptance criteria, relevant inputs and data permissions, code and artifact versions, results and known limitations. Do not supply the full producer conversation or private session history by default. A reviewer may request more evidence; all additions are logged. Evidence necessary for a fair review must not be withheld merely to keep the context small.

The reviewer challenges methodology, assumptions, code, data access, leakage, uncertainty, alternative explanations, reproducibility, operational impact and whether conclusions follow from evidence. Review may occur at a step or finding level as well as at every stage gate. Record reviewer identity or session ID, scope, inputs, checks performed, reproduction results, discrepancies, severity, limitations and outcome: pass, changes requested, or blocked. Unresolved consequential discrepancies prevent the dependent gate from passing. Separate sessions reduce anchoring but do not automatically guarantee independence or correctness; the execution mechanism and permissions require validation.

# 8. Documentation, state and reproducibility

Everything material to a run is documented and discoverable in the project. Reports synthesize business framing, source and literature findings, investigation plans, hypotheses, EDA, experiment design, results, evaluation, reviews, releases, incidents and retirement. Logs capture session and skill invocation, tool actions where available, commands and job IDs, timestamps, outputs, errors, retries, resource and cost information, decisions, state changes and approvals. Redact secrets and restrict sensitive content. Report the limits of logging and retain evidence according to policy.

A project index links stage reports, source evidence, code, notebooks, artifacts, manifests, reviews, MLflow runs and model versions. A run manifest records project and run IDs; parent stage and step; status; triggering event; input and output references and versions; code revision; environment; query or remote job ID; execution identity; start/end time; budget; evidence; reviewer and approval references; errors; and the next action. These are proposed contract fields, not a claim that a specific schema already exists.

Maintain durable stage and step state, decision and hypothesis ledgers, artifact lineage and dependency links. When an upstream definition, data version, feature or pipeline changes, identify affected downstream evidence and mark it stale pending revalidation; do not erase previous results. Resume after interruption from recorded state, verify external jobs and side effects before retrying, and avoid duplicate actions. Locking, atomicity, concurrency, consistency and state-storage implementation remain open decisions.

Package project code, notebooks, configurations, reports, indexes, logs and manifests in the project. Large data, remote artifacts and restricted records may stay in authorized systems; document durable identifiers, versions, permissions, locations, retention and reproduction instructions. A reference is not an offline copy: state any access, portability or reproducibility limitations.

# 9. Model promotion and controlled release (optional MLflow-canary adapter)

Stage 12 §12.7 governs release mode: canary deployment is preferred when feasible and meaningful, and a human-approved direct controlled cutover with safeguards is allowed when it is not. The MLflow champion-alias-to-canary mechanism below is an optional adapter, not a mandatory release path.

- Register candidate versions in local MLflow (or a configured remote adapter) with their training runs, fitted pipeline, data and code references, evaluation evidence and limitations.

- Independently evaluate the frozen candidate against the current production model, acceptance criteria, business value, relevant populations and operational guardrails.

- An authorized human approves the specific model version and release plan before production promotion. Record approver, scope, time, configuration, guardrails and expiry or revocation conditions if applicable.

- When canary is the approved release mode, promote the approved version to the MLflow champion alias. Where a controlled integration is configured, it detects the authorized promotion and starts the canary deployment. Direct unapproved alias changes must not bypass authorization.

- During a canary, route a small configured fraction of traffic to the new champion while the previous version handles the remainder. Record actual serving versions and routing percentages separately from the registry alias; the new registry champion may initially serve only a minority of traffic.

- Evaluate predefined health, reliability, model and business guardrails over an adequate window; expand traffic according to the approved plan when evidence supports it. If guardrails fail or signals are inadequate, halt or roll back according to policy.

- Rollback restores traffic to the last known safe version and, where an alias was promoted, reconciles the champion alias, recording actions and outcomes. Handle stale events, duplicate delivery, overlapping promotions, partial failures and uncertain state with idempotency and reconciliation.

MLflow supplies registry versions and aliases; it does not itself guarantee canary routing, automatic rollback or approval enforcement. A separately implemented and validated serving integration and release controller must provide these when the canary adapter is used. Exact detection mechanism, infrastructure, guardrails, traffic windows, ownership and rollback semantics are open decisions. Where a controlled cutover is used instead, Stage 12 requires human authorization, the strongest feasible pre-release validation, verified fallback or recovery, and close post-release observation.

# 10. Monitoring, improvement and retirement

Stage 13 defines business-driven metrics, baselines, thresholds, label availability, monitoring coverage and diagnostics. Distinguish data drift from confirmed concept drift, operational errors and business changes; delayed, missing or selectively observed labels constrain what can be inferred. Investigate and document evidence and uncertainty before asserting a cause.

Confirmed material concept drift that warrants a replacement automatically starts a candidate-build workflow within authorized scope and budget. It can invoke Stage 14 and re-enter earlier stages. This does not approve or deploy a model. Diagnosis can instead indicate source repair, feature correction, threshold or calibration changes, collection of labels or problem reframing. Account for feedback loops and selective labels, including blocked traffic without reliable outcomes.

A challenger follows the relevant development and independent evaluation gates, then returns to Stage 12 for human approval and controlled deployment. Stage 15 qualifies retirement, assesses dependencies, plans transition and preserves knowledge; independently reviews and obtains human authorization before reversible withdrawal; observes and verifies the result; and obtains a second human authorization before permanent decommissioning.

# 11. Lifecycle stage map

## 1. Business discovery and scientific formulation

Business understanding, objective and success criteria, project rulebook, definition discovery, decomposition, scientific formulation, independent verification and business approval. Outputs include versioned definitions, constraints and success framework.

## 2. Literature review

Four research phases: academic same problem; academic adjacent problems; community same problem; community adjacent problems. Preserve source evidence, competing findings, adaptation hypotheses and independent verification.

## 3. Data discovery and feasibility

Recursive authorized discovery, semantic understanding, entity and lineage mapping, data and target feasibility, external data and new data opportunities, gap analysis and review. Document prediction-time availability.

## 4. Adaptive raw-data EDA

Frame questions, representative adaptive sampling, univariate and relational analysis, target-aware analysis, hidden segments and stability, quality/bias/leakage investigations, hypothesis-driven follow-up, synthesis and independent verification. Preserve raw data.

## 5. Data preparation and experimental dataset design

Define observation grain, population, labels, joins, cleaning, versioned base datasets and valid experimental partitions. Quantify treatment effects and preserve protected evaluation boundaries.

## 6. Feature generation and representation design

Construct candidate feature families using project-owned code and, where configured, optional dbt/Feast feature definitions; record timing, lineage, costs and alternatives.

## 7. Feature and target EDA

Analyze candidate features and targets, their relationships, distributions, stability, missingness, reliability, leakage and population differences. Feed findings into selection and earlier stages.

## 8. Feature selection and optimization

Explore justified subsets and model compatibility, performance, stability, complexity and costs; preserve alternatives and final selection for model exploration.

## 9. Automated preprocessing and pipeline construction

Create configurable alternatives with correctly fitted transformations inside appropriate training partitions; test validation and inference compatibility and reproducibility.

## 10. Model exploration, training and optimization

First lock the evaluation framework, metrics, baselines and business criteria. Explore relevant model families and tuning within budget, track runs, and produce fully fitted frozen finalists or document infeasibility.

## 11. Final model evaluation, validation and acceptance

Use the untouched protected test set under an explicit exposure policy to evaluate frozen finalists, robustness, uncertainty, business implications and operational risk. Preserve independent scientific, business, risk and operational verdicts.

## 12. Productionization and controlled deployment

Discover production context, design and implement safeguards, perform readiness testing and independent review, obtain human approval, promote and deploy through the approved release method, stabilize and hand over.

## 13. Monitoring, observability and diagnosis

Design business-driven monitoring, establish baselines, detect anomalies and drift, investigate causes, prioritize incidents and improve monitoring. Qualified concept drift may initiate candidate development.

## 14. Maintenance and controlled model improvement

Qualify triggers and interventions; plan lifecycle re-entry; prepare data, develop challengers, independently evaluate, seek human decision and reintegrate. Fix root causes instead of reflexively retraining.

## 15. Retirement and lifecycle learning

Qualify and assess retirement, plan transitions, preserve artifacts, independently verify and obtain approval, withdraw reversibly, observe, seek second authorization for permanent decommissioning, and capture lessons.

# 12. Worked execution: Stage 4

- The orchestrator confirms Stage 1–3 inputs, project permissions, available source references and the protected-test policy, then invokes the Stage 4 manager.

- The manager invokes skills to frame questions and sample development data, then performs appropriate field, relationship, segment, temporal and target-aware investigations using source-native SQL or local Python and Conda-backed notebooks (remote compute where configured).

- Each skill inspects the project code, writes or updates its own code if needed, records the environment and queries, executes within budget, and saves findings, output artifacts and logs.

- A field appears predictive but may become available after prediction time. The skill records evidence, uncertainty and affected analyses. The manager triggers targeted investigation and, if appropriate, routes to Stage 3 for availability or Stage 1 for timing and definition review.

- The manager assembles the investigation results and starts the reviewer in a separate session with the relevant rules, sampling, code and evidence. The reviewer checks sampling, leakage, statistical claims and reproducibility and records the verdict.

- The manager repeats work, blocks, routes backward, or passes the evidence pack to Stage 5. The orchestrator records the outcome and dependencies.

# 13. Worked execution: drift to replacement

A production monitor detects an anomaly; Stage 13 investigates and distinguishes a data fault from supported concept drift. If material concept drift is confirmed and a replacement is warranted, Stage 14 automatically opens a candidate workflow under authorized scope and budget. It selects necessary earlier stages, reuses valid project code and records invalidated artifacts. A challenger is tracked and registered in local MLflow (or a configured remote adapter), independently evaluated in Stage 11 and compared with the incumbent. An authorized human approves the specific release. Stage 12 deploys the approved version through the approved release method: canary when feasible and approved (optionally triggered by champion promotion), otherwise a human-approved direct controlled cutover with safeguards; expand, halt or roll back per approved criteria. Stage 13 resumes ongoing monitoring. Drift detection is never deployment approval.

# 14. Assumptions, open decisions and implementation risks

- OpenCode v2 and Claude Code session spawning, separate review session enforcement, context isolation, tool permissions, session durability and resumption must be tested in the intended deployment. A session boundary alone is not a security boundary.

- The concrete plugin skill packaging, invocation syntax, state schema, locking, concurrent execution and event handling are not fixed.

- Protected test-set access requires actual authorization and isolation; instructions alone are insufficient. Evaluation exposure and any reset policy need explicit governance.

- Warehouse and Feast compatibility, source snapshots, feature timestamps, online store choice and dbt deployment vary by customer and must be verified.

- Remote server execution, service identities, secrets, access policies, networks, data residency and costs are customer-specific. Conda reproducibility across operating systems is not automatic.

- MLflow promotion event detection, authenticated approval linkage, deployment controller, serving platform, rollback coordination and monitoring need an implementation and failure testing.

- Documentation completeness depends on instrumentation and access; specify audit coverage, sensitive-data redaction, storage, retention and recovery.

- Independent review can still share model biases or miss flaws. Define review scope, ability to reproduce and escalation for unresolved disagreements.

- Budget limits, human stakeholders, thresholds, significance criteria, compute, review severity and stage-specific implementation choices remain configurable.

# 15. Proposed implementation sequence and acceptance scenarios

A practical first milestone is a single-project tabular example demonstrating project initialization; stage and step routing; persistent local state and a separate review session; project-owned code in a Conda environment; local MLflow tracking; and a protected independent evaluation. The original discussion suggested a churn example. The first milestone should demonstrate the architectural core without claiming complete implementation of all 15 stages. Expand to optional dbt/Feast feature lifecycle, warehouse or remote execution, promotion and production monitoring as validated capabilities become available.

- A new project creates its own code and documentation; a later run reads and extends that same project, and a second project has independent code and state.

- An investigation finds post-prediction data; the system documents the leakage risk and routes back to the appropriate stage rather than silently using the field.

- A reviewer in a separate session finds a non-reproducible consequential result; the dependent stage remains blocked until resolved.

- A source definition changes; dependent feature, experiment and evaluation artifacts are identified as stale while historical evidence remains accessible.

- A run is interrupted during a remote job; resumption checks the job’s actual state and does not blindly repeat an external side effect.

- A candidate becomes champion only after approval; where a canary is used, its promotion starts the approved canary, actual routing is visible, and a failed guardrail triggers the configured rollback and alias reconciliation; where canary is infeasible, Stage 12 requires an approved direct cutover with safeguards.

- Confirmed material drift starts a candidate workflow within authorized budget but never bypasses independent evaluation or human deployment approval.

- A retirement requires approval for reversible withdrawal and a separate authorization for permanent decommissioning.

# 16. Source specifications and precedence

The frozen source documents are the four .docx files in `docs/source-docx/` (Stages 01–04, 05–11, 12–15, and the original plugin architecture). They contain the detailed stage contracts, scientific methods, assumptions, feedback paths and acceptance scenarios. The consolidated Markdown in `spec/` is authoritative; the .docx files are frozen historical sources. See `README.md` for the versioned decision and conflict log, including resolution of the canary conflict in favor of Stage 12 §12.7 and the local-first, OpenCode-compatible default stack. Any unresolved difference requires an explicit versioned decision rather than silent reinterpretation.
