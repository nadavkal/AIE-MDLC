# Stage Skill Audit

Independent audit of generated stage skills against `spec/stages/01..15`.
Generator: `scripts/build_stage_skills.py`. Regenerated with `python3 scripts/build_stage_skills.py`.

| Stage | Spec file | Manager skill | Steps | Gaps after fix |
|------:|-----------|---------------|------:|----------------|
| 01 | `spec/stages/01-business-discovery-and-scientific-formulation.md` | `mdlc-stage-01` | 7 | None |
| 02 | `spec/stages/02-literature-review.md` | `mdlc-stage-02` | 4 | None |
| 03 | `spec/stages/03-data-discovery-and-feasibility-assessment.md` | `mdlc-stage-03` | 8 | None |
| 04 | `spec/stages/04-adaptive-raw-data-eda.md` | `mdlc-stage-04` | 10 | None |
| 05 | `spec/stages/05-data-preparation-and-experimental-dataset-design.md` | `mdlc-stage-05` | 11 | None |
| 06 | `spec/stages/06-feature-generation-and-representation-design.md` | `mdlc-stage-06` | 10 | None |
| 07 | `spec/stages/07-feature-and-target-eda.md` | `mdlc-stage-07` | 11 | None |
| 08 | `spec/stages/08-feature-selection-and-optimization.md` | `mdlc-stage-08` | 12 | None |
| 09 | `spec/stages/09-automated-preprocessing-and-pipeline-construction.md` | `mdlc-stage-09` | 14 | None |
| 10 | `spec/stages/10-model-exploration-training-and-optimization.md` | `mdlc-stage-10` | 22 | None |
| 11 | `spec/stages/11-final-model-evaluation-validation-and-acceptance.md` | `mdlc-stage-11` | 15 | None |
| 12 | `spec/stages/12-productionization-and-controlled-deployment.md` | `mdlc-stage-12` | 8 | None |
| 13 | `spec/stages/13-production-monitoring-observability-and-diagnosis.md` | `mdlc-stage-13` | 8 | None |
| 14 | `spec/stages/14-production-maintenance-and-controlled-improvement.md` | `mdlc-stage-14` | 8 | None |
| 15 | `spec/stages/15-model-retirement-and-lifecycle-learning.md` | `mdlc-stage-15` | 9 | None |

## Checks

- Every numbered phase / execution-contract item / numbered section has exactly one step skill with verbatim spec text.
- Manager skills list every step ID and include every non-step `##` section (objective/inputs, methodology/contracts, outputs/handoff, feedback/completion, deliverables/acceptance gate, assumption and failure-mode registers, acceptance outcomes).
- No step section duplicated in manager closing sections.
- Every `SKILL.md` has `name` and `description`; `name` equals the lowercase kebab-case directory ID.
- All `python3 -m mdlc ...` references use commands present in `mdlc/cli.py`.

## Fixes applied to `scripts/build_stage_skills.py`

- Manager skills now include every non-step `##` spec section instead of a hardcoded allowlist. Previously omitted: Stage 02 (`Exactly four research phases`, `Common review methodology — applied to every phase`, `Structured knowledge base contract`), Stage 03 (`Data catalog and feasibility contracts`), Stage 08 (`Algorithm contract (conceptual)`), Stage 10 (`Preprocessing cache and final fit: implementation boundary`), Stage 12–15 (`Stage NN — Assumption and failure-mode register`), Stage 13–14 (`Objective, inputs and operating boundary`).
- Step sections no longer leak into manager closing sections (Stage 12 §12.6 and Stage 15 §15.5 were duplicated).
- Frontmatter `name` now uses the skill's kebab-case ID instead of display text; manager description no longer contains an unquoted `: `.

All 172 stage skills regenerated. No `mdlc/`, `tests/`, `spec/`, or `docs/source-docx/` edits.
