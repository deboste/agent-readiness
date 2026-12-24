#!/usr/bin/env python3
"""Check contribution metadata without running code from commit messages or PR text."""

import json
import os
import re
import subprocess
import sys
from pathlib import Path

TYPES = "build|chore|ci|docs|feat|fix|perf|refactor|revert|style|test"
SLUG = r"[a-z0-9]+(?:-[a-z0-9]+)*"
BRANCH = rf"(?:(?:{TYPES}|feature|bugfix|hotfix|release)/{SLUG}|release/v?[0-9]+(?:[.][0-9]+){{2}})"
HEADER = rf"({TYPES})(\({SLUG}\))?!?: [^\s\x00-\x1f][^\r\n]*"
SECTIONS = ("Change", "Evidence", "Risk", "Agent")
GUIDE = "See CONTRIBUTING.md#contribution-rules."


def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], encoding="utf-8", errors="replace")


def check_branch(branch: str) -> list[str]:
    if re.fullmatch(BRANCH, branch):
        return []
    return ["Branch: use type/lowercase-slug, e.g. fix/report-links."]


def check_header(title: str, where: str) -> list[str]:
    if title == title.strip() and re.fullmatch(HEADER, title):
        return []
    return [f"{where}: use type(scope): summary or type: summary, e.g. fix(report): restore links."]


def check_body(body: str) -> list[str]:
    visible = re.sub(r"<!--.*?(?:-->|\Z)", "", body, flags=re.S)
    parts = re.split(r"^##[ \t]+(.+?)[ \t]*\r?$", visible, flags=re.M)
    sections = dict(zip(parts[1::2], parts[2::2]))
    return [
        f"PR body: complete '## {section}' from .github/pull_request_template.md."
        for section in SECTIONS
        if not re.search(r"\w", sections.get(section, ""), flags=re.UNICODE)
        or sections[section].strip().lower() in ("todo", "tbd", "n/a", "xxx")
    ]


def check_history(base: str, head: str) -> list[str]:
    if git("rev-parse", "--is-shallow-repository").strip() == "true":
        return ["Use a full clone to verify all commits."]
    records = git("log", "--format=%H%x00%B", "-z", f"{base}..{head}", "--").split("\0")
    errors = []
    for sha, message in zip(records[::2], records[1::2]):
        errors.extend(check_header(message.partition("\n")[0], f"Commit {sha[:12]}"))
    return errors


def check_pr(pr: dict) -> list[str]:
    return (
        check_branch(pr["head"]["ref"])
        + check_header(pr["title"], "PR title")
        + check_body(pr.get("body") or "")
        + check_history(pr["base"]["sha"], pr["head"]["sha"])
    )


def upstream() -> str:
    remote = "refs/remotes/origin/main"
    return remote if git("for-each-ref", "--format=%(refname)", remote).strip() == remote else "refs/heads/main"


def check_push(lines) -> list[str]:
    errors = []
    for line in lines:
        _, sha, destination, _ = line.split()
        if not destination.startswith("refs/heads/") or not sha.strip("0"):
            continue  # Tags and branch deletions are outside this policy.
        errors.extend(check_branch(destination.removeprefix("refs/heads/")))
        errors.extend(check_history(upstream(), sha))
    return errors


def run(mode: str) -> list[str]:
    if mode == "pr":
        event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text(encoding="utf-8"))
        return check_pr(event["pull_request"])
    if mode == "pre-push":
        return check_push(sys.stdin)
    if mode == "commit-msg":
        message = Path(sys.argv[1]).read_text(encoding="utf-8")
        errors = check_header(message.partition("\n")[0], "Commit")
        # Git detaches HEAD during a rebase. The push check validates the destination.
        branch = git("branch", "--show-current").strip()
        return errors + (check_branch(branch) if branch else [])
    if mode == "branch":
        return check_branch(git("branch", "--show-current").strip()) + check_history(upstream(), "HEAD")
    raise SystemExit("Usage: python3 tools/conventions.py branch|pr|install")


def install() -> None:
    # Keep hooks in Git's private directory. Switching branches must not change executable hooks.
    if subprocess.run(["git", "config", "--get", "core.hooksPath"], stdout=subprocess.DEVNULL).returncode != 1:
        raise SystemExit("Custom core.hooksPath detected. Keep your existing hooks and use npm run conventions.")
    directory = Path(git("rev-parse", "--git-path", "hooks").strip())
    directory.mkdir(exist_ok=True)
    hooks = [directory / name for name in ("commit-msg", "pre-push")]
    source = Path(__file__).read_bytes()
    for hook in hooks:
        if hook.is_symlink() or (hook.exists() and hook.read_bytes().splitlines()[:2] != source.splitlines()[:2]):
            raise SystemExit(f"Existing hook left intact: {hook}")
    for hook in hooks:
        hook.write_bytes(source)
        hook.chmod(0o755)
        print(f"Installed {hook}")


if __name__ == "__main__":
    command = Path(sys.argv[0]).name
    if command == "conventions.py":
        command = sys.argv[1] if len(sys.argv) == 2 else ""
    if command == "install":
        install()
    else:
        problems = run(command)
        if problems:
            sys.exit("\n".join([*problems, GUIDE]))
