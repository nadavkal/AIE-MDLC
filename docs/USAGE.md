# AIE-MDLC plugin usage

Local-first OpenCode v2 plugin (Claude Code-compatible Markdown skills) for the
15-stage AIE-MDLC lifecycle. Markdown in `spec/` is authoritative; this plugin
implements flow, state, gates and local adapters around it. It is not a claim
of empirical validation or production readiness.

## What is here

| Path | Purpose |
|---|---|
| `.opencode/opencode.jsonc` | OpenCode v2 project config: skills root, permissions, commands (`/mdlc-status`, `/mdlc-review`), reviewer agent |
| `.opencode/agents/mdlc-reviewer.md` | Read-only reviewer subagent (`mode: subagent`; edit, shell, subagent, web denied; read/glob/grep allowed) |
| `.opencode/skills/mdlc-lifecycle-orchestrator/` | Lifecycle orchestrator skill |
| `.opencode/skills/mdlc-independent-review/` | Manager-side bounded review handoff skill |
| `.opencode/skills/mdlc-stage-01..15/` | 15 stage manager skills |
| `.opencode/skills/mdlc-stage-NN-step-MM/` | Step skills generated verbatim from every spec phase / execution item / numbered section |
| `scripts/build_stage_skills.py` | Regenerates all stage manager and step skills from `spec/stages/*.md` |
| `mdlc/` | Local-first runtime: SQLite state store, run manifests, gates, approvals, budgets, artifact lineage, ledgers, local tracking/registry adapter |
| `environment.yml` | Minimal Conda environment spec (Python + local MLflow) |
| `pyproject.toml` | Installable Local-first runtime (`pip install -e .`, console script `mdlc`) |
| `docs/STAGE_AUDIT.md` | Per-stage spec-to-skill audit table |
| `tests/` | Stdlib `unittest` checks (spine, CLI e2e, stage coverage) |
| `examples/milestone1_self_check.py` | Architecture §15 first-milestone self-check on synthetic tabular data |

## Install the runtime

From the plugin repo:

```sh
pip install -e .
```

Then `python3 -m mdlc` and `mdlc` work in any target project directory.
(Without installing, run `PYTHONPATH=<plugin-repo> python3 -m mdlc` from the
target project.)

### Global setup (optional)

To make the CLI, skills and reviewer agent available from every project:

- Install the package (for example `pip install -e .` in a venv) or place a
  `.pth` file containing the repository path in your Python `site-packages`.
  Then `python3 -m mdlc` works from any project directory without `PYTHONPATH`.
- Symlink the generated skills and reviewer agent into your OpenCode config:

  ```sh
  REPO=/path/to/AIE-MDLC
  mkdir -p ~/.config/opencode/skills ~/.config/opencode/agents
  for skill in "$REPO"/.opencode/skills/mdlc-*; do
    ln -s "$skill" ~/.config/opencode/skills/
  done
  ln -s "$REPO/.opencode/agents/mdlc-reviewer.md" ~/.config/opencode/agents/
  ```

- Copy the `/mdlc-status` and `/mdlc-review` command definitions from
  `.opencode/opencode.jsonc` into your global OpenCode configuration if you
  want them available outside this repository.

When a target project has no `spec/` directory, point skills at this
repository's `spec/` or copy the relevant specs into the target project.

## Invoking the plugin

### OpenCode v2

1. Create/enter a project directory and initialize state there:

   ```sh
   cd <project>
   python3 -m mdlc init --name <project-name> --budget <stage>=<amount> ...
   ```

   Use the plugin repo on `PYTHONPATH` or run from this directory with
   `--project <project>` (e.g. `python3 -m mdlc --project <project> status --json`).

2. In OpenCode, open the project and ask to start or resume the MDLC, or load
   the `mdlc-lifecycle-orchestrator` skill. It routes to `mdlc-stage-NN`, which
   invokes its `mdlc-stage-NN-step-MM` skills.
3. Before a stage gate, follow `mdlc-independent-review`: assemble a bounded
   kit, launch the `mdlc-reviewer` subagent in a fresh child session (the
   `/mdlc-review <kit>` command is a shortcut), then record the verdict with
   `python3 -m mdlc review record --reviewer reviewer:<session> ...`.
4. Check state any time with `/mdlc-status` or `python3 -m mdlc status --json`.

### Claude Code

Skills are plain Markdown (`SKILL.md` with `name` + `description`). Copy or
symlink `.opencode/skills/*` into the project's `.claude/skills/` and use the
same CLI workflow. The reviewer must still run in a separate, restricted
session; Claude Code agent/agent-tool configuration is not included here.

## Runtime CLI

All commands default to the project directory in `$MDLC_PROJECT` or the current
directory; pass `--project <dir>` after the command name.

```sh
# State and budgets
python3 -m mdlc init --name NAME --budget 4=100
python3 -m mdlc status --json
python3 -m mdlc budget set --stage 4 --limit 100

# Run manifest + budget enforcement
python3 -m mdlc run start --stage 4 --step mdlc-stage-04-step-02 --actor agent:producer \
  --budget-limit 10 --env conda-env --inputs '{"snapshot":"raw@v1"}'
python3 -m mdlc run finish --run <run-id> --status completed --cost 4.2 \
  --outputs '{"artifact":"eda-pack"}' --next-action "synthesize"
python3 -m mdlc run list
python3 -m mdlc run resume --run <run-id> --actor agent:orchestrator \
  --note "verified external job state before retrying"

# Artifacts, lineage, invalidation (prior versions retained)
python3 -m mdlc artifact register --id rulebook --stage 1 --path docs/rulebook.md
python3 -m mdlc artifact register --id features --stage 6 --path feat.py --depends-on rulebook
python3 -m mdlc artifact update --id rulebook --stage 1 --path docs/rulebook.md
python3 -m mdlc artifact list

# Decision / hypothesis ledgers
python3 -m mdlc decision add --id D-001 --stage 1 --text "..." --status approved --owner human:owner
python3 -m mdlc hypothesis add --id H-001 --stage 4 --text "..." --evidence "..."

# Independent review handoff and gate
python3 -m mdlc review request --stage 4 --kit '{"task":"..."}'
python3 -m mdlc review record --stage 4 --reviewer reviewer:<session> --outcome pass \
  --scope "..." --inputs "..." --checks "..." --notes "..."
python3 -m mdlc gate check --stage 4
python3 -m mdlc gate complete --stage 4

# Protected test set and human approvals
python3 -m mdlc testset designate --name protected-test --path data/test.csv --stage 5 --policy "frozen"
python3 -m mdlc testset verify
python3 -m mdlc approve --gate testset_exposure --decision approved --actor human:owner \
  --version v1 --scope "single independent evaluation" --conditions "no tuning on test data"
python3 -m mdlc approve --gate stage12_release --decision approved --actor human:owner \
  --version 1 --scope "release" --conditions "mode=direct_cutover; fallback verified; observation window set"
python3 -m mdlc approve --gate stage14_decision --decision approved --actor human:owner \
  --version cand-1 --scope "challenger decision or documented no-change" --conditions "human decision recorded"
python3 -m mdlc approve --gate stage15_withdrawal --decision approved --actor human:alice \
  --version 1 --scope "withdraw" --conditions "reversible"
python3 -m mdlc approve --gate stage15_decommission --decision approved --actor human:bob \
  --version 1 --scope "decommission" --conditions "permanent"

# Local tracking / registry adapter
python3 -m mdlc track run --experiment EXP --name RUN --params '{}' --metrics '{}'
python3 -m mdlc track register --model M --run <run-id>
python3 -m mdlc track promote --model M --version 1 --alias champion
python3 -m mdlc track show
```

Enforced outside model discretion:
- Gates need a current passing independent review, no stale stage artifacts, prerequisite
  stage passed, and budget within limit. A budget exit is not a pass.
- Reviewer identity must be `reviewer:<session>` and differ from stage producers.
- Approvals require `human:<name>` actors; `stage12_release` needs version and conditions
  (latest approval must still be `approved`); Stage 14 needs a recorded human `stage14_decision`;
  Stage 15 needs two distinct human actors (withdrawal approved before decommission).
- `--uses-testset` is refused outside Stage 11, without human `testset_exposure` approval,
  or when the protected file's recorded SHA-256 changed. Artifacts and non-Stage-11 run inputs
  cannot reference the protected test-set path.
- Artifact updates mark transitive `--depends-on` dependents (and later-stage artifacts) stale
  and preserve version history.
- Champion alias promotion requires an approved `stage12_release` matching the model version.

## Local-first defaults and skipped adapters

- **State:** project-local SQLite (`.mdlc/mdlc.sqlite3`) plus `.mdlc/mlflow/`.
  Run `python3 -m mdlc` with Python 3 stdlib; no third-party package is required
  for the runtime.
- **Conda:** `environment.yml` is the plugin's minimal local env (Python +
  MLflow). Project-owned scientific dependencies stay in the customer project's
  own versioned Conda environment.
- **Local tracking/registry:** `.mdlc/mlflow/`. When `mlflow` is installed,
  `mdlc.tracking` logs to a local file store (`mlruns/`); otherwise it writes a
  JSON fallback (`runs.json`, `registry.json`). Both are local adapters, not a
  remote MLflow server.
- **Optional adapters NOT implemented:** BigQuery/Athena, dbt, Feast, remote
  MLflow, remote execution/servers, serving platforms, canary controller and
  automated release integration. Stage 12 §12.7 governs release mode: canary is
  preferred when feasible; human-approved direct controlled cutover with
  safeguards is allowed otherwise. MLflow champion alias alone does not deploy
  or authorize anything.

## Runnable checks

Run from the repo root:

```sh
python3 -m unittest discover -s tests -v
python3 examples/milestone1_self_check.py
python3 scripts/build_stage_skills.py   # regenerate stage skills from spec
```

`tests/test_spine.py` checks state transitions, budget enforcement, gates and
human approvals, stale invalidation with preserved history, protected-test
isolation, reviewer handoff rules, resume notes, ledgers and tracking promotion.
`tests/test_stage_coverage.py` checks every stage 01–15 has a manager and one
step skill per numbered spec phase/execution item, step skills reference their
spec file, skill IDs match frontmatter, manager skills list all steps, the
reviewer agent is a read-only subagent, and config exists.
`tests/test_cli_e2e.py` runs the installed-style CLI as subprocesses end to end
(init, budget refusal, artifact dependency stale invalidation, ledgers, test-set
hash + exposure approval, review/gate, tracking promotion refusal).
`examples/milestone1_self_check.py` exercises the architecture §15 milestone on
synthetic tabular data: project init, stage routing, persisted state, separate
review identities, local tracking/registry, protected independent evaluation.

## Validated in live OpenCode v2.6.6 vs not validated

Validated locally on 2026-12-25 with the installed OpenCode v2.6.6 CLI:
- `opencode debug agents` discovers `mdlc-reviewer` with `mode: subagent` and
  effective last-match permissions allowing only read/glob/grep.
- A live `opencode run --agent mdlc-reviewer` session had only read/glob/grep
  tools; its attempt to create a file was refused and the file remained absent.
- A live primary OpenCode session listed the `mdlc-*` skills and launched the
  `mdlc-reviewer` subagent in a fresh child session (distinct session ID,
  returned reply). This validates the runtime mechanism, not a full stage review.
- `pip install -e .` in a temp venv, then `python3 -m mdlc` / `mdlc` from a
  separate target directory, works.

NOT validated / residual risks:
- Real OS/container isolation between producer and reviewer sessions; tool
  permissions are runtime-enforced, not a security boundary (D-04).
- Full `/mdlc-review <kit>` command flow, session durability/restart recovery,
  and Claude Code agent/skill loading.
- Protected test-set enforcement is CLI/state plus a file hash check; it does
  not isolate files or OS/cloud permissions. Real access controls must enforce
  the boundary.
- MLflow server path (`mlflow` imported) is not exercised here because `mlflow`
  is not installed; only the local-json fallback was run. Conda environment
  creation from `environment.yml` was not run.
- Self-check data and parameters are synthetic examples, not empirical
  validation or specification thresholds.
- Spec open decisions (budgets, thresholds, approval authorities, concurrency
  and locking, retention) remain project-configured; the runtime stores them
  without inventing values. Concurrency/locking is SQLite default locking only.
