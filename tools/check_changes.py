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
    scan = subprocess.run(["detect-secrets-hook", "--no-verify", "--json", "--", *files], stdout=subprocess.PIPE)
    if scan.returncode == 0:
        return
    if scan.returncode != 1 or not scan.stdout:
        scan.check_returncode()
    found = SecretsCollection.load_from_baseline(json.loads(scan.stdout))
    reviewed = SecretsCollection.load_from_baseline(json.loads(Path(".secrets.baseline").read_text(encoding="utf-8")))
    new = found - reviewed
    if new:
        for path, issue in new:
            print(f"{path}:{issue.line_number}: {issue.type}", file=sys.stderr)
        sys.exit("Possible secret. Inspect locally; do not paste the value into a report.")


def main() -> None:
    files = [
        os.fsdecode(name)
        for name in git("ls-files", "-z", "--cached", "--others", "--exclude-standard").split(b"\0")
        if name and not os.path.islink(name) and os.path.isfile(name)
    ]
    if not files:
        sys.exit("No files found. Run from the repository root.")
    staged = set(git("diff", "--cached", "--name-only", "-z").split(b"\0"))
    if (staged & set(git("diff", "--name-only", "-z").split(b"\0"))) - {b""}:
        sys.exit("Partially staged files: verify the exact snapshot in a clean worktree before sharing.")
    check_secrets([name for name in files if name != ".secrets.baseline"])
    subprocess.run(["ruff", "check"], check=True)
    subprocess.run(["ty", "check", "--error-on-warning"], check=True)
    subprocess.run(["zizmor", "--offline", "--min-severity", "medium", ".github/workflows"], check=True)
    base = git("merge-base", "main", "HEAD").decode().strip()
    subprocess.run(["git", "diff", "--check", base], check=True)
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
