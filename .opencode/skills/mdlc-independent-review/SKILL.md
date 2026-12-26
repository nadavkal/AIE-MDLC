---
name: mdlc-independent-review
description: Manager-side handoff for assembling a bounded review kit, launching the read-only mdlc-reviewer subagent in a fresh session, logging added evidence and recording the verdict via CLI.
---

# MDLC Independent Review Handoff

Authoritative review contract: `spec/architecture.md` §7, plus `spec/contracts.md` and the relevant `spec/stages/NN-*.md` gate. The producer writes work and evidence before review; the manager assembles a deliberately limited kit and a separate reviewer session challenges it.

## 1. Assemble the bounded evidence kit

Include only what the reviewer needs to judge the work fairly:

- task and scope, stage/step, acceptance criteria and gate question;
- applicable business and scientific rules (project rulebook, `spec/contracts.md`, stage contract, configured thresholds/policies);
- relevant inputs and data permissions (authorized sources, protected-test status, exposure policy);
- code and artifact versions (paths, hashes/versions, Git revision and dirty state where available, environment);
- results, queries, sampling recipes, seeds, logs and known limitations;
- unresolved questions, discrepancies and proposed outcome.

Do not include the full producer conversation or private session history by default. Do not withhold evidence necessary for a fair review merely to keep context small. Every scope-relevant evidence item must be identifiable and versioned. Record the kit before starting review:

`python3 -m mdlc review request --stage <N> --kit '<json kit>' [--run <run_id>]`

Suggested kit JSON keys: `task`, `stage`, `scope`, `acceptance_criteria`, `rules`, `inputs_and_permissions`, `code_versions`, `artifact_versions`, `results`, `limitations`, `run_id`.

## 2. Launch a fresh read-only reviewer session

- Use the `mdlc-reviewer` subagent (`.opencode/agents/mdlc-reviewer.md`) in a fresh child session; its permissions allow only read/glob/grep and deny edit, shell, subagent, webfetch and websearch.
- Give it only the bounded kit and instruction to return the structured verdict: scope, inputs, checks, discrepancies with severity, limitations and outcome `pass`, `changes_requested` or `blocked`.
- Capture the runtime-provided child session id as the reviewer identity `reviewer:<session>`. If the runtime does not expose a stable id, stop and flag the isolation gap; do not invent a session id.
- The reviewer must not be a producer actor. Runtime session isolation and permission enforcement must be validated in the deployed runtime; a fresh child session alone is not a security boundary.
- OpenCode command `/mdlc-review <kit>` exists as a shortcut; for normal handoff use this manager workflow so the kit is recorded first.

## 3. Log any added evidence

If the reviewer requests more evidence, the manager supplies only the requested scope, logs the addition in the kit/review record and keeps it available to both sides. Record the updated kit via `review request` if materially changed, or include additions in the review notes. Do not add hidden evidence or withhold contradictions.

## 4. Record the verdict

After the reviewer returns, record it as the named reviewer session:

`python3 -m mdlc review record --stage <N> --reviewer reviewer:<session> --outcome <pass|changes_requested|blocked> --scope "<scope>" --inputs "<inputs checked>" --checks "<checks and reproductions>" --notes "<discrepancies, severity, limitations, added evidence>" [--run <run_id>]`

Then verify with `python3 -m mdlc gate check --stage <N>`:

- `pass` only when consequential discrepancies are resolved or explicitly determined non-consequential and documented.
- `changes_requested`: return the work to the producer/stage manager, fix within scope, then request a new independent review.
- `blocked`: halt dependent work and route to the orchestrator; record the missing evidence, approval, permission or resolution needed.
- Unresolved consequential discrepancies prevent the gate from passing. Never record a pass on the reviewer's behalf or upgrade an outcome by model discretion.
