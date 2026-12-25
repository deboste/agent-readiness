"""Keep both standalone distributions offline and shared exports aggregate-only."""

import ast
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKAGES = ("atlas-agent-readiness", "agent-readiness")
ALLOWED = {
    "components.py": {"re", "observations"},
    "delivery.py": set("datetime hashlib json observations re".split()),
    "observations.py": set("datetime hashlib json re".split()),
    "readiness.py": set(
        "argparse components datetime delivery hashlib json math observations os pathlib re shutil subprocess sys typing".split()
    ),
}


def violations(source, allowed):
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            names = [item.name for item in node.names]
        elif isinstance(node, ast.ImportFrom):
            names = ["." * node.level + (node.module or "")]
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "__import__":
            names = ["<dynamic>"]
        else:
            continue
        for name in names:
            if name not in allowed:
                yield (node.lineno, name)


class Distribution(unittest.TestCase):
    def test_forbidden_edges(self):
        code = "import json, socket as s\nfrom urllib.request import urlopen\nfrom . import local\n__import__('http')"
        self.assertEqual(
            list(violations(code, ALLOWED["readiness.py"])),
            [(1, "socket"), (2, "urllib.request"), (3, "."), (4, "<dynamic>")],
        )
        self.assertEqual(list(violations("import subprocess as sp", ALLOWED["observations.py"])), [(1, "subprocess")])

    def test_imports(self):
        for name in PACKAGES:
            skill = ROOT / "skills" / name
            self.assertEqual(
                {str(p.relative_to(skill)) for p in skill.rglob("*.py")}, {"scripts/" + f for f in ALLOWED}
            )
            for filename, allowed in ALLOWED.items():
                path = skill / "scripts" / filename
                self.assertEqual(list(violations(path.read_text(encoding="utf-8"), allowed)), [], str(path))

    def test_share_contains_only_public_aggregates(self):
        for name in PACKAGES:
            skill = ROOT / "skills" / name
            for lang in ("fr", "en"):
                with self.subTest(skill=name, lang=lang), tempfile.TemporaryDirectory() as tmp:
                    source = (ROOT / "docs/examples/acme" / lang / "report.html").read_text(encoding="utf-8")
                    payload = re.search(r'<script id="data" type="application/json">(.*?)</script>', source, re.S)
                    assert payload
                    data = json.loads(payload[1])
                    for key in ("d", "t", "tips", "guides", "report_kind"):
                        data.pop(key, None)
                    data["rubric"] = json.loads((skill / "criteria/model.json").read_text(encoding="utf-8"))["rubric"]
                    marker = "private-canary-8383"
                    data["repo"].update(
                        name=marker, path="/local/" + marker, remote="https://example.invalid/" + marker
                    )
                    data["criteria"][0].update(evidence=marker, rationale=marker)
                    data.update(assessor=marker, history=[{"source": marker}], previous={"revision": marker})
                    results = Path(tmp) / "results.json"
                    results.write_text(json.dumps(data), encoding="utf-8")
                    dest = Path(tmp) / "shared"
                    subprocess.run(
                        [
                            sys.executable,
                            "-I",
                            "-S",
                            "-B",
                            skill / "scripts/readiness.py",
                            "render",
                            "--results",
                            results,
                            "--out",
                            dest,
                            "--report",
                            "share",
                            "--lang",
                            lang,
                            "--include",
                            "level,checks,coverage",
                            "--formats",
                            "md,html,json,svg",
                        ],
                        cwd=tmp,
                        check=True,
                        stdout=subprocess.DEVNULL,
                    )
                    self.assertEqual(
                        {p.name for p in dest.iterdir()}, {"report.md", "report.html", "report.json", "badge.svg"}
                    )
                    for path in dest.iterdir():
                        self.assertNotIn(marker, path.read_text(encoding="utf-8"), path.name)
                    public = json.loads((dest / "report.json").read_text(encoding="utf-8"))
                    self.assertEqual(set(public), {"level", "checks", "coverage"})
                    self.assertEqual(public["level"]["achieved"], data["level"]["achieved"])
