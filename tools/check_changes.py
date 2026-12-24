"""Check working files, including untracked sources, without installing Git hooks."""

import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

Fingerprint = tuple[str, str, str]


def git(*args: str) -> bytes:
    return subprocess.check_output(["git", *args])


def baseline_records(raw: bytes, files: list[str]) -> set[Fingerprint]:
    def unique_keys(pairs):
        data = dict(pairs)
        if len(data) != len(pairs):
            sys.exit("Only reviewed fingerprints are allowed: duplicate baseline key.")
        return data

    baseline = json.loads(raw, object_pairs_hook=unique_keys)
    if set(baseline) != {"results"} or not set(baseline["results"]).issubset(files):
        sys.exit("Only reviewed fingerprints of current files belong in .secrets.baseline.")
    reviewed = set()
    for path, records in baseline["results"].items():
        if not isinstance(records, list):
            sys.exit("Only reviewed fingerprints belong in .secrets.baseline.")
        for item in records:
            if (
                set(item) != {"hashed_secret", "type", "line_number", "is_verified"}
                or not re.fullmatch("[0-9a-f]{40}", item["hashed_secret"])
                or item["type"] not in {"Hex High Entropy String", "Secret Keyword"}
                or item["is_verified"] is not False
                or not isinstance(item["line_number"], int)
            ):
                sys.exit("Review the format and scope of .secrets.baseline.")
            reviewed.add((path, item["type"], item["hashed_secret"]))
    return reviewed


def scan_files(files: dict[str, str], reviewed: set[Fingerprint], cwd: Path) -> None:
    if not files:
        return
    scan = subprocess.run(
        ["detect-secrets-hook", "--no-verify", "--json", "--", *files], cwd=cwd, stdout=subprocess.PIPE
    )
    if scan.returncode == 0:
        return
    if scan.returncode != 1 or not scan.stdout:
        scan.check_returncode()
    results = json.loads(scan.stdout)["results"]
    new = False
    for key, items in results.items():
        path = files[key]
        for item in items:
            if (path, item["type"], item["hashed_secret"]) not in reviewed:
                print(f"{path}:{item['line_number']}: {item['type']}", file=sys.stderr)
                new = True
    if new:
        sys.exit("Possible secret. Inspect locally; do not paste the value into a report.")


def check_secrets(files: list[str], upstream: str) -> None:
    baseline = ".secrets.baseline"
    if baseline not in files:
        sys.exit("Missing .secrets.baseline")
    reviewed = baseline_records(Path(baseline).read_bytes(), files)
    scan_files({f: f for f in files if f != baseline}, reviewed, Path.cwd())

    # A clean final tree does not imply a clean push. Read raw blobs, never check out
    # earlier commits, run filters or materialize paths supplied by the repository.
    flags = ("--raw", "--no-abbrev", "--no-renames", "--no-ext-diff", "--no-textconv", "--diff-filter=AMT", "-z")
    history = git("log", "--format=", "-m", *flags, f"{upstream}..HEAD", "--")
    index = git("diff", "--cached", *flags, "--")
    fields = iter((history + index).split(b"\0")[:-1])
    seen = set()
    with tempfile.TemporaryDirectory() as tmp:
        pending = {}
        for entry in fields:
            name = os.fsdecode(next(fields))
            _, mode, _, oid, _ = entry.split()
            if mode not in (b"100644", b"100755"):
                sys.exit(f"Unsupported Git mode for {name}; inspect the change before sharing.")
            if (oid, name) in seen:
                continue
            seen.add((oid, name))
            content = git("cat-file", "blob", oid.decode("ascii"))
            if name in files and Path(name).read_bytes() == content:
                continue
            if name == baseline:
                baseline_records(content, files)
                continue
            key = f"{len(pending)}-{Path(name).name}"
            (Path(tmp) / key).write_bytes(content)
            pending[key] = name
        scan_files(pending, reviewed, Path(tmp))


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
    refs = git("for-each-ref", "--format=%(refname)", "refs/heads/main", "refs/remotes/origin/main").splitlines()
    if not refs:
        sys.exit("Fetch origin/main before checking the branch diff.")
    upstream = "refs/remotes/origin/main" if b"refs/remotes/origin/main" in refs else "refs/heads/main"
    if git("rev-parse", "--is-shallow-repository").strip() == b"true":
        sys.exit("Use a full clone to check the branch history.")
    base = git("merge-base", upstream, "HEAD").decode().strip()
    # Inspect the index before the partial-staging guard can mask a finding.
    check_secrets(files, upstream)
    staged = set(git("diff", "--cached", "--no-renames", "--name-only", "-z").split(b"\0"))
    if (staged & set(git("diff", "--no-renames", "--name-only", "-z").split(b"\0"))) - {b""}:
        sys.exit("Partially staged files: verify the exact snapshot in a clean worktree before sharing.")
    subprocess.run(["ruff", "check"], check=True)
    subprocess.run(["ty", "check", "--error-on-warning"], check=True)
    subprocess.run(["zizmor", "--offline", "--min-severity", "medium", ".github/workflows"], check=True)
    reader = Path("skills/atlas-agent-readiness/assets/report.html").read_bytes()
    scripts = re.findall(rb"<script>(.*?)</script>", reader, re.S)
    if not scripts:
        sys.exit("No inline JavaScript found in the report template.")
    for script in scripts:
        subprocess.run(["node", "--check"], input=script, check=True)
    subprocess.run(["git", "diff", "--check", "--no-ext-diff", "--no-textconv", base], check=True)
    existing = set(git("ls-tree", "-r", "--name-only", "-z", base).split(b"\0"))
    for path in files:
        if Path(path).suffix != ".py":
            continue
        check = ["ruff", "format", "--check", "--quiet"]
        # Treat the move to Atlas like a rename for range formatting. The old
        # path remains in the distribution and must match byte for byte.
        if path == "skills/atlas-agent-readiness/scripts/readiness.py":
            legacy = "skills/agent-readiness/scripts/readiness.py"
            if os.fsencode(legacy) in existing and Path(path).read_bytes() == Path(legacy).read_bytes():
                continue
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
