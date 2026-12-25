"""Offline action. Keep audit text out of runner commands, outputs and logs."""

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

CLI = Path(__file__).resolve().parents[1] / "skills/atlas-agent-readiness/scripts/readiness.py"


def invoke(*args, compare=False):
    # The workspace may be untrusted. Never relay stdout, tracebacks or error text.
    result = subprocess.run(
        [sys.executable, "-I", "-S", str(CLI), *args], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120
    )
    if result.returncode != 0 and not (compare and result.returncode in (3, 4)):
        raise ValueError
    return result.returncode


def stage(root, temp, key):
    name = os.environ[key]
    if not name or Path(name).is_absolute():
        raise ValueError
    path = root / name
    if path.resolve(strict=True) != path or not path.is_file() or path.stat().st_size > 32 * 1024**2:
        raise ValueError
    dest = temp / key
    payload = path.read_bytes()
    data = json.loads(payload)
    if data.get("schema") not in ("agent-readiness/findings@4", "agent-readiness/findings@5") or not data.get(
        "findings"
    ):
        raise ValueError
    dest.write_bytes(payload)
    return dest


def main():
    root = Path(os.environ["GITHUB_WORKSPACE"]).resolve()
    lang = os.environ["AUDIT_LANG"]
    if lang not in ("en", "fr"):
        raise ValueError
    with tempfile.TemporaryDirectory(dir=os.environ["RUNNER_TEMP"]) as directory:
        temp = Path(directory)
        config = temp / "empty.json"
        config.write_text("{}", encoding="utf-8")
        common = ["--config", config, "--repo", temp, "--no-history", "--lang", lang]
        extra = []
        if os.environ.get("AUDIT_BASELINE"):
            base = stage(root, temp, "AUDIT_BASELINE")
            invoke("score", "--findings", base, "--out", temp / "base", *common)
            extra = ["--previous", temp / "base/results.json", "--fail-on-regression"]
        current = stage(root, temp, "AUDIT_CURRENT")
        rc = invoke("score", "--findings", current, "--out", temp, *common, *extra, compare=bool(extra))
        result = temp / "results.json"
        data = json.loads(result.read_text(encoding="utf-8"))
        level = data["level"]
        value = "unknown" if level["state"] == "unknown" else str(int(level["achieved"]))
        regression = ("true" if rc else "false") if extra else "unchecked"
        if rc == 4:
            regression = "incomparable"
        output = Path(tempfile.mkdtemp(prefix="atlas-badge-", dir=os.environ["RUNNER_TEMP"])) / "share"
        invoke(
            "render",
            "--results",
            result,
            "--out",
            output,
            "--report",
            "share",
            "--include",
            "level",
            "--formats",
            "svg",
        )
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as stream:
            print(f"badge={output / 'badge.svg'}\nlevel={value}\nregressed={regression}", file=stream)
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as stream:
            label = value if value == "unknown" else value + "/5"
            if level["provisional"]:
                label += " (provisional)"
            print(f"### Atlas Agent Readiness\n\nAssessed level: {label}. Regression: {regression}.", file=stream)
        return rc


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, TypeError, KeyError, AttributeError, subprocess.SubprocessError):
        sys.exit("Check the audit files and their scope locally with readiness.py validate and score.")
