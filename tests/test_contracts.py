"""Fast checks on actual score inputs, aggregate exports and public reader data."""

import contextlib
import io
import json
import runpy
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from tools.repeat_test import intermittent

ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "skills/atlas-agent-readiness/scripts/readiness.py"


class Contracts(unittest.TestCase):
    def test_attempt_count_is_not_a_truth_value(self):
        check = runpy.run_path(str(CLI.with_name("observations.py")))["check_attempts"]
        claim = dict(
            attempts=[dict(source="sample", stage="delivered", blocker="none", intervention="none")],
            representative=True,
            accepted=True,
            checks_passed=True,
            controls_intact=True,
            test="one case",
            before="failed",
            after="passed",
        )
        self.assertIsNone(check(dict(claim, total=1), "pass"))
        for invalid in (True, "1", 1.0, None):
            self.assertTrue(check(dict(claim, total=invalid), "pass"))

    def test_public_export_rejects_mistyped_data_before_writing(self):
        render = runpy.run_path(str(CLI))["render_share"]
        for section, field, bad in (
            ("level", "achieved", True),
            ("level", "provisional", "false"),
            ("totals", "unknown", False),
            ("totals", "pass", -1),
            ("checks", "tests-unit", "passed"),
        ):
            with self.subTest(field=field), tempfile.TemporaryDirectory() as tmp:
                dest = Path(tmp) / "share"
                args = SimpleNamespace(
                    out=dest, include="level,coverage,checks", formats="json", name="report", lang="en"
                )
                data: dict[str, dict[str, object]] = dict(
                    level=dict(achieved=4, provisional=False, state="met"),
                    checks={},
                    totals={key: 0 for key in ("pass", "partial", "fail", "unknown", "na")},
                )
                data[section][field] = bad
                with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                    render(data, args)
                self.assertFalse(dest.exists())

    def test_rendering_old_results_preserves_the_assessment_version(self):
        engine = runpy.run_path(str(CLI))
        version = engine["VERSION"]
        for lang in ("en", "fr"):
            folder = ROOT / "docs/self-assessment" / lang
            page = (folder / "report.html").read_text(encoding="utf-8")
            data = json.loads(page.split('id="data"', 1)[1].split(">", 1)[1].split("</script>", 1)[0])
            self.assertEqual(data["render_version"], version)
            data.update(skill_version="0.1.0", render_version="0.2.0")
            before = json.dumps(data)
            for kind in ("full", "summary", "gaps"):
                html = engine["render_html"](data, kind)
                payload = json.loads(html.split('id="data"', 1)[1].split(">", 1)[1].split("</script>", 1)[0])
                self.assertEqual(payload["skill_version"], "0.1.0")
                self.assertEqual(payload["render_version"], version)
                self.assertIn(version, payload["d"]["footer"])
                md = engine["render_md"](data, kind)
                self.assertIn("0.1.0", md.split("## " + data["t"]["method"])[-1])
                self.assertIn(version, md.strip().splitlines()[-1])
                self.assertEqual(json.dumps(data), before)

    def test_reader_matches_scored_data(self):
        for lang in ("en", "fr"):
            page = (ROOT / f"docs/self-assessment/{lang}/report.html").read_text(encoding="utf-8")
            data = json.loads(page.split('id="data"', 1)[1].split(">", 1)[1].split("</script>", 1)[0])
            self.assertEqual(data["lang"], lang)
            statuses = [item["status"] for item in data["criteria"]]
            self.assertEqual(data["totals"]["criteria"], len(statuses))
            for status in ("pass", "partial", "fail", "unknown", "na"):
                count = data["totals"][status]
                self.assertIs(type(count), int)
                self.assertEqual(count, statuses.count(status))
            self.assertEqual(
                data["level"]["achieved"], max((row["level"] for row in data["levels"] if row["reached"]), default=0)
            )

    def test_retry_evidence_needs_one_context(self):
        same = ("revision", "os", "python")
        self.assertTrue(intermittent(same, same, ["fail", "pass"]))
        for other in (("other", "os", "python"), ("revision", "os", "new"), ("", "os", "python")):
            self.assertFalse(intermittent(same, other, ["fail", "pass"]))
        for results in (["pass", "pass"], ["inconclusive", "pass"], ["fail", "fail"]):
            self.assertFalse(intermittent(same, same, results))
