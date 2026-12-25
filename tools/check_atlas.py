"""Compare a local Atlas SDLC checkout with the packaged rubric, without network access."""

import argparse
import json
from pathlib import Path


CRITERIA = Path(__file__).resolve().parents[1] / "skills" / "atlas-agent-readiness" / "criteria"


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", type=Path, help="Atlas SDLC source directory")
    site = parser.parse_args().site
    model = load(CRITERIA / "model.json")
    criteria = load(CRITERIA / "atlas.json")["criteria"]
    for lang in ("en", "fr"):
        data = load(site / "data" / ("fondations.%s.json" % lang))
        if "atlas-v%s" % data["diag"]["version"] != model["rubric"]:
            raise SystemExit("Rubric version mismatch: " + lang)
        questions = [(p["id"], q) for p in data["pillars"] for q in p["q"]]
        if len(questions) != len(criteria):
            raise SystemExit("Criterion count mismatch: " + lang)
        for (pillar, q), c in zip(questions, criteria):
            if q.get("coverage") != c.get("coverage") or (c["scope"] == "app") != bool(c.get("coverage")):
                raise SystemExit("Evidence coverage mismatch: " + c["id"])
            if q.get("blockOnFail") != c.get("block_on_fail"):
                raise SystemExit("Blocking rule mismatch: " + c["id"])
            if q.get("weight", 1) != c.get("weight", 1):
                raise SystemExit("Weight mismatch: " + c["id"])
            expected = (c["id"], c["pillar"], c["level"], c.get("minimum"), c["question"][lang])
            if (q["id"], pillar, q["lv"], q.get("min"), q["t"]) != expected:
                raise SystemExit("Check %s: %s" % (lang, c["id"]))
        levels = [(v["n"], v["name"], v["can"]) for v in data["ladder"]["levels"]]
        if levels != [(v["level"], v["name"][lang], v["summary"][lang]) for v in model["levels"]]:
            raise SystemExit("Level mismatch: " + lang)
        print("%s: %d criteria, %d levels match" % (lang, len(criteria), len(levels)))


if __name__ == "__main__":
    main()
