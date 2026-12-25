"""Contributor-only checks for the optional review summary."""

import unittest

from tools.review import attention, follow_up, missions


class Review(unittest.TestCase):
    def test_sensitive_path_stays_visible_among_routine_files(self):
        for path in (
            "skills/agent-readiness/scripts/readiness.py",
            "skills/atlas-agent-readiness/criteria/atlas.json",
            ".github/workflows/release.yml",
            ".codex/hooks.json",
            "tools/review.py",
        ):
            self.assertEqual(attention(["README.md", path, "docs/self-assessment/fr/report.html"]), [path])
        self.assertEqual(attention(["docs/self-assessment/fr/badge.svg", "CONTRIBUTING.md"]), [])

    def test_outcomes_and_interventions_are_separate(self):
        first = dict(id="1", status="accepted", handoffs=False, planned=True, evidence="PR 1")
        second = dict(id="2", status="abandoned", handoffs=True, planned=False, evidence="local note")
        self.assertEqual(missions([first, second]), dict(accepted=1, abandoned=1, open=0, handoffs=1, planned=1))
        for bad in (first, dict(second, planned="false"), dict(second, status="merged"), dict(second, evidence="")):
            with self.assertRaises(ValueError):
                missions([first, bad])

    def test_decisions_do_not_erase_regressions(self):
        report = {"previous": {"regressed": ["ci-on-push", "tests-unit"]}}
        self.assertEqual(follow_up(report, {"ci-on-push": "investigate job 2", "tests-unit": " "}), ["tests-unit"])
        self.assertEqual(len(report["previous"]["regressed"]), 2)
        for other in ({}, dict(report, comparison={"state": "incomparable"})):
            with self.assertRaises(ValueError):
                follow_up(other, {})
