"""Exercise the contribution checks against local Git history and PR event fixtures."""

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tools import conventions as policy

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "tools/conventions.py"
TEMPLATE = (ROOT / ".github/pull_request_template.md").read_text(encoding="utf-8")
BODY = "\n".join(f"## {name}\nRéponse." for name in policy.SECTIONS)


class Conventions(unittest.TestCase):
    def test_branches(self):
        for name in (
            "fix/report-links",
            "release/v1.2.3",
            "feat/123-test",
            "feature/add-app",
            "ci/py39",
            "docs/fr",
            "chore/atlases-dev",
        ):
            self.assertFalse(policy.check_branch(name), name)
        for name in ("main", "wip", "fix/", "fix/-a", "x/a", "fix/Foo", "fix/foo/bar", "fix/a--b", "fix/a_1"):
            self.assertTrue(policy.check_branch(name), name)

    def test_headers(self):
        for title in ("fix: éviter un doublon", "feat(api-v2)!: change output", "chore!: drop support"):
            self.assertFalse(policy.check_header(title, "PR"), title)
        for title in ("Update docs", "Feat: test", "fix:  ", "fix(): bad", "ci:no space", "wip: test", "fix: a\nb"):
            self.assertTrue(policy.check_header(title, "PR"), title)

    def test_template_requires_visible_answers(self):
        self.assertEqual(len(policy.check_body(TEMPLATE)), 4)
        self.assertEqual(len(policy.check_body("")), 4)
        self.assertFalse(policy.check_body(BODY.replace("\n", "\r\n")))
        filled = TEMPLATE
        for heading in policy.SECTIONS:
            filled = filled.replace(f"## {heading}\n", f"## {heading}\nAnswer\n")
        self.assertFalse(policy.check_body(filled))
        for placeholder in ("", "<!-- example -->", "- [ ]", "TBD", "N/A"):
            self.assertEqual(len(policy.check_body(BODY.replace("Réponse.", placeholder, 1))), 1)


class GitChecks(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        self.env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)
        self.cmd("git", "init", "-qb", "main")
        self.cmd("git", "config", "user.name", "Fixture")
        self.cmd("git", "config", "user.email", "test@example.invalid")
        self.commit("historic title")
        self.cmd("git", "switch", "-qc", "fix/report-links")

    def cmd(self, *args, ok=True, data=None):
        result = subprocess.run(
            args, cwd=self.root, env=self.env, text=True, capture_output=True, input=data, timeout=10
        )
        self.assertEqual(result.returncode == 0, ok, result.stderr)
        return result.stdout.strip() if ok else result.stderr

    def commit(self, title, ok=True):
        return self.cmd("git", "commit", "--allow-empty", "-qm", title, ok=ok)

    def event(self, branch="fix/report-links", title="fix: restore links", body=BODY, ok=True):
        pr = {
            "base": {"sha": self.cmd("git", "rev-parse", "main")},
            "head": {"sha": self.cmd("git", "rev-parse", "HEAD"), "ref": branch},
            "title": title,
            "body": body,
        }
        path = self.root / "event.json"
        path.write_text(json.dumps({"pull_request": pr}), encoding="utf-8")
        self.env["GITHUB_EVENT_PATH"] = str(path)
        return self.cmd(sys.executable, "-I", SCRIPT, "pr", ok=ok)

    def test_event_and_edited_metadata(self):
        self.commit("fix(report): restore links\n\nA body.\n\nRefs: #1")
        self.event()
        self.assertIn("PR title", self.event(title="update", ok=False))
        self.assertIn("Branch", self.event(branch="main", ok=False))
        self.assertIn("Evidence", self.event(body=None, ok=False))
        self.event(title="fix: $(touch injected)")
        self.assertFalse((self.root / "injected").exists())

    def test_checks_every_commit(self):
        self.commit("unconventional")
        first = self.cmd("git", "rev-parse", "--short=12", "HEAD")
        self.commit("fix: valid tip")
        self.assertIn(first, self.event(ok=False))
        self.assertIn(first, self.cmd(sys.executable, SCRIPT, "branch", ok=False))

    def test_local_hooks(self):
        for _ in range(2):
            self.cmd(sys.executable, SCRIPT, "install")
        self.commit("bad", ok=False)
        self.commit("fix: restore links")
        sha = self.cmd("git", "rev-parse", "HEAD")
        hook = self.root / ".git/hooks/pre-push"
        for dest, ok in (("heads/fix/example", True), ("heads/main", False), ("heads/wip", False), ("tags/v1", True)):
            self.cmd(hook, "origin", "example", data=f"HEAD {sha} refs/{dest} {'0' * 40}\n", ok=ok)
        self.cmd(hook, "origin", "example", data=f"(delete) {'0' * 40} refs/heads/wip {sha}\n")
        self.cmd("git", "switch", "-qc", "bad")
        self.commit("fix: reject invalid branch", ok=False)

    def test_existing_hooks_preserved(self):
        hook = self.root / ".git/hooks/pre-push"
        hook.write_text("custom", encoding="utf-8")
        self.cmd(sys.executable, SCRIPT, "install", ok=False)
        self.assertEqual(hook.read_text(encoding="utf-8"), "custom")
        self.assertFalse((hook.parent / "commit-msg").exists())
