"""Refresh only the project badges from reviewed, published HTML reports."""

import json
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    render = runpy.run_path(str(ROOT / "skills/atlas-agent-readiness/scripts/readiness.py"))["badge_svg"]
    badges = {}
    for lang, word in (("en", "Level"), ("fr", "Niveau")):
        folder = ROOT / "docs" / "self-assessment" / lang
        html = (folder / "report.html").read_text(encoding="utf-8")
        report = json.loads(html.split('id="data"', 1)[1].split(">", 1)[1].split("</script>", 1)[0])
        level = report["level"]["achieved"]
        if type(level) is not int or level not in range(6) or report["level"]["provisional"] is not False:
            raise ValueError("Only confirmed levels may use the short badge")
        badges[folder / "badge.svg"] = (report["repo"]["commit"], report["rubric"], level, render(f"{word} {level}/5"))
    if len({value[:3] for value in badges.values()}) != 1:
        raise ValueError("Publish matching assessments in both languages")
    for path, (_, _, _, svg) in badges.items():
        path.write_text(svg, encoding="utf-8")


if __name__ == "__main__":
    main()
