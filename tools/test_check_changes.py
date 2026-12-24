"""Exercise the local scanner with synthetic data in a disposable, offline Git repository."""

import json
import os
import secrets
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

CHECK = Path(__file__).with_name("check_changes.py").resolve()


class SecretChecks(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "repo"
        self.root.mkdir()
        self.env = {**os.environ, "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": os.devnull}
        for name in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR"):
            self.env.pop(name, None)
        self.git("init", "-q", "-b", "main")
        self.baseline = self.root / ".secrets.baseline"
        self.baseline.write_text('{"results": {}}', encoding="utf-8")
        self.folder = self.root / "docs"
        self.folder.mkdir()
        self.file = self.folder / "notes.txt"
        self.file.write_text("safe\n", encoding="utf-8")
        self.git("add", ".secrets.baseline", "docs/notes.txt")
        self.git("commit", "-qm", "fixture")
        self.git("switch", "-qc", "topic")
        self.marker = "fixture" + secrets.token_hex(18)

    def git(self, *args):
        subprocess.run(
            ["git", "-c", "user.name=test", "-c", "user.email=test@example.invalid", *args],
            env=self.env,
            cwd=self.root,
            check=True,
            timeout=10,
        )

    def rejects(self, reason):
        result = subprocess.run(
            [sys.executable, CHECK], cwd=self.root, env=self.env, capture_output=True, text=True, timeout=20
        )
        if self.marker in result.stdout + result.stderr:
            self.fail("Scanner printed the synthetic value")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(reason, result.stderr)

    def test_secret_only_in_index(self):
        self.file.write_text('password = "' + self.marker + '"\n', encoding="utf-8")
        self.git("add", "docs/notes.txt")
        self.file.write_text("safe\n", encoding="utf-8")
        self.rejects("Possible secret")

    def test_clean_partial_staging_still_refused(self):
        self.file.write_text("first change\n", encoding="utf-8")
        self.git("add", "docs/notes.txt")
        self.file.write_text("second change\n", encoding="utf-8")
        self.rejects("Partially staged files")

    def test_removed_from_worktree_and_later_commit(self):
        self.file.write_text('password = "' + self.marker + '"\n', encoding="utf-8")
        self.git("commit", "-qam", "introduce synthetic value")
        self.file.write_text("safe\n", encoding="utf-8")
        self.rejects("Possible secret")
        self.git("commit", "-qam", "restore file")
        self.rejects("Possible secret")

    def test_baseline_cannot_hold_additional_data(self):
        self.baseline.write_text(json.dumps({"results": {}, "note": self.marker}), encoding="utf-8")
        self.rejects("Only reviewed fingerprints")
        self.git("commit", "-qam", "extra baseline field")
        self.baseline.write_text('{"results": {}}', encoding="utf-8")
        self.rejects("Only reviewed fingerprints")

    def test_parent_symlink(self):
        external = self.root.parent / "outside"
        self.folder.rename(external)
        self.folder.symlink_to(external, target_is_directory=True)
        self.rejects("Cannot check a symlink")


if __name__ == "__main__":
    unittest.main()
