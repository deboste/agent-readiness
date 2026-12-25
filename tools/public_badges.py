"""Refresh only the project badges from reviewed, published HTML reports."""

import json
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    render = runpy.run_path(str(ROOT / "skills/atlas-agent-readiness/scripts/readiness.py"))["badge_svg"]
    badges = {}
    reference = None
    for lang, word in (("en", "Level"), ("fr", "Niveau")):
        folder = ROOT / "docs" / "self-assessment" / lang
        html = (folder / "report.html").read_text(encoding="utf-8")
        report = json.loads(html.split('id="data"', 1)[1].split(">", 1)[1].split("</script>", 1)[0])
        level = report["level"]["achieved"]
        if type(level) is not int or level not in range(6) or report["level"]["provisional"] is not False:
            raise ValueError("Only confirmed levels may use the short badge")
        verdicts = sorted((item["id"], item["status"], item["points"]) for item in report["criteria"])
        assessment = (report["repo"], report["rubric"], report["skill_version"], level, report["totals"], verdicts)
        if report["lang"] != lang or (reference is not None and assessment != reference):
            raise ValueError("Publish matching assessments in both languages")
        reference = assessment
        badges[folder / "badge.svg"] = render(f"{word} {level}/5")
    for path, svg in badges.items():
        path.write_text(svg, encoding="utf-8")


if __name__ == "__main__":
    main()
