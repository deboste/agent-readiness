"""Synthetic evidence only. No network, credentials or actual repository samples."""

import runpy
import unittest

from test_readiness import SCRIPT, observations_for_fixture

rules = runpy.run_path(str(SCRIPT.with_name("observations.py")))
CI = "ci-on-push"
SEC = "sec-secret-scanning"


class ScopedObservations(unittest.TestCase):
    def setUp(self):
        self.checks: dict[str, dict] = {k: dict(status="pass") for k in rules["REQUIRED"]}
        self.data: dict = dict(
            repo=dict(remote="a", branch="main", commit="c" * 40), apps=[dict(path=".")], findings=self.checks
        )
        observations_for_fixture(self.data)
        self.rows = self.checks[CI]["observation"]["changes"]

    def problem(self, key, **fields):
        item = self.checks[key]
        item["observation"].update(fields)
        return rules["validate"](key, item, self.data)

    def test_before_after_and_threshold(self):
        for row in self.rows[:16]:
            row.update(phase="after_push")
        for row in self.rows[16:]:
            row.update(result="cancelled")
        counts = rules["notes"](self.data)
        self.assertEqual((counts["before"], counts["after"]), (0, 16))
        self.assertTrue(self.problem(CI, release_locked=True))
        for row in self.rows[:15]:
            row.update(phase="before_integration")
        self.assertTrue(self.problem(CI))
        self.rows[15]["phase"] = "before_integration"
        self.assertIsNone(self.problem(CI))
        self.rows.pop()
        self.assertTrue(self.problem(CI))

    def test_inapplicable_success(self):
        for change in (
            dict(result="cancelled"),
            dict(result="skipped"),
            dict(tested_revision="a" * 40),
            dict(all_required_passed=False),
            dict(completed_at="2026-01-02T11:05:00+01:00"),
            dict(completed_at="2026-01-02T10:06:00"),
            dict(phase="before_release"),
        ):
            rows = [dict(r, **change) for r in self.rows]
            self.assertTrue(self.problem(CI, changes=rows))
        self.assertTrue(self.problem(CI, changes=self.rows[:1] * 20))
        self.assertIsNone(
            self.problem(
                CI,
                changes=[
                    dict(r, queue_revision="d" * 40, tested_revision="d" * 40, queue_source="batch") for r in self.rows
                ],
            )
        )

    def test_only_dependent_claims_lose_credit(self):
        key = "quality-linter"
        self.checks[key] = dict(
            status="pass", observation=dict(source="receipt", subject="lint", snapshot=self.data["snapshot"])
        )
        self.rows.clear()
        self.assertTrue(self.problem(key, depends_on=CI))
        self.assertIsNone(self.problem(key, depends_on=None))

    def test_separate_command_and_hook(self):
        key = "loop-pre-commit-hooks"
        self.checks[key] = dict(
            status="pass", observation=dict(snapshot=self.data["snapshot"], subject="command", source="local")
        )
        self.assertIsNone(self.problem(key))
        self.assertTrue(self.problem(key, subject="hook", active=True, executable=False))
        self.assertTrue(self.problem(key, active=False, executable=True))
        self.assertIsNone(self.problem(key, active=True))

    def test_clean_control_staged_only_history_and_independent_server(self):
        self.assertIsNone(self.problem(SEC))
        for key, value in (
            ("clean", "rejected"),
            ("index", "missing tool"),
            ("outgoing", "unreachable"),
            ("ordinary_path", False),
            ("ref_unchanged", False),
            ("server", "unknown"),
        ):
            claim = self.checks[SEC]["observation"]
            previous = claim[key]
            self.assertTrue(self.problem(SEC, **{key: value}))
            claim[key] = previous

    def test_default_forms_and_effective_controller(self):
        key = "tasks-issue-templates"
        self.assertTrue(self.problem(key, branch="feature"))
        self.assertIsNone(self.problem(key, branch="main", graphql=[], source="YAML form in creation flow"))
        self.assertTrue(self.problem("tasks-pr-template", automatic=False))
        self.assertTrue(self.problem("sec-agent-permissions", subject="child"))

    def test_identity_bound_to_worktree_and_scope(self):
        for change in (dict(remote="b"), dict(commit="b" * 40), dict(branch="other"), dict(dirty=True, changes="new")):
            old = self.data["repo"]
            self.data["repo"] = dict(old, **change)
            self.assertTrue(self.problem(CI))
            self.data["repo"] = old
        self.data["apps"].append(dict(path="service"))
        self.assertTrue(self.problem(CI))

    def test_scope_confirmation(self):
        import json
        import tempfile
        from pathlib import Path
        from test_readiness import run

        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "findings.json"
            self.data["schema"] = "agent-readiness/findings@4"
            path.write_text(json.dumps(self.data))
            self.assertNotEqual(run("snapshot", "--findings", path, check=False).returncode, 0)
            self.data["findings"] = {}
            path.write_text(json.dumps(self.data))
            self.assertEqual(run("snapshot", "--findings", path).stdout.strip(), self.data["snapshot"])
