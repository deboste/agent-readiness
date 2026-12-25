import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from test_readiness import ROOT, fill, make_repo, run


class Action(unittest.TestCase):
    def test_private_inputs_badge_and_regression(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            repo = root / "repo"
            repo.mkdir()
            make_repo(repo, {"main.py": "print(1)"})
            run("collect", "--repo", repo, "--out", root)
            fp = root / "findings.json"
            out = root / "outputs"
            summary = root / "summary"
            data = fill(fp, lambda *_: "pass")
            data["findings"]["tests-unit"]["evidence"] = "PRIVATE::warning::never"
            (root / "base.json").write_text(json.dumps(data))

            def action(current, baseline=""):
                env = dict(
                    os.environ,
                    GITHUB_WORKSPACE=d,
                    RUNNER_TEMP=d,
                    AUDIT_CURRENT=current,
                    AUDIT_BASELINE=baseline,
                    AUDIT_LANG="en",
                    GITHUB_OUTPUT=str(out),
                    GITHUB_STEP_SUMMARY=str(summary),
                )
                return subprocess.run(
                    [sys.executable, "-I", "-S", ROOT / "tools/action.py"], env=env, capture_output=True, text=True
                )

            first = action("base.json")
            self.assertEqual(first.returncode, 0, first.stderr)
            self.assertIn("regressed=unchecked", out.read_text())
            self.assertEqual(action("findings.json", "base.json").returncode, 0)
            self.assertIn("regressed=false", out.read_text())
            data["findings"]["tests-unit"]["status"] = "fail"
            fp.write_text(json.dumps(data))
            failed = action("findings.json", "base.json")
            self.assertEqual(failed.returncode, 3)
            self.assertIn("regressed=true", out.read_text())
            badge = Path(out.read_text().splitlines()[0].split("=", 1)[1])
            self.assertIn("<svg", badge.read_text())
            self.assertNotRegex(badge.read_text(), r"\bv\d+")
            self.assertNotIn(
                "PRIVATE", out.read_text() + summary.read_text() + badge.read_text() + failed.stdout + failed.stderr
            )
            data["access"] = ["files", "forge"]
            fp.write_text(json.dumps(data))
            self.assertEqual(action("findings.json", "base.json").returncode, 4)
            self.assertIn("regressed=incomparable", out.read_text())
            (root / "link").symlink_to(fp)
            for invalid in ("../findings.json", "link", str(fp), ""):
                self.assertNotEqual(action(invalid).returncode, 0)
