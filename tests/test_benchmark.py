"""Integrity checks for the dated public study. No project code or network access."""

import json
import unittest
from collections import Counter
from pathlib import Path

BENCHMARK = Path(__file__).resolve().parents[1] / "docs" / "benchmark"


class Benchmark(unittest.TestCase):
    def test_reader_uses_current_release(self):
        version = json.loads((BENCHMARK.parents[1] / "package.json").read_text())["version"]
        self.assertIn(f'D.render_version="{version}"', (BENCHMARK / "reader.js").read_text())
        for lang in ("en", "fr"):
            self.assertIn(f"{version}</footer>", (BENCHMARK / lang / "index.html").read_text())
        for path in (BENCHMARK / "reports").glob("*/*/index.html"):
            page = path.read_text()
            self.assertIn(f"reader.js?v={version}", page)
            data = json.loads(page.split('id="data" type="application/json">', 1)[1].split("</script>", 1)[0])
            self.assertEqual(data["skill_version"], "0.26.0")
            self.assertEqual(data["render_version"], version)
            self.assertIn(f"Atlas Agent Readiness {version}.", data["d"]["footer"])

    def test_public_reports(self):
        sources = json.loads((BENCHMARK / "data.json").read_text())
        scores = json.loads((BENCHMARK / "scores.json").read_text())
        self.assertEqual(len(set(row["repo"] for row in sources)), 50)
        self.assertEqual([s["repo"] for s in sources], [s["repo"] for s in scores])
        catalogue = (BENCHMARK / "catalogue.js").read_text().split("const atlasCatalogue = ", 1)[1]
        fields = json.loads(catalogue.rstrip(";\n"))["fields"]
        self.assertEqual(len(fields), 80)
        split_checks = {"types-checked", "types-strict", "dev-traces", "dev-metrics", "service-health", "alert-routing"}
        self.assertTrue(split_checks <= fields.keys())
        for source, score in zip(sources, scores):
            with self.subTest(repo=source["repo"]):
                page = (BENCHMARK / "reports" / source["repo"] / "index.html").read_text()
                raw = page.split('<script id="data" type="application/json">', 1)[1].split("</script>", 1)[0]
                self.assertNotRegex(raw, r"(/Users/|/home/|/private/|file://|/tmp/)")
                data = json.loads(raw)
                self.assertEqual(data["repo"]["name"], source["repo"])
                self.assertEqual(data["repo"]["commit"], source["revision"][:10])
                self.assertEqual(data["rubric"], "atlas-v6")
                self.assertEqual(score["rubric"], data["rubric"])
                self.assertEqual(score["skill_version"], data["skill_version"])
                self.assertEqual(score["criteria"], len(data["criteria"]))
                self.assertEqual([c["id"] for c in data["criteria"]], list(fields))
                data["criteria"] = [{**fields[c["id"]], **c} for c in data["criteria"]]
                counts = Counter(c["status"] for c in data["criteria"])
                self.assertEqual(sum(counts.values()), 80)
                for status in ("pass", "partial", "fail", "unknown", "na"):
                    self.assertEqual(counts[status], score[status])
                    self.assertEqual(counts[status], data["totals"][status])
                self.assertTrue(score["checks"].keys() <= fields.keys())
                for c in data["criteria"]:
                    if c["status"] == "pass":
                        self.assertTrue(any(ref in c["evidence"] for ref in data["refs"]), c["id"])
                    if c["id"] in split_checks and c["status"] != "na":
                        self.assertEqual(c["max"], 1)
                    if c["id"] in score["checks"]:
                        self.assertEqual(c["status"], score["checks"][c["id"]])
                for level in data["levels"]:
                    rows = [c for c in data["criteria"] if fields[c["id"]]["level"] == level["level"]]
                    for key in ("points", "max"):
                        self.assertEqual(sum(c[key] for c in rows), level[key])
                achieved = data["level"]["achieved"] if data["level"]["state"] == "met" else None
                self.assertEqual(score["level"], achieved)
                for ref in data["refs"]:
                    self.assertRegex(ref, r"^.+:[1-9][0-9]*$")
                    self.assertTrue(any(ref in c["evidence"] for c in data["criteria"]))
