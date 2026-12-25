"""Exercise the published examples, package entry points and contributor commands."""

import json
import re
import shlex
import subprocess
import sys
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "atlas-agent-readiness"
CLI = "skills/atlas-agent-readiness/scripts/readiness.py"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def python(*args: str) -> str:
    return subprocess.check_output([sys.executable, "-I", "-S", *args], cwd=ROOT, text=True, timeout=60)


class Distribution(unittest.TestCase):
    def test_claude_contributor_context(self):
        # Claude Code resolves imports relative to the project instruction file.
        # A root CLAUDE.md triggers a warning when validating the plugin.
        self.assertFalse((ROOT / "CLAUDE.md").exists())
        context = ROOT / ".claude/CLAUDE.md"
        self.assertEqual(read(context).strip(), "@../AGENTS.md")
        self.assertTrue((context.parent / "../AGENTS.md").samefile(ROOT / "AGENTS.md"))

    def test_examples_are_current_and_portable(self):
        python("tools/make_example.py", "--check")
        for lang in ("en", "fr"):
            report = ROOT / "docs" / "examples" / "acme" / lang / "report.html"
            self.assertLess(report.stat().st_size, 512 * 1024, f"Review the offline payload in {report}")

    def test_installation_routes_resolve_to_one_version(self):
        plugin = json.loads(read(ROOT / ".claude-plugin/plugin.json"))
        store = json.loads(read(ROOT / ".claude-plugin/marketplace.json"))
        package = json.loads(read(ROOT / "package.json"))
        (entry,) = store["plugins"]
        self.assertEqual(entry["name"], plugin["name"])
        self.assertEqual(
            (ROOT / entry["source"] / "skills" / entry["name"]).resolve(), SKILL.parent / "agent-readiness"
        )
        self.assertEqual((ROOT / package["pi"]["skills"][0] / SKILL.name).resolve(), SKILL)
        self.assertTrue((ROOT / plugin["icon"]).is_file())
        instructions = read(SKILL / "SKILL.md")
        self.assertLess(len(instructions.splitlines()), 500)
        version = python(CLI, "--version").strip()
        for manifest in (plugin, entry, package):
            self.assertEqual(manifest["version"], version)
        self.assertIn(f'  version: "{version}"', instructions.split("\n---\n", 1)[0].splitlines())
        self.assertIn(f"## {version} ", read(ROOT / "CHANGELOG.md"))

    def test_legacy_installer(self):
        import runpy

        sync = runpy.run_path(str(ROOT / "tools/sync_alias.py"))
        self.assertTrue(sync["package"](sync["ALIAS"]) == sync["expected_alias"](), "Run python3 tools/sync_alias.py")
        self.assertEqual(json.loads(read(ROOT / "skills.sh.json"))["redirects"], {"agent-readiness": SKILL.name})
        for name in ("agent-readiness", SKILL.name):
            self.assertIn("name: " + name + "\n", read(SKILL.parent / name / "SKILL.md"))
            self.assertEqual(python("skills/" + name + "/scripts/readiness.py", "--version"), python(CLI, "--version"))

    def test_local_references(self):
        for doc in [*ROOT.glob("*.md"), *SKILL.rglob("*.md"), *(ROOT / "maintainers").rglob("*.md")]:
            for link in re.findall(r'\]\(([^)\s]+)\)|(?:src|href)="([^"]+)"', read(doc)):
                url = urlsplit(link[0] or link[1])
                if url.scheme or url.netloc or not url.path:
                    continue
                target = (doc.parent / unquote(url.path)).resolve()
                self.assertIn(ROOT, target.parents, doc)
                self.assertTrue(target.exists(), f"{doc}: missing {url.path}")

    def test_guide_commands(self):
        scripts = json.loads(read(ROOT / "package.json"))["scripts"]
        commands = re.findall(r"`(npm run [^`]+|python3 [^`]+)`", read(ROOT / "AGENTS.md"))
        self.assertTrue(commands)
        for command in commands:
            words = shlex.split(command)
            if words[:2] == ["npm", "run"]:
                self.assertEqual(len(words), 3)
                self.assertIn(words[2], scripts)
            elif words[1:3] == ["-m", "unittest"]:
                if words[3] == "discover":
                    self.assertEqual(words[4:], ["-s", "tests"])
                else:
                    self.assertRegex(words[3], r"^tests\.test_readiness\.\w+\.test_\w+$")
                    subprocess.run(
                        [sys.executable, "-S", "-m", "unittest", words[3]],
                        cwd=ROOT,
                        timeout=60,
                        check=True,
                        stderr=subprocess.PIPE,
                    )
            else:
                self.assertTrue((ROOT / words[1]).is_file(), command)
                if words[1] == "tools/make_example.py":
                    self.assertEqual(words[2:], ["--check"])
                elif words[1] == "tools/check_atlas.py":
                    self.assertEqual(len(words), 3)
                    python("tools/check_atlas.py", "--help")
                elif words[1] == CLI:
                    self.assertEqual(words[2:], ["catalogue", "--lang", "fr"])
                    self.assertIn("loop-single-test", python(CLI, "catalogue", "--lang", "fr"))
                else:
                    self.fail(f"No validation for guide command: {command}")
        for lang, name in (("en", "README.md"), ("fr", "README.fr.md")):
            example = [CLI, "explain", "loop-single-test", "--lang", lang]
            self.assertIn("python3 " + " ".join(example), read(ROOT / name))
            self.assertIn("loop-single-test", python(*example))
