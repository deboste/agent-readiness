"""Optional contributor review. Local reads only. Never runs during installation."""

import argparse
import json
import subprocess
from pathlib import Path
from typing import Any, Iterable

SENSITIVE = (
    ".github/workflows/",
    ".github/actions/",
    ".github/CODEOWNERS",
    ".codex/",
    ".githooks/",
    ".claude-plugin/",
    ".secrets.baseline",
    "action.yml",
    "package.json",
    "tools/review.py",
    "tools/check_changes.py",
    "tools/conventions.py",
    "tools/prepare_release.py",
    "tools/build_release.py",
    "tools/sync_alias.py",
    "tests/test_boundaries.py",
)


def attention(paths: Iterable[str]) -> list[str]:
    """Surface control changes and runtime code, including deleted paths."""
    return sorted(
        name
        for name in paths
        if name.startswith(SENSITIVE)
        or (
            name.startswith("skills/")
            and any(part in name for part in ("/scripts/", "/criteria/", "/assets/", "/SKILL.md"))
        )
    )


def missions(rows: list[dict[str, Any]]) -> dict[str, int]:
    counts = dict(accepted=0, abandoned=0, open=0, handoffs=0, planned=0)
    seen = set()
    for row in rows:
        key = row["id"]
        status = row["status"]
        if (
            not isinstance(key, str)
            or not key.strip()
            or key in seen
            or status not in ("accepted", "abandoned", "open")
        ):
            raise ValueError("Expected distinct assignments and a known outcome")
        if not isinstance(row["evidence"], str) or not row["evidence"].strip():
            raise ValueError("Record a local reference for each assignment")
        seen.add(key)
        counts[status] += 1
        for field in ("handoffs", "planned"):
            if type(row[field]) is not bool:
                raise ValueError(f"{field} must be a boolean")
            counts[field] += int(row[field])
    return counts


def follow_up(report: dict[str, Any], decisions: dict[str, str]) -> list[str]:
    """Use the scorer's comparison. Never infer a change from two totals."""
    if report.get("comparison") or not report.get("previous"):
        raise ValueError("No comparable baseline. Check the scope, mandate and rubric.")
    drops = report["previous"]["regressed"]
    if not isinstance(drops, list) or any(not isinstance(item, str) for item in drops):
        raise ValueError("Invalid regression list")
    return [item for item in drops if not decisions.get(item, "").strip()]


def changes(base: str, head: str) -> list[str]:
    def git(*args: str) -> str:
        return subprocess.check_output(["git", *args], encoding="utf-8")

    def revision(ref: str) -> str:
        return git("rev-parse", "--verify", "--end-of-options", ref + "^{commit}").strip()

    data = git("diff", "--no-renames", "--name-only", "-z", revision(base), revision(head), "--")
    return [path for path in data.split("\0") if path]


def read(file: Path) -> Any:
    return json.loads(file.read_text(encoding="utf-8"))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--diff", nargs=2, metavar=("BASE", "HEAD"))
    parser.add_argument("--missions", type=Path)
    parser.add_argument("--assessment", type=Path)
    parser.add_argument("--decisions", type=Path)
    args = parser.parse_args()
    if args.decisions and not args.assessment:
        parser.error("--decisions needs --assessment")
    if not (args.diff or args.missions or args.assessment):
        parser.print_help()
        return
    try:
        if args.diff:
            paths = attention(changes(*args.diff))
            print("Review suggested" if paths else "Routine paths", *paths, sep="\n")
        if args.missions:
            print(json.dumps(missions(read(args.missions)), sort_keys=True))
        if args.assessment:
            pending = follow_up(read(args.assessment), read(args.decisions) if args.decisions else {})
            print("Regressions awaiting a decision:", ", ".join(pending) or "none")
    except (ValueError, KeyError, TypeError, OSError, subprocess.CalledProcessError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
