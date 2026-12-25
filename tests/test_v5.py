"""Atlas scoring and migration contracts."""

import json
import runpy
import tempfile
import unittest
from pathlib import Path

from test_readiness import SCRIPT, fill, make_repo, run


class SplitCriteria(unittest.TestCase):
    def test_independent_results_and_weighted_uncertainty(self):
        engine = runpy.run_path(str(SCRIPT))
        model, criteria = engine["load_catalogue"]()
        weighted = {c["id"]: c for c in criteria if "weight" in c}
        self.assertEqual(
            set(weighted),
            {"types-checked", "types-strict", "dev-traces", "dev-metrics", "service-health", "alert-routing"},
        )
        self.assertEqual(sum(c.get("weight", 1) for c in criteria), 77)
        for key in weighted:
            for state, expected in (("pass", 1), ("partial", 0.5), ("fail", 0), ("unknown", 0), ("na", 0)):
                f = {"apps": {"a": {"status": "pass"}, "b": {"status": state}}}
                result = engine["aggregate"](weighted[key], f, ["a", "b"], model["points"])
                self.assertEqual(result["max"], 1)
                self.assertEqual(result["points"], 1 if state == "na" else (1 + expected) / 2)
                self.assertEqual(result["unverified"], 0.5 if state == "unknown" else 0)

    def test_legacy_fingerprints_and_distinct_baselines(self):
        with tempfile.TemporaryDirectory() as root:
            repo = Path(root) / "repo"
            repo.mkdir()
            make_repo(repo, {"app.py": "print(1)"})
            for version in ("atlas-v4", "atlas-v5", "atlas-v6"):
                path = Path(root) / version
                args = ["--rubric", version] if version != "atlas-v6" else []
                run("collect", "--repo", repo, "--out", path, *args)
                src = path / "findings.json"
                data = fill(src, lambda cid, *_: "partial" if cid == "types-strict" else "pass")
                self.assertEqual(data["rubric"], version)
                run("score", "--findings", src, "--out", path)
                result = json.loads((path / "results.json").read_text())
                self.assertEqual(result["level"]["achieved"], 5)
                if version == "atlas-v4":
                    self.assertEqual(result["rules"], "ac22145a0605")
                    self.assertEqual(len(data["findings"]), 72)
                    baseline = path / "results.json"
                else:
                    if version == "atlas-v5":
                        self.assertEqual(result["rules"], "4fe9dba1dfd9")
                    self.assertEqual(len(data["findings"]), 80)
                    self.assertNotIn("quality-strict-types", data["findings"])
                    self.assertEqual(result["levels"][1]["points"], 29.5)
                    check = run(
                        "score",
                        "--findings",
                        src,
                        "--out",
                        path,
                        "--previous",
                        baseline,
                        "--fail-on-regression",
                        check=False,
                    )
                    self.assertEqual(check.returncode, 4)
                    self.assertIn("Incomparable assessments", check.stderr)
                    comparison = json.loads((path / "results.json").read_text())
                    self.assertIn("rubric", comparison["comparison"]["reasons"])
                    self.assertNotIn("previous", comparison)
                    run("portfolio", baseline, "--out", path / "archive")
                    mixed = run("portfolio", baseline, path / "results.json", "--out", path / "mixed", check=False)
                    self.assertIn("different rubrics", mixed.stderr)
                    baseline = path / "results.json"

    def test_half_point_at_threshold_and_retired_override(self):
        with tempfile.TemporaryDirectory() as root:
            repo = Path(root) / "repo"
            repo.mkdir()
            make_repo(repo, {"app.py": "print(1)"})
            config = Path(root) / "settings.json"
            config.write_text(json.dumps({"overrides": {"quality-strict-types": {"status": "pass"}}}))
            path = Path(root) / "out"
            result = run("collect", "--repo", repo, "--config", config, "--out", path)
            self.assertIn("Assess types-checked, types-strict separately", result.stderr)
            src = path / "findings.json"
            gaps = {
                "x-tests-isolation",
                "sec-gitignore",
                "quality-linter",
                "quality-formatter",
                "loop-ci-local-parity",
                "ctx-agent-instructions",
            }
            for state, points, level in (("pass", 24, 5), ("partial", 23.5, 1)):
                fill(src, lambda cid, *_: state if cid == "types-strict" else "partial" if cid in gaps else "pass")
                run("score", "--findings", src, "--out", path)
                result = json.loads((path / "results.json").read_text())
                self.assertEqual(result["levels"][1]["points"], points)
                self.assertEqual(result["level"]["achieved"], level)
