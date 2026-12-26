"""Stage specification coverage and OpenCode MDLC asset checks."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STAGES_DIR = ROOT / "spec" / "stages"
SKILLS_DIR = ROOT / ".opencode" / "skills"
REVIEWER = ROOT / ".opencode" / "agents" / "mdlc-reviewer.md"
OPENCODE_JSONC = ROOT / ".opencode" / "opencode.jsonc"

EXPECTED_SPEC_FILES = [
    "01-business-discovery-and-scientific-formulation.md",
    "02-literature-review.md",
    "03-data-discovery-and-feasibility-assessment.md",
    "04-adaptive-raw-data-eda.md",
    "05-data-preparation-and-experimental-dataset-design.md",
    "06-feature-generation-and-representation-design.md",
    "07-feature-and-target-eda.md",
    "08-feature-selection-and-optimization.md",
    "09-automated-preprocessing-and-pipeline-construction.md",
    "10-model-exploration-training-and-optimization.md",
    "11-final-model-evaluation-validation-and-acceptance.md",
    "12-productionization-and-controlled-deployment.md",
    "13-production-monitoring-observability-and-diagnosis.md",
    "14-production-maintenance-and-controlled-improvement.md",
    "15-model-retirement-and-lifecycle-learning.md",
]


def numbered_steps(stage: int, text: str) -> list[int]:
    lines = text.splitlines()
    if 1 <= stage <= 4:
        return [int(m.group(1)) for line in lines if (m := re.match(r"^## Phase (\d+) —", line))]
    if 5 <= stage <= 11:
        inside = False
        nums: list[int] = []
        for line in lines:
            if line.startswith("## "):
                inside = line.strip() == "## Execution contract"
                continue
            if inside and (m := re.match(r"^\*\*(\d+)\.\s+", line)):
                nums.append(int(m.group(1)))
        return nums
    return [
        int(m.group(2))
        for line in lines
        if (m := re.match(r"^## (\d+)\.(\d+)\s+", line))
        and m.group(1) == str(stage)
    ]


class StageCoverageTest(unittest.TestCase):
    def test_all_stage_specs_exist(self):
        missing = [name for name in EXPECTED_SPEC_FILES if not (STAGES_DIR / name).is_file()]
        self.assertEqual(missing, [], f"missing stage spec files: {missing}")

    def test_each_stage_has_manager_and_step_skills(self):
        failures: list[str] = []
        for index, spec_name in enumerate(EXPECTED_SPEC_FILES, start=1):
            spec_path = STAGES_DIR / spec_name
            if not spec_path.is_file():
                failures.append(f"spec missing: {spec_path.relative_to(ROOT)}")
                continue
            manager = SKILLS_DIR / f"mdlc-stage-{index:02d}" / "SKILL.md"
            if not manager.is_file():
                failures.append(f"manager skill missing: {manager.relative_to(ROOT)}")
            steps = numbered_steps(index, spec_path.read_text(encoding="utf-8"))
            if not steps:
                failures.append(f"no numbered phases/items found in {spec_name}")
                continue
            if steps != list(range(1, len(steps) + 1)):
                failures.append(f"{spec_name}: non-contiguous numbering {steps}")
            for num in steps:
                skill = SKILLS_DIR / f"mdlc-stage-{index:02d}-step-{num:02d}" / "SKILL.md"
                if not skill.is_file():
                    failures.append(f"step skill missing: {skill.relative_to(ROOT)}")
                    continue
                if spec_name not in skill.read_text(encoding="utf-8"):
                    failures.append(f"{skill.relative_to(ROOT)} does not reference {spec_name}")
        self.assertEqual(failures, [], "\n".join(failures))

    def test_reviewer_agent_is_read_only_subagent(self):
        self.assertTrue(REVIEWER.is_file(), f"missing {REVIEWER.relative_to(ROOT)}")
        text = REVIEWER.read_text(encoding="utf-8")
        self.assertRegex(text, r"(?m)^mode:\s*subagent\s*$")
        for action in ("edit", "shell"):
            pattern = (
                rf"(?ms)^\s*-\s*action:\s*{action}\s*$\n"
                rf"\s*resource:\s*[\"']?\*[\"']?\s*$\n"
                rf"\s*effect:\s*deny\s*$"
            )
            self.assertRegex(text, pattern, f"reviewer must explicitly deny {action}")

    def test_opencode_config_exists(self):
        self.assertTrue(OPENCODE_JSONC.is_file(), f"missing {OPENCODE_JSONC.relative_to(ROOT)}")

    def test_skill_frontmatter_valid_and_ids_match_dirs(self):
        failures = []
        for skill_file in sorted(SKILLS_DIR.glob("*/SKILL.md")):
            text = skill_file.read_text(encoding="utf-8")
            if not text.startswith("---\n") or text.count("---") < 2:
                failures.append(f"{skill_file.relative_to(ROOT)}: missing frontmatter")
                continue
            fm = text.split("---", 2)[1]
            name = next((l.split(":", 1)[1].strip() for l in fm.splitlines() if l.startswith("name:")), None)
            desc = next((l.split(":", 1)[1].strip() for l in fm.splitlines() if l.startswith("description:")), None)
            if name != skill_file.parent.name:
                failures.append(f"{skill_file.relative_to(ROOT)}: name {name!r} != dir {skill_file.parent.name!r}")
            if not desc:
                failures.append(f"{skill_file.relative_to(ROOT)}: missing description")
        self.assertEqual(failures, [], "\n".join(failures))

    def test_stage_skills_cover_verbatim_spec_text(self):
        # Spot-check every manager lists all its step IDs and includes its spec filename.
        failures = []
        for index, spec_name in enumerate(EXPECTED_SPEC_FILES, start=1):
            manager = SKILLS_DIR / f"mdlc-stage-{index:02d}" / "SKILL.md"
            if not manager.is_file():
                failures.append(f"missing manager for stage {index:02d}")
                continue
            text = manager.read_text(encoding="utf-8")
            if spec_name not in text:
                failures.append(f"manager stage {index:02d} missing spec filename")
            steps = numbered_steps(index, (STAGES_DIR / spec_name).read_text(encoding="utf-8"))
            for num in steps:
                sid = f"mdlc-stage-{index:02d}-step-{num:02d}"
                if sid not in text:
                    failures.append(f"manager stage {index:02d} missing {sid}")
                step_file = SKILLS_DIR / sid / "SKILL.md"
                if step_file.is_file() and "## Step contract" not in step_file.read_text(encoding="utf-8"):
                    failures.append(f"{sid} missing Step contract section")
        self.assertEqual(failures, [], "\n".join(failures))


if __name__ == "__main__":
    unittest.main()
