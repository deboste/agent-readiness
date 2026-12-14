"""Check working files, including untracked sources, without installing Git hooks."""

import json
import os
import re
import subprocess
import sys
from pathlib import Path

from detect_secrets.core.secrets_collection import SecretsCollection


def git(*args: str) -> bytes:
    return subprocess.check_output(["git", *args])


def check_secrets(files: list[str]) -> None:
    baseline = json.loads(Path(".secrets.baseline").read_text(encoding="utf-8"))
    if set(baseline) != {"results"} or not set(baseline["results"]).issubset(files):
        sys.exit("Only reviewed fingerprints of current files belong in .secrets.baseline.")
    for records in baseline["results"].values():
        for item in records:
            if (
                set(item) != {"hashed_secret", "type", "line_number", "is_verified"}
                or not re.fullmatch("[0-9a-f]{40}", item["hashed_secret"])
                or item["type"] not in {"Hex High Entropy String", "Secret Keyword"}
                or item["is_verified"] is not False
                or not isinstance(item["line_number"], int)
            ):
                sys.exit("Review the format and scope of .secrets.baseline.")
    scan = subprocess.run(["detect-secrets-hook", "--no-verify", "--json", "--", *files], stdout=subprocess.PIPE)
    if scan.returncode == 0:
        return
    if scan.returncode != 1 or not scan.stdout:
        scan.check_returncode()
    found = SecretsCollection.load_from_baseline(json.loads(scan.stdout))
    reviewed = SecretsCollection.load_from_baseline(baseline)
    new = found - reviewed
    if new:
        for path, issue in new:
            print(f"{path}:{issue.line_number}: {issue.type}", file=sys.stderr)
        sys.exit("Possible secret. Inspect locally; do not paste the value into a report.")


def main() -> None:
    files = []
    for name in git("ls-files", "-z", "--cached", "--others", "--exclude-standard").split(b"\0"):
        if not name:
            continue
        path = Path(os.fsdecode(name))
        if path.resolve() != path.absolute():
            sys.exit(f"Cannot check a symlink: {path}")
        if path.is_file():
            files.append(str(path))
    if not files:
        sys.exit("No files found. Run from the repository root.")
    staged = set(git("diff", "--cached", "--no-renames", "--name-only", "-z").split(b"\0"))
    if (staged & set(git("diff", "--no-renames", "--name-only", "-z").split(b"\0"))) - {b""}:
        sys.exit("Partially staged files: verify the exact snapshot in a clean worktree before sharing.")
    check_secrets([name for name in files if name != ".secrets.baseline"])
    subprocess.run(["ruff", "check"], check=True)
    subprocess.run(["ty", "check", "--error-on-warning"], check=True)
    subprocess.run(["zizmor", "--offline", "--min-severity", "medium", ".github/workflows"], check=True)
    reader = Path("skills/agent-readiness/assets/report.html").read_bytes()
    scripts = re.findall(rb"<script>(.*?)</script>", reader, re.S)
    if not scripts:
        sys.exit("No inline JavaScript found in the report template.")
    for script in scripts:
        subprocess.run(["node", "--check"], input=script, check=True)
    refs = git("for-each-ref", "--format=%(refname)", "refs/heads/main", "refs/remotes/origin/main").splitlines()
    if not refs:
        sys.exit("Fetch origin/main before checking the branch diff.")
    base = git("merge-base", refs[-1].decode(), "HEAD").decode().strip()
    subprocess.run(["git", "diff", "--check", "--no-ext-diff", "--no-textconv", base], check=True)
    existing = set(git("ls-tree", "-r", "--name-only", "-z", base).split(b"\0"))
    for path in files:
        if Path(path).suffix != ".py":
            continue
        check = ["ruff", "format", "--check", "--quiet"]
        if os.fsencode(path) not in existing:
            subprocess.run([*check, "--", path], check=True)
            continue
        diff = git("diff", "--no-ext-diff", "--no-textconv", "-U0", base, "--", path)
        for line, count in re.findall(rb"^@@ -[0-9,]+ \+(\d+)(?:,(\d+))? @@", diff, re.M):
            if count != b"0":
                span = f"{int(line)}-{int(line) + int(count or b'1')}"
                subprocess.run([*check, "--range", span, "--", path], check=True)


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as error:
        print("Failed:", *error.cmd[:8], file=sys.stderr)
        sys.exit(error.returncode)
