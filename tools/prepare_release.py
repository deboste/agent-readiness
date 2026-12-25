"""Draft a version and changelog locally. Never commit, tag or publish."""

import argparse
import datetime
import json
import re
import subprocess
import sys
from pathlib import Path

SKILL = Path("skills/atlas-agent-readiness")


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


def draft(current, messages):
    if not re.fullmatch(r"(?:0|[1-9]\d*)(?:\.(?:0|[1-9]\d*)){2}", current):
        raise ValueError("Expected a stable semantic version")
    if not messages:
        raise ValueError("No changes since the previous release")
    index = 2
    lines = []
    for message in messages:
        title = message.splitlines()[0]
        if re.match(r"\w+(?:\([^)]+\))?!: ", title) or re.search(r"^BREAKING[ -]CHANGE: ", message, re.M):
            index = 0
        elif re.match(r"feat(?:\([^)]+\))?: ", title):
            index = min(index, 1)
        lines.append("- " + title)
    version = list(map(int, current.split(".")))
    version[index] += 1
    version[index + 1 :] = [0] * (2 - index)
    return ".".join(map(str, version)), "\n".join(lines)


def changes(old, new, notes):
    edits = {}
    for path, prefix in [
        (SKILL / "scripts/readiness.py", 'VERSION = "'),
        (SKILL / "SKILL.md", '  version: "'),
        (Path(".claude-plugin/plugin.json"), '"version": "'),
        (Path(".claude-plugin/marketplace.json"), '"version": "'),
        (Path("package.json"), '"version": "'),
    ]:
        text = path.read_text(encoding="utf-8")
        target = prefix + old + '"'
        if text.count(target) != 1:
            raise ValueError(f"Expected one {old} version field in {path}")
        edits[path] = text.replace(target, prefix + new + '"')
    log = Path("CHANGELOG.md")
    text = log.read_text(encoding="utf-8")
    marker = "## Unreleased\n"
    if text.count(marker) != 1 or f"## {new} " in text:
        raise ValueError("Review the changelog headings")
    heading = f"## {new} - {datetime.date.today().isoformat()}"
    edits[log] = text.replace(marker, f"{marker}\n{heading}\n\n### Changes since v{old}\n{notes}\n")
    return edits


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    old = json.loads(Path("package.json").read_text(encoding="utf-8"))["version"]
    tag = git("describe", "--tags", "--abbrev=0", "--match", "v[0-9]*", "--first-parent")
    if tag != "v" + old:
        sys.exit("Fetch tags and verify the current version")
    messages = git("log", "--first-parent", "-z", "--format=%B", tag + "..HEAD").strip("\0").split("\0")
    new, notes = draft(old, [m for m in messages if m.strip()])
    edits = changes(old, new, notes)
    print(f"v{new}\n{notes}")
    if not args.apply:
        return
    if git("branch", "--show-current") != "release/v" + new or git("status", "--porcelain"):
        sys.exit(f"Use a clean release/v{new} branch")
    for path, content in edits.items():
        path.write_text(content, encoding="utf-8")
    for tool in ("sync_alias.py", "make_example.py", "refresh_self_assessment.py", "refresh_benchmark.py"):
        subprocess.run([sys.executable, "tools/" + tool], check=True)


if __name__ == "__main__":
    main()
