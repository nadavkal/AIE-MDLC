# AIE-MDLC — Agentic Model Development Life Cycle

A versioned specification and local-first implementation of a 15-stage autonomous model development life cycle: business framing, literature review, data discovery, adaptive EDA, dataset and feature engineering, model exploration, independent acceptance, productionization, monitoring, maintenance and retirement.

![AIE-MDLC workflow: 15 stages and 157 steps across discovery, data & features, modeling and operations](AIE-MDLC-Workflow.gif)

The repository contains:

- **Normative specification** — shared contracts, architecture, and one contract per stage in [`spec/`](spec/).
- **Runtime and CLI** — project-local SQLite state, run manifests, gates, approvals, budgets, artifact lineage, ledgers and a local tracking/registry adapter in [`mdlc/`](mdlc/).
- **OpenCode v2 plugin** — a read-only reviewer subagent, orchestrator/stage/step skills and slash commands in [`.opencode/`](.opencode/).
- **Verification** — stdlib `unittest` coverage plus a synthetic end-to-end milestone check in [`tests/`](tests/) and [`examples/`](examples/).

> **Status:** the specification is complete for all 15 stages. The local runtime and OpenCode plugin are implemented and verified locally (see [Validated scope](#validated-scope-and-limitations)), but this is not a claim of production readiness or empirical model validation. Optional cloud/warehouse adapters are not implemented.

## Quick start

Requirements: Python 3.11+ (the runtime uses only the standard library). Conda and MLflow are optional.

```sh
# Install the runtime (or run with PYTHONPATH=<repo> or from the repo root)
pip install -e .

# Initialize a target project
cd <target-project>
python3 -m mdlc init --name my-project --budget 4=100
python3 -m mdlc status --json
```

Then open the target project in OpenCode v2, load the `mdlc-lifecycle-orchestrator` skill, and ask it to start or resume the lifecycle. The orchestrator routes to `mdlc-stage-NN`, which invokes its step skills (`mdlc-stage-NN-step-MM`). See [`docs/USAGE.md`](docs/USAGE.md) for installation, CLI examples, review handoff, approvals and runnable checks.

For Claude Code, skills are plain Markdown `SKILL.md` files and can be symlinked/copied into the project's `.claude/skills/`; independent review still requires a separate restricted session.

## Repository layout

| Path | Purpose |
|---|---|
| [`spec/contracts.md`](spec/contracts.md) | Shared lifecycle, scientific integrity, roles, artifact metadata, gates and handoffs |
| [`spec/architecture.md`](spec/architecture.md) | Plugin hierarchy, runtime/stack defaults, independent review and optional adapters |
| [`spec/stages/`](spec/stages/) | Authoritative contracts for stages 01–15 |
| [`mdlc/`](mdlc/) | Local-first runtime: SQLite store, lifecycle rules, CLI and tracking/registry adapter |
| [`.opencode/`](.opencode/) | OpenCode v2 project config, skills, reviewer agent and commands |
| [`scripts/build_stage_skills.py`](scripts/build_stage_skills.py) | Regenerates stage manager and step skills from `spec/stages/*.md` |
| [`docs/USAGE.md`](docs/USAGE.md) | Install, CLI reference, plugin setup, invariants, validation notes |
| [`docs/STAGE_AUDIT.md`](docs/STAGE_AUDIT.md) | Per-stage spec-to-skill audit |
| [`docs/source-docx/`](docs/source-docx/) | Frozen original `.docx` sources, kept for traceability only |
| [`docs/superpowers/specs/`](docs/superpowers/specs/) | Consolidation design record |
| [`tests/`](tests/) | `unittest` suite: state spine, CLI end-to-end, stage skill coverage |
| [`examples/milestone1_self_check.py`](examples/milestone1_self_check.py) | Synthetic milestone-1 self-check |
| [`pyproject.toml`](pyproject.toml) | Package metadata and `mdlc` console script |
| [`environment.yml`](environment.yml) | Minimal local Conda environment spec |

## How the lifecycle works

1. **Stages are ordered but not a waterfall.** New evidence can reopen earlier stages; dependent artifacts are marked stale rather than erased.
2. **The producer writes, the reviewer challenges.** Before a gate, the manager assembles a bounded evidence kit and launches the read-only `mdlc-reviewer` in a separate session. Review requires a current passing verdict and a reviewer identity distinct from stage producers.
3. **Gates are enforced outside model discretion.** A stage cannot pass without prerequisites, a valid independent review, no stale artifacts and budget compliance. Human approvals (`human:<name>`) are required for protected test-set exposure, Stage 12 release, Stage 14 changes and both Stage 15 retirement approvals.
4. **Raw data and evaluation boundaries are preserved.** Artifact updates preserve version history, protected test-set access is limited to approved Stage 11 evaluation, and promotion requires a matching release approval.
5. **Local-first by default.** State lives in `<project>/.mdlc/` (SQLite plus local tracking files). Warehouse, feature-store, remote MLflow and remote execution integrations are optional customer adapters, not implemented here.

## Runnable checks

From the repository root:

```sh
python3 -m unittest discover -s tests -v
python3 examples/milestone1_self_check.py
python3 scripts/build_stage_skills.py   # regenerate stage skills from spec
```

## Documentation

- **Usage and CLI reference:** [`docs/USAGE.md`](docs/USAGE.md)
- **Stage skill audit:** [`docs/STAGE_AUDIT.md`](docs/STAGE_AUDIT.md)
- **Shared contracts:** [`spec/contracts.md`](spec/contracts.md)
- **Architecture and stack:** [`spec/architecture.md`](spec/architecture.md)

### Stage specifications

**Stages 1–11 — development and independent acceptance**

1. [Business discovery and scientific problem formulation](spec/stages/01-business-discovery-and-scientific-formulation.md)
2. [Literature review](spec/stages/02-literature-review.md)
3. [Data discovery and feasibility assessment](spec/stages/03-data-discovery-and-feasibility-assessment.md)
4. [Adaptive raw-data EDA](spec/stages/04-adaptive-raw-data-eda.md)
5. [Data preparation and experimental dataset design](spec/stages/05-data-preparation-and-experimental-dataset-design.md)
6. [Feature generation and representation design](spec/stages/06-feature-generation-and-representation-design.md)
7. [Feature and target EDA](spec/stages/07-feature-and-target-eda.md)
8. [Feature selection and optimization](spec/stages/08-feature-selection-and-optimization.md)
9. [Automated preprocessing and pipeline construction](spec/stages/09-automated-preprocessing-and-pipeline-construction.md)
10. [Model exploration, training and optimization](spec/stages/10-model-exploration-training-and-optimization.md)
11. [Final model evaluation, validation and acceptance](spec/stages/11-final-model-evaluation-validation-and-acceptance.md)

**Stages 12–15 — production and lifecycle management**

12. [Productionization and controlled deployment](spec/stages/12-productionization-and-controlled-deployment.md)
13. [Production monitoring, observability and diagnosis](spec/stages/13-production-monitoring-observability-and-diagnosis.md)
14. [Production maintenance and controlled improvement](spec/stages/14-production-maintenance-and-controlled-improvement.md)
15. [Model retirement and lifecycle learning](spec/stages/15-model-retirement-and-lifecycle-learning.md)

### Sources and design

- [Frozen source `.docx`](docs/source-docx/)
- [Consolidation design](docs/superpowers/specs/2026-12-25-mdlc-spec-consolidation-design.md)

## Precedence

1. `spec/contracts.md` governs shared lifecycle, scientific integrity, roles, artifact metadata, gates and cross-stage handoffs.
2. `spec/stages/NN-*.md` govern their own stage's scientific and operational contract.
3. `spec/architecture.md` governs plugin hierarchy, runtime/stack defaults and optional adapters; where it conflicts with a stage contract, the stage contract wins.
4. `README.md` is the index, status summary and versioned decision/conflict log.
5. `docs/USAGE.md` documents the implemented local runtime/plugin, which is not a substitute for the normative spec.
6. `docs/source-docx/*.docx` are frozen historical sources, kept for traceability only. Markdown under `spec/` is authoritative.
7. `docs/superpowers/specs/2026-12-25-mdlc-spec-consolidation-design.md` is the design for the Markdown consolidation.

## Versioned decision and conflict log

| ID | Date | Decision | Resolution |
|----|------|----------|------------|
| D-01 | 2026-12-25 | Markdown authoritative; original four `.docx` frozen in `docs/source-docx/` | Supersedes root `.docx` as working source. |
| D-02 | 2026-12-25 | Stage 12 §12.7 governs release mode over architecture §9 | Canary preferred when feasible; human-approved direct controlled cutover with safeguards allowed otherwise. MLflow champion-alias-to-canary is an optional adapter, not a mandate. |
| D-03 | 2026-12-25 | Local-first, OpenCode-compatible default stack | Runtime-agnostic Markdown skills for OpenCode v2 and Claude Code; project-local files/SQLite state, Conda env specs, local MLflow tracking/registry. BigQuery/Athena, dbt, Feast, remote MLflow and remote execution are optional customer adapters. |
| D-04 | 2026-12-25 | Separate-session review enforced by runtime | A session boundary alone is not a security boundary; isolated review must be validated in the deployed runtime. |
| D-05 | 2026-12-25 | Stale scope-supersession lines removed | Removed "Stages 5–11 remain in the separate existing technical specification", "finalized separately", "deliberately excluded", "only as upstream inputs", "Deployment policy is outside this document" (reworded to Stages 12–15), and "End of agreed scope: Stage 11. Do not begin formal specification of Stage 12 or later". All 15 stages plus architecture are now consolidated. |
| D-06 | 2026-12-25 | Neutralized personal attribution in Stage 8 | "Nadav's iterative backward elimination with early stopping" → "iterative backward elimination with early stopping"; attribution remains in frozen `.docx`. |
| D-07 | 2026-12-25 | Conservative deduplication | Only shared, nearly verbatim rules were collected in `spec/contracts.md`; stage-specific scientific detail, examples and acceptance scenarios stay in stage files. |

## Validated scope and limitations

Validated locally:

- Stdlib `unittest` suite covering state transitions, budget enforcement, gates and human approvals, stale artifact invalidation, protected-test isolation, reviewer handoff rules, resume notes, ledgers, tracking promotion, CLI end-to-end behavior and stage skill coverage.
- Synthetic milestone-1 self-check on generated tabular data (not empirical validation; example parameters only).
- OpenCode v2.6.6 local skill discovery, read-only reviewer agent permissions and separate child-session launch (details in [`docs/USAGE.md`](docs/USAGE.md)).

Not validated or intentionally out of scope:

- OS/container isolation between producer and reviewer sessions; runtime tool permissions are not a security boundary.
- Full `/mdlc-review` command workflow, Claude Code agent/skill loading, and session durability/restart recovery.
- MLflow server path when MLflow is installed (only the local JSON fallback is exercised here) and Conda environment creation from `environment.yml`.
- Optional adapters: BigQuery/Athena, dbt, Feast, remote MLflow, remote execution, serving platforms, canary controllers and automated release integration.
- Project-specific budgets, thresholds, approval authorities, retention rules and storage concurrency/locking remain open decisions in the spec and must be configured per business case.

## Open decisions (deferred to each business case)

Budgets, per-stage stopping thresholds, significance and quality thresholds, elimination batch schedule and patience tolerance (default 10 iterations, not universal), model/importance diversity, review severity, task-specific metric contracts, split policies, rare-subgroup obligations, concrete artifact schemas, version identifiers, state locking/concurrency, approval authorities, customer-specific infrastructure and data retention/deletion rules. Configurable, not invented here.

## License

[MIT](LICENSE) © 2026 nadavkal
