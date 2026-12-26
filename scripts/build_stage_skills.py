#!/usr/bin/env python3
"""Generate stage manager and step skills from the authoritative Markdown specs.

Run: python3 scripts/build_stage_skills.py
Idempotent: regenerates .opencode/skills/mdlc-stage-* from spec/stages/*.md.
"""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC_DIR = ROOT / "spec" / "stages"
SKILL_DIR = ROOT / ".opencode" / "skills"

PHASE_RE = re.compile(r"^Phase (\d+)\s+[—-]\s+(.+?)\s*$")
NUM_SECTION_RE = re.compile(r"^(\d{2})\.(\d+)\s+(.+?)\s*$")
EXEC_ITEM_RE = re.compile(r"^\*\*(\d+)\.\s+(.+?)\*\*\s*(.*)$")
HEADING_RE = re.compile(r"^#{1,3}\s+")


def sections(text: str) -> list[tuple[int, int, str, str]]:
    """Return (start, end, heading, body) for every ## section."""
    lines = text.splitlines()
    starts = [i for i, line in enumerate(lines) if line.startswith("## ")]
    out = []
    for idx, start in enumerate(starts):
        end = starts[idx + 1] if idx + 1 < len(starts) else len(lines)
        heading = lines[start][3:].strip()
        body = "\n".join(lines[start + 1 : end]).strip()
        out.append((start, end, heading, body))
    return out


def extract_steps(stage: int, secs: list[tuple[int, int, str, str]]) -> list[tuple[str, str]]:
    """Return (title, exact authoritative text) for each numbered phase/execution item."""
    steps: list[tuple[str, str]] = []
    if stage <= 4:
        for _, _, heading, body in secs:
            m = PHASE_RE.match(heading)
            if m:
                steps.append((f"Phase {m.group(1)} — {m.group(2)}", f"## {heading}\n\n{body}".strip()))
    elif stage <= 11:
        for _, _, heading, body in secs:
            if heading != "Execution contract":
                continue
            items: list[tuple[int, str]] = []
            for line in body.splitlines():
                m = EXEC_ITEM_RE.match(line.strip())
                if m:
                    items.append((len(items), line.strip()))
                elif items and line.strip() and not HEADING_RE.match(line.strip()):
                    idx, prev = items[-1]
                    items[-1] = (idx, prev + "\n" + line)
            for num, item in items:
                m = EXEC_ITEM_RE.match(item)
                title = f"Execution {m.group(1)} — {m.group(2).rstrip('.')}"
                steps.append((title, item))
    else:
        for _, _, heading, body in secs:
            m = NUM_SECTION_RE.match(heading)
            if m:
                steps.append((f"§{m.group(1)}.{m.group(2)} — {m.group(3)}", f"## {heading}\n\n{body}".strip()))
    return steps


def frontmatter(name: str, description: str) -> str:
    return f"---\nname: {name}\ndescription: {description}\n---\n"


def skill(path: Path, body: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(body.rstrip() + "\n")


def build() -> list[tuple[int, int]]:
    counts: list[tuple[int, int]] = []
    for file in sorted(SPEC_DIR.glob("*.md")):
        stage = int(file.name[:2])
        text = file.read_text()
        secs = sections(text)
        steps = extract_steps(stage, secs)
        if not steps:
            raise SystemExit(f"no steps extracted from {file}")
        title = next(line[2:].strip() for line in text.splitlines() if line.startswith("# "))
        rel_spec = f"spec/stages/{file.name}"
        manager_id = f"mdlc-stage-{stage:02d}"
        step_ids = [f"{manager_id}-step-{i:02d}" for i in range(1, len(steps) + 1)]

        by_heading = {heading: body for _, _, heading, body in secs}
        step_headings = set()
        for _, _, heading, _ in secs:
            if stage <= 4:
                is_step = bool(PHASE_RE.match(heading))
            elif stage <= 11:
                is_step = heading == "Execution contract"
            else:
                is_step = bool(NUM_SECTION_RE.match(heading))
            if is_step:
                step_headings.add(heading)
        context_headings = {
            "Objective",
            "Objective and rationale",
            "Objective, inputs and completion boundary",
            "Objective, inputs and operating boundary",
            "Inputs",
            "Inputs and review framing",
        }
        present_context = [h for h in by_heading if h in context_headings]
        context = "\n\n".join(f"## {h}\n\n{by_heading[h]}" for h in present_context)
        closing = "\n\n".join(
            f"## {h}\n\n{by_heading[h]}"
            for h in by_heading
            if h not in context_headings and h not in step_headings
        )

        ordered = "\n".join(
            f"{i}. `{sid}` — {step_title}" for i, (sid, step_title) in enumerate(zip(step_ids, (t for t, _ in steps)), 1)
        )
        manager = frontmatter(
            manager_id,
            f"Manage Stage {stage:02d} flow, dependencies, review and gate for {title}",
        )
        manager += f"""
## Spec authority

`{rel_spec}` is authoritative. Shared rules: `spec/contracts.md`; architecture and roles: `spec/architecture.md`. If the current project has no `spec/` directory, read them from `~/repos/AIE-MDLC/spec/`.
This manager contains flow, entry/exit conditions, ordering, routing and handoff requirements, not the scientific procedure.

{context}

## Ordered step skills

{ordered}

Execute in adaptive order per the step's own decision rules; route backward or repeat with a recorded rationale. Do not skip a step unless the stage spec permits it and the rationale is recorded.

Step outcomes: completed, repeat, return to an earlier step or stage, await information or human decision, blocked, infeasible.

{closing}

## Independent review and gate

1. Assemble a limited evidence kit (task/scope, applicable rules and acceptance criteria, relevant inputs and permissions, code and artifact versions, results, known limitations) — not the full producer conversation. See `mdlc-independent-review`.
2. Launch `mdlc-reviewer` in a fresh read-only child session; record any added evidence.
3. `python3 -m mdlc review request --stage {stage} --kit '<json>'`
4. `python3 -m mdlc review record --stage {stage} --reviewer reviewer:<session-id> --outcome pass|changes_requested|blocked --scope '...' --inputs '...' --checks '...'`
5. `python3 -m mdlc gate check --stage {stage}` then `python3 -m mdlc gate complete --stage {stage}` only when unblocked.

Budget exhaustion or an unresolved consequential discrepancy does not waive a critical control. Human release/definition approvals are enforced by `python3 -m mdlc approve` and are outside model discretion.
"""
        skill(SKILL_DIR / manager_id / "SKILL.md", manager)

        for i, (sid, (step_title, exact)) in enumerate(zip(step_ids, steps), 1):
            heading = exact.splitlines()[0]
            step_body = frontmatter(
                sid,
                f"Execute Stage {stage:02d} {step_title} per {rel_spec}",
            )
            step_body += f"""
## Spec authority

Source: `{rel_spec}`, section `{heading}` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

{exact}

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage {stage} --step {sid} --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage {stage} --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage {stage} --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage {stage} --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
"""
            skill(SKILL_DIR / sid / "SKILL.md", step_body)
        counts.append((stage, len(steps)))
    return counts


if __name__ == "__main__":
    for stage, count in build():
        print(f"stage {stage:02d}: {count} step skills")
