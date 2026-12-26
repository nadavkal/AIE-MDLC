# AIE-MDLC spec consolidation — design

Date: 2026-12-25
Status: proposed

## Intent and why

The four `.docx` specs moved into `AIE-MDLC` describe one 15-stage autonomous MDLC, but they were written at different times by different conversations. Consolidate them into versioned Markdown so future work (plugin skills, state schema, tests) has one navigable source of truth with explicit precedence and logged decisions. No product code is built in this step.

## Goals

- Faithful conversion of all four documents into per-stage Markdown plus shared contracts and architecture.
- Resolve documented conflicts and stale scope statements explicitly, with a versioned decision log.
- Make the documented default stack local-first and OpenCode-compatible, with cloud tooling as optional adapters.
- Keep the four original `.docx` frozen as historical sources.

## Non-goals / anti-goals

- No plugin code, skills, CLI, schemas, or tests for the MDLC runtime.
- No rewriting of scientific contracts beyond the logged conflict fixes; do not invent new thresholds, budgets, or technologies.
- Do not claim any implementation or empirical validation exists; preserve the "design baseline, not implementation claim" status everywhere.

## Approaches considered

1. **Pandoc extract → split → editorial pass (chosen).** `pandoc -f docx -t gfm` gives faithful text and tables; split by stage headings, deduplicate shared contracts, apply the logged edits. Lowest drift risk, easy to diff against frozen sources.
2. Hand-rewrite from scratch. Cleaner prose, ~30k words of manual writing, high drift risk.
3. Parallel subagents per stage doc. Fastest wall time, inconsistent shared-contract wording risk.

## Layout

```
AIE-MDLC/
  README.md                 # index, status, precedence, decision/conflict log, open decisions
  docs/source-docx/         # 4 original .docx, frozen
  docs/superpowers/specs/   # this design doc
  spec/
    contracts.md            # shared lifecycle, integrity, roles, artifact metadata, gates, state/CLI
    architecture.md         # runtime-agnostic plugin architecture, local-first default, optional adapters
    stages/01-...md .. 15-...md
```

Each stage file keeps its original Objective/Inputs, Phases or Execution contract, Outputs and handoff, Feedback and completion, and independent verification content. Shared rules duplicated across docs move to `spec/contracts.md` and are referenced rather than restated.

## Decisions to apply during conversion

1. **Precedence.** `README.md` declares Markdown authoritative and `.docx` frozen historical sources; `spec/contracts.md` overrides duplicated shared rule text in stage files.
2. **Stale scope.** Remove "Stage 1–4 full specifications ... finalized separately", "Stage 1–4 ... treated only as upstream inputs", and "Do not begin formal specification of Stage 12 or later". Record in README that stages 1–15 plus architecture are now consolidated.
3. **Canary conflict (Stage 12 wins).** Stage 12 §12.7 governs release mode: canary preferred when feasible, human-approved direct controlled cutover with safeguards allowed otherwise. Architecture §9 becomes an optional MLflow champion-alias → canary controller adapter, not a mandate. Logged in README.
4. **Local-first, OpenCode-compatible default.** Default runtime: runtime-agnostic Markdown skills + project-local CLI and structured state (files, SQLite where concurrency requires it) + local Python with project-owned Conda environment specs + local MLflow tracking server and file-backed model registry. Instruction packaging works in OpenCode v2 and Claude Code. BigQuery/Athena, dbt, Feast, remote MLflow, remote execution become optional customer adapters requiring validation. Separate-session review must be enforced by the runtime (fresh session / subprocess), not by skill text alone.
5. **Non-stage sections.** Doc-level acceptance scenarios, handoff tables, and "decisions still open" go in `spec/contracts.md`; architecture worked examples (§12–§13) and stage map stay in `spec/architecture.md`, with the drift example updated to the approved release rule (canary when feasible, human-approved direct cutover otherwise). Deduplication is conservative: only nearly verbatim shared rules move to `contracts.md`; stage-specific scientific detail stays in stage files.
6. **Extended stale-scope cleanup.** Remove all scope-supersession lines, including "Stages 5–11 remain in the separate existing technical specification", "Deployment ... outside this document", and "Stages 1–11 are referenced only as upstream inputs".
7. **Naming.** "Nadav's iterative backward elimination with early stopping" → "iterative backward elimination with early stopping". Attribution remains in frozen `.docx`.
8. **Open decisions preserved.** Budgets, thresholds, significance criteria, storage schema, locking/concurrency, approval authorities, and customer-specific infra remain configurable, as the sources specify.

Builder-settled details (no owner input needed): exact filenames, header/version and status-line format, decision-log ID format, and table layout.

## Acceptance checks

- All 15 stage files, `spec/contracts.md`, `spec/architecture.md`, `README.md` present.
- All 4 `.docx` moved intact to `docs/source-docx/`.
- `grep` confirms zero stale scope lines and zero "Nadav's"; architecture §9 and Stage 12 agree on release mode; architecture states local-first defaults (files/SQLite, Conda, local MLflow) and OpenCode/Claude Code compatibility.
- Every Markdown file carries the design-baseline status line.
- Text parity check: stage-by-stage word counts roughly match source sections (minus intentional deduplication into `contracts.md`).

## What is left to the builder

Execute the pandoc conversion, split, dedup, and the six logged edits; verify with the acceptance checks; report the diff summary. No commits unless asked.
