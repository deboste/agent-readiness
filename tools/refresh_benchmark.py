"""Rebuild the dated study's shared reader and HTML pages without rescoring any repository."""

import json
import re
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "atlas-agent-readiness"
STUDY = ROOT / "docs" / "benchmark"
CATALOGUE = """D.model=atlasCatalogue.model;
D.guides=atlasCatalogue.guides;
D.t=Object.assign({},atlasCatalogue.t,__READER_COPY__);
D.criteria=D.criteria.map(c=>Object.assign({},atlasCatalogue.fields[c.id],c));
"""


def refresh():
    engine = runpy.run_path(str(SKILL / "scripts" / "readiness.py"))
    version = engine["VERSION"]
    source = (SKILL / "assets" / "report.html").read_text(encoding="utf-8")
    source = source.replace("__SKILL_URL__", engine["SKILL_URL"]).replace("__ATLAS_URL__", engine["ATLAS_URL"]["en"])
    (script,) = re.findall(r"<script>(.*?)</script>", source, re.S)
    marker = "var D=JSON.parse(document.getElementById('data').textContent);\n"
    if script.count(marker) != 1:
        raise ValueError("Check the reader's data loader before refreshing the study")
    # Keep the historical criteria and scores, but use current instructions for missing evidence.
    copy = json.dumps({"next_verify_note": engine["T"]["en"]["next_verify_note"]})
    loader = CATALOGUE.replace("__READER_COPY__", copy)
    script = script.replace(marker, marker + f"D.render_version={json.dumps(version)};\n" + loader)
    css = "\n".join(re.findall(r"<style>(.*?)</style>", source, re.S))
    attribution = json.loads((SKILL / "criteria/model.json").read_text(encoding="utf-8"))["source"]["en"]
    footer = engine["T"]["en"]["footer"].format(v=version, source=attribution)
    pages = {}
    for path in sorted((STUDY / "reports").glob("*/*/index.html")):
        page = path.read_text(encoding="utf-8")
        # Preserve the exact assessment, pinned sources and search metadata of the original study.
        head, opening, body = page.partition('<script id="data" type="application/json">')
        raw, closing, tail = body.partition("</script>")
        if (
            not opening
            or not closing
            or json.loads(raw)["repo"]["name"] != path.parent.relative_to(STUDY / "reports").as_posix()
        ):
            raise ValueError(f"Unexpected assessment in {path}")
        # Keep the original skill_version. Update only the reader fields without
        # reformatting the evidence or moving the pinned revision to a different line.
        data = json.loads(raw)
        old_footer = json.dumps(data["d"]["footer"], ensure_ascii=False)
        raw = raw.replace('"footer":' + old_footer, '"footer":' + json.dumps(footer, ensure_ascii=False), 1)
        raw = re.sub(r'"render_version":"[^"]+",', "", raw, count=1)
        raw = raw.replace('"skill_version":', f'"render_version":"{version}","skill_version":', 1)
        data["render_version"] = version
        data["d"]["footer"] = footer
        if json.loads(raw) != data:
            raise ValueError(f"Unexpected reader metadata in {path}")
        head, styles = re.subn(r'report\.css(?:\?v=[0-9.]+)?"', f'report.css?v={version}"', head)
        tail, scripts = re.subn(r'reader\.js(?:\?v=[0-9.]+)?"', f'reader.js?v={version}"', tail)
        if styles != 1 or scripts != 1:
            raise ValueError(f"Missing or duplicate reader assets in {path}")
        pages[path] = head + opening + raw + closing + tail
    if len(pages) != 50:
        raise ValueError("Expected all 50 benchmark reports")
    pages[STUDY / "reader.js"] = (
        f"// Reader from Atlas Agent Readiness {version}, with the shared catalogue loaded separately.\n" + script
    )
    pages[STUDY / "report.css"] = f"/* Atlas Agent Readiness {version} · assets/report.html */\n" + css
    for language in ("en", "fr"):
        index = STUDY / language / "index.html"
        page, count = re.subn(
            r"(Atlas Agent Readiness</a> · )[0-9.]+</footer>",
            lambda match: match[1] + version + "</footer>",
            index.read_text(encoding="utf-8"),
        )
        if count != 1:
            raise ValueError(f"Expected one footer in {index}")
        pages[index] = page
    for path, content in pages.items():
        path.write_text(content, encoding="utf-8")
    print(f"Refreshed {len(pages) - 4} benchmark reports with reader {version}")


if __name__ == "__main__":
    refresh()
