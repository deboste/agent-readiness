"""Test maintainer tools without touching a tag or publishing a release."""

import hashlib
import json
import subprocess
import sys
import uuid
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

from tools.prepare_release import draft

ROOT = Path(__file__).resolve().parents[1]


class Release(unittest.TestCase):
    def test_draft(self):
        for message, expected in [
            ("fix: old command", "1.2.4"),
            ("feat(ui): add a report", "1.3.0"),
            ("fix!: remove old format", "2.0.0"),
            ("docs: manual\n\nBREAKING CHANGE: output", "2.0.0"),
        ]:
            version, notes = draft("1.2.3", [message, "older title"])
            self.assertEqual(version, expected)
            self.assertIn(message.splitlines()[0], notes)
            self.assertIn("older title", notes)
        with self.assertRaises(ValueError):
            draft("1.2.3", [])

    def test_release_only_contains_committed_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            def git(*args):
                subprocess.run(
                    ["git", "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid", *args],
                    cwd=root,
                    check=True,
                )

            git("init", "-q")
            for name in ("atlas-agent-readiness", "agent-readiness"):
                folder = root / "skills" / name
                (folder / "scripts").mkdir(parents=True)
                (folder / "SKILL.md").write_text(name)
                (folder / "scripts/readiness.py").write_text("pass")
            (root / "package.json").write_text('{"version":"1.2.3"}')
            for filename in ("LICENSE", "NOTICE"):
                (root / filename).write_text(filename)
            git("add", ".")
            git("commit", "-qm", "fixture")
            (root / "skills/agent-readiness/private.txt").write_text("untracked")
            (root / "skills/agent-readiness/SKILL.md").write_text("modified")
            command = [sys.executable, ROOT / "tools/build_release.py", "dist"]
            subprocess.run(command, cwd=root, check=True)
            out = root / "dist"
            for name in ("atlas-agent-readiness", "agent-readiness"):
                archive = out / (name + ".zip")
                digest = hashlib.sha256(archive.read_bytes()).hexdigest()
                self.assertEqual((out / (name + ".zip.sha256")).read_text(), f"{digest}  {name}.zip\n")
                bom = json.loads((out / (name + ".cdx.json")).read_text())
                self.assertEqual(uuid.UUID(bom["serialNumber"]).version, 4)
                self.assertEqual(bom["metadata"]["component"]["hashes"][0]["content"], digest)
                with ZipFile(archive) as z:
                    self.assertEqual(z.read(name + "/SKILL.md").decode(), name)
                    self.assertEqual(
                        set(z.namelist()),
                        {name + "/" + p for p in ["SKILL.md", "scripts/readiness.py", "LICENSE", "NOTICE"]},
                    )
                    self.assertEqual(
                        {f["name"]: f["hashes"][0]["content"] for f in bom["components"]},
                        {p: hashlib.sha256(z.read(p)).hexdigest() for p in z.namelist()},
                    )
            self.assertNotEqual(subprocess.run(command, cwd=root, capture_output=True).returncode, 0)
