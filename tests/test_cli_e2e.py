"""End-to-end CLI checks (subprocess) for project-local workflow commands."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def cli(*args: str, check: bool = True):
    proc = subprocess.run(
        [sys.executable, "-m", "mdlc", *args],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    if check and proc.returncode != 0:
        raise AssertionError(f"mdlc {' '.join(args)} failed: {proc.stderr}")
    return proc


class CliEndToEndTest(unittest.TestCase):
    def test_cli_workflow(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = str(Path(tmp) / "p")
            out = json.loads(cli("init", "--project", project, "--name", "cli-e2e", "--budget", "1=5").stdout)
            self.assertTrue(Path(out["state_db"]).is_file())
            cli("budget", "set", "--project", project, "--stage", "1", "--limit", "5")

            run = json.loads(cli(
                "run", "start", "--project", project, "--stage", "1", "--step", "s1",
                "--actor", "agent:producer", "--budget-limit", "2", "--env", "local",
                "--inputs", '{"snapshot":"raw@v1"}',
            ).stdout)
            cli("run", "finish", "--project", project, "--run", run["id"], "--status", "completed", "--cost", "1.5")
            over = cli(
                "run", "start", "--project", project, "--stage", "1", "--step", "s2",
                "--actor", "agent:producer", "--budget-limit", "4", check=False,
            )
            self.assertNotEqual(over.returncode, 0)
            self.assertIn("budget_exceeded", over.stderr)

            cli("artifact", "register", "--project", project, "--id", "rulebook", "--stage", "1", "--path", "docs/rulebook.md")
            cli(
                "artifact", "register", "--project", project, "--id", "features", "--stage", "5",
                "--path", "data/features.csv", "--depends-on", "rulebook",
            )
            upd = json.loads(cli("artifact", "update", "--project", project, "--id", "rulebook", "--stage", "1").stdout)
            self.assertEqual(upd["stale_marked"], 1)
            art = json.loads(cli("artifact", "list", "--project", project).stdout)["artifacts"]
            self.assertEqual({a["id"]: a["state"] for a in art}, {"rulebook": "valid", "features": "stale"})

            cli("decision", "add", "--project", project, "--id", "D1", "--stage", "1",
                "--text", "scope", "--status", "approved", "--owner", "human:owner")
            cli("hypothesis", "add", "--project", project, "--id", "H1", "--stage", "1", "--text", "h")

            # Protected test set requires an existing file, hash check, and human exposure approval.
            test_csv = Path(tmp) / "p" / "data" / "test.csv"
            test_csv.parent.mkdir(parents=True, exist_ok=True)
            test_csv.write_text("id,churn\n1,0\n2,1\n")
            ts = json.loads(cli(
                "testset", "designate", "--project", project, "--name", "pt", "--path", "data/test.csv",
                "--stage", "5", "--policy", "frozen",
            ).stdout)
            self.assertEqual(len(ts["sha256"]), 64)
            cli("testset", "verify", "--project", project)
            denied = cli(
                "run", "start", "--project", project, "--stage", "11", "--step", "eval",
                "--actor", "agent:eval", "--uses-testset", check=False,
            )
            self.assertNotEqual(denied.returncode, 0)
            self.assertIn("protected_testset", denied.stderr)
            rejected = cli(
                "approve", "--project", project, "--gate", "testset_exposure", "--decision", "approved",
                "--actor", "agent:bot", "--version", "v1", "--scope", "eval", "--conditions", "none", check=False,
            )
            self.assertNotEqual(rejected.returncode, 0)

            cli("review", "request", "--project", project, "--stage", "1", "--kit", '{"task":"x"}')
            cli("review", "record", "--project", project, "--stage", "1", "--reviewer", "reviewer:r1",
                "--outcome", "pass", "--scope", "s", "--inputs", "i", "--checks", "c")
            gate = json.loads(cli("gate", "check", "--project", project, "--stage", "1").stdout)
            self.assertTrue(gate["ok"], gate["reasons"])
            cli("gate", "complete", "--project", project, "--stage", "1")

            tracked = json.loads(cli(
                "track", "run", "--project", project, "--experiment", "exp", "--name", "run1",
                "--params", '{"seed":1}', "--metrics", '{"accuracy":0.5}',
            ).stdout)
            cli("track", "register", "--project", project, "--model", "m", "--run", tracked["run_id"])
            blocked = cli(
                "track", "promote", "--project", project, "--model", "m", "--version", "1", check=False
            )
            self.assertNotEqual(blocked.returncode, 0)
            self.assertIn("human_approval_required", blocked.stderr)

            status = json.loads(cli("status", "--project", project, "--json").stdout)
            self.assertEqual(status["project"]["name"], "cli-e2e")
            self.assertEqual(len(status["decisions"]), 1)
            self.assertEqual(len(status["hypotheses"]), 1)
            self.assertTrue(status["stages"][0]["status"] == "passed")


if __name__ == "__main__":
    unittest.main()
