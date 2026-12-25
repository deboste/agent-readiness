"""Refresh the reader from the already reviewed public data, without running an audit."""

import json
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "docs" / "self-assessment"
SKILL = ROOT / "skills" / "atlas-agent-readiness"


def refresh():
    engine = runpy.run_path(str(SKILL / "scripts" / "readiness.py"))
    outputs = {}
    for lang in ("en", "fr"):
        folder = REPORTS / lang
        page = (folder / "report.html").read_text(encoding="utf-8")
        raw = page.split('<script id="data" type="application/json">', 1)[1].split("</script>", 1)[0]
        data = json.loads(raw)
        if data["lang"] != lang or data["report_kind"] != "full" or data["repo"]["name"] != "agent-readiness":
            raise ValueError(f"Unexpected self-assessment in {folder}")
        for key in (
            "d",
            "t",
            "report_kind",
            "guides",
            "tips",
            "simulation",
            "questions",
            "warnings",
            "delivery_rows",
            "criterion_notes",
            "component_notes",
            "render_version",
        ):
            data.pop(key, None)
        engine["render_html"].__globals__["RUBRIC"] = data["rubric"]
        outputs[folder / "report.html"] = engine["render_html"](data, "full")
        outputs[folder / "report.md"] = engine["render_md"](data, "full")
    for path, text in outputs.items():
        path.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    refresh()
