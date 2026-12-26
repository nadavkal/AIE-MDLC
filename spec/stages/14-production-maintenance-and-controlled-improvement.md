# Stage 14 — Production maintenance, adaptive learning and controlled model improvement

> Design baseline — specification only, not an implementation claim.

## Objective, inputs and operating boundary

Maintain and improve the production model's business value through evidence-driven, controlled and independently verified interventions. This stage is a recurring, event-driven research and improvement loop, not a simplistic scheduled retraining function. It may also initiate proactive, scheduled challenger development even when the current production model appears healthy.

Inputs include stage 13 incidents and diagnosis, evidence and uncertainty, current model and pipeline lineage, business requirements, evaluation criteria, available labels and data, drift analysis, version registry, production risks and operational constraints. Proactive opportunities may arise from new data, new methods or business changes. The stage determines whether to intervene and which development work must be repeated. It can return a candidate model or non-model intervention, request additional data, recommend rollback/fallback, revise the problem via earlier stages, or conclude that no change is justified.

The agent may autonomously investigate, prepare training data, develop, retrain, evaluate and present candidates within explicitly authorized scope and compute/financial budget. Human decision-makers retain approval and control over production deployment. Stage 14 does not directly replace a production model: approved changes return to stage 12 for the appropriate production readiness checks and human-authorized release.

## 14.1 Trigger identification and intervention qualification

Accept events from stage 13, critical incidents, confirmed concept drift, material data/population drift, model or business degradation, feature or pipeline problems, changes in business requirements, new data opportunities and periodic proactive improvement reviews.

- Verify that the incident or opportunity is sufficiently meaningful for intervention. Determine whether a change is persistent, seasonal, temporary, associated with a particular population, or caused by an exceptional event. Revisit the underlying measurement evidence and label quality where necessary.

- Confirm the relevant business impact, urgency, costs, risks and intervention deadline. Prioritize critical issues and coordinate potentially overlapping incidents. An operational incident may call for immediate authorized fallback or pipeline repair rather than waiting for a new model.

- Confirmed, material concept drift that warrants a new model should automatically initiate an authorized candidate-build workflow. The trigger can start retraining or re-entry into the relevant earlier stages; it never approves a replacement or bypasses evaluation. If evidence later changes, stop or adjust the workflow.

- A healthy current model may still have potential for improvement. Scheduled proactive research is justified when expected value and budget warrant it. It should not force new deployments.

- Output: qualified trigger, diagnosis and confidence, intervention objective, urgency, impact, authorization/scope, and rationale for initiating work or taking no action.

## 14.2 Intervention strategy and diagnosis-driven lifecycle re-entry

Determine the least extensive adequate intervention and the earliest relevant stage of model development to revisit. Do not assume a new training run using the existing architecture and recent data solves every problem. A new model may be necessary when a real, material concept change invalidates the learned relationship; however, the appropriate remedy still depends on evidence.

- Data or pipeline fault: correct data processing, feature availability, freshness, schema or integration if that is the root cause. Prove that the fix addresses the actual issue rather than compensating for bad input with retraining.

- Population drift: reconsider raw sampling, population representation, weighting, historical versus recent data, training window and feature distributions. Evaluate within comparable segments; changes in prevalence may sometimes justify recalibration or revised thresholds rather than a new architecture.

- Concept drift: investigate what conditional relationships have changed. Re-enter relevant feature engineering/selection, model design or training stages; test alternative architectures, new features and temporal data strategies when justified.

- Feature degradation: reopen feature engineering and selection or source integration. Consider whether previously useful features are no longer trustworthy or whether replacement signals exist.

- Calibration change: examine probability calibration, thresholds or decision rules; test a simpler recalibration where appropriate rather than default full retraining. Business thresholds may need explicit approval.

- Changed business objectives: return as far back as original business framing, target/label definition, metrics and constraints. A new target cannot be treated as a routine maintenance tweak.

- New data sources: investigate data quality, coverage, costs, permissions and value; reopen feature discovery/engineering or other relevant stages.

- Insufficient evidence or data: propose additional data collection, improved labeling or further research. Do not force a model where the available information cannot support a meaningful solution.

- Produce a re-entry plan identifying the earlier stage(s), inputs to reuse or invalidate, necessary downstream stages and gates, and tests relevant to the proposed remedy. Preserve the original lifecycle's verification and acceptance requirements.

## 14.3 Experimentation planning and coordination

Create a bounded experiment plan before running candidate development. State the business problem, supporting diagnosis, competing hypotheses, alternatives, acceptance criteria, intended deliverables, constraints, authorized scope, computation and financial budget, and stopping conditions.

- Define minimum meaningful net improvement and mandatory guardrails ahead of evaluation. Specify comparison baselines, fresh validation and test windows, historical backtests, critical segments, error tradeoffs and operational constraints.

- Prefer simpler, lower-risk interventions when comparable business value is achievable. More complex features, ensembles or architectures must justify increased cost, latency, failure risk and maintenance effort.

- Use explicit stopping rules and budget tracking. Stop or escalate if evidence is insufficient, cost exceeds scope, promising approaches plateau, the trigger is no longer valid or meaningful improvement cannot be demonstrated. Avoid unbounded experiments or repeated tuning against the same holdout.

- Maintain a centralized registry of incidents, investigations, datasets, experiments, model versions, proposed production changes and decisions. Combine related triggers, prioritize competing efforts, prevent redundant or incompatible work, and establish the current production comparator.

- Handle concurrent workflows by rechecking the production baseline and compatibility before approval. A candidate developed against an outdated champion may require reevaluation. Keep the system's version identity explicit.

- Output: experiment plan, authorized budget and scope, reproducible evaluation protocol, prioritization and coordination record.

## 14.4 Adaptive data preparation

Choose training data deliberately rather than indiscriminately adding all historical records or discarding all history.

- Investigate the timing, persistence and scope of the concept or population change. Test plausible historical windows, recent windows, weighting strategies, sampling policies and combinations when the evidence supports them.

- All historical data may dilute a new concept; exclusively recent data may forget earlier or recurring seasonal populations. Balance adaptation with historical coverage, especially critical or rare cases. Consider representative baseline and regression evaluation periods.

- Assess data quality, feature and label availability, missingness, label lag, label definition changes and population representation. Apply the earlier lifecycle's agreed data discovery, cleaning, preprocessing and leakage controls as applicable.

- Account for feedback-loop bias: production predictions and interventions can influence future inputs and available labels. In traffic protection, blocked events may never receive trustworthy outcomes. Retraining only on observed outcomes can reinforce prior mistakes. Where permitted and feasible, investigate label-selection mechanisms, coverage changes, independent outcome sources, or appropriate controlled data collection; record unidentified effects and uncertainty.

- Respect time ordering, entity grouping and outcome windows when selecting training/evaluation splits. Keep independent fresh evaluation data separate from adaptive experimentation; prevent leakage and assess external validity.

- Preserve data provenance, window definitions, sampling and weighting, feature definitions, label maturity, split identity and limitations. If data is insufficient, propose appropriate new data collection instead of training an unsupported candidate.

- Output: reproducible datasets and data-selection rationale, quality/coverage evidence, bias and uncertainty assessment, or an explicit data gap request.

## 14.5 Challenger development

Execute the necessary earlier lifecycle stages identified by the re-entry plan. Development may involve pipeline changes, recalibration, feature exploration, retraining, alternative model families or full problem reframing. Reuse validated upstream artifacts when their assumptions remain valid; repeat necessary steps when invalidated.

- Train candidate models or implement non-model remedies within approved scope and budget, with reproducible code, data and configuration, version lineage, experiment metrics and records of failed approaches.

- Use comparison and stopping criteria from the plan. Seek a solution that addresses the diagnosed problem without unnecessary complexity or regression. A model may be simpler than the current one and still be the better business choice.

- Preserve unsuccessful experiments and negative results to avoid repeating work. Track resource usage and time against authorization. Escalate scope or budget changes instead of silently exceeding them.

- Keep candidate work isolated from production and maintain the existing authorized model unless a separate human-controlled response has been approved.

- Output: candidate models or alternative interventions, versioned artifacts, methodology, comparative development results and experiment history.

## 14.6 Comprehensive independent evaluation

Compare each candidate or intervention against the current champion, suitable independent simple baselines, and the absolute business acceptance criteria. The current model is not the only benchmark, and an improvement relative to a poor champion is not sufficient.

- Use fresh, leakage-safe and independent validation/evaluation windows, with historical backtesting and representative production-like scenarios. Repeatedly optimizing against one evaluation set overfits the evaluation process; protect new independent data and track holdout reuse. Where labels arrive late, respect maturity and avoid prematurely treating incomplete outcomes as truth.

- Test the specific trigger and broader performance, including historical periods, recurring seasonal patterns, population segments, rare but critical cases and unexpected inputs. A fix for one incident must not create unacceptable degradation elsewhere.

- Evaluate predictive measures and their statistical support, actual or expected business outcomes, fixed guardrails, robustness, calibration, inference latency, throughput, resource use, infrastructure costs, interpretability and operational/maintenance complexity. Consider switching and transition risks in addition to ongoing costs.

- Assess uncertainty and limitations, including coverage of fresh data, feedback-loop bias, possible changes in external conditions and whether the observed improvement is practically meaningful.

- Require meaningful net business improvement against the expected value and risk of keeping or changing the current capability, with mandatory requirements satisfied. A higher primary metric by itself is never enough. In forced withdrawal or severe degradation, compare against the feasible safe alternatives and absolute requirements rather than assuming the champion can continue indefinitely.

- An independent verifier checks the experimental methodology, scope and budget, data leakage, comparison fairness, regression results, reproducibility, acceptance criteria and conclusions. Verify negative/no-change outcomes as well when material.

- Output: comprehensive evaluation dossier, comparative evidence and uncertainty, acceptance assessment, independent verification and recommended candidate or justified rejection.

## 14.7 Human decision and approval

Present the decision-maker with a complete recommendation: original trigger, diagnosis, scope and methods, what changed and why, comparative results, business impact, costs, robustness, known regressions, uncertainties, risks and alternatives. Include experiment records, version identity, relevant data and evaluation lineage, verification status, budget and proposed deployment and recovery implications.

- The decision may be to approve a candidate for productionization, approve another justified intervention, request further data or investigation, reject the candidate, defer the change, or make no change. No-change is an acceptable outcome and must not be misrepresented as failure to complete a workflow.

- A human retains authority over approval and deployment of production models. Automatic triggers and autonomous training never imply authorization to replace production. Emergency interventions require explicit authority, logging and review; they do not create a standing permission to release model changes.

- Document the human decision, responsible owner, conditions, accepted risks if permitted, and any follow-up requirements. Production readiness remains a separate stage 12 gate even after candidate acceptance.

## 14.8 Lifecycle reintegration, closure and learning

Return approved interventions to the relevant production implementation or stage 12 deployment and acceptance process, proportionate to the scope of change. A model replacement must undergo controlled production deployment and handoff to continuous stage 13 monitoring.

- Preserve deployment and candidate identity, runbooks, monitoring baseline versions and changed expectations. Verify that stage 13 can distinguish old and new versions; compare post-release observations against the plan.

- Confirm that the original problem or opportunity has been appropriately resolved, remains under observation or is explicitly unresolved with an owner. Review incidents and emergency responses after the fact; collect lessons.

- Record results including rejected candidates, reasons for no change, requests for data, intervention decisions, outcomes and lessons that improve future experimentation and monitoring.

- Stage 14 repeats when justified by evidence or proactive schedule. It does not create an obligation to deploy a model at every trigger.

## Stage 14 — Assumption and failure-mode register

- Recent data represents the future: distinguish persistent changes from exceptional events and seasonality; verify temporal windows and retain critical history.

- All historical data is useful, or none is: experiment with sampling, weighting and windows; guard against stale concepts and catastrophic forgetting.

- Retraining the same model is always enough: use diagnosis-driven re-entry into the earliest relevant stage and consider non-model remedies.

- Production labels are unbiased: inspect feedback and selection mechanisms; blocked traffic may not be labeled. Seek independent evidence where feasible.

- The champion is a sufficient comparator: use independent baselines and absolute business requirements.

- Fixing one incident improves the system: regression-test historical periods, other and critical subgroups, and business outcomes.

- Repeated validation stays independent: use fresh, leakage-safe, independently protected evaluation windows.

- Greater complexity is free: compare marginal value with latency, compute, cost, reliability, interpretability and maintenance.

- Multiple triggers can run independently: track issues, experiments and releases in a common registry; prioritize and avoid incompatible changes.

- Improvement must be achievable: request data or conclude no change when evidence or value is insufficient.

- Unlimited experimentation is productive: constrain scope, spend, stopping rules, expected gain and verification.

- A better statistical metric authorizes deployment: require meaningful net business value, mandatory guardrails, independent review and human approval; return to stage 12.

- Emergency implies agent authority: use explicit human-authorized response, documentation and post-incident review.
