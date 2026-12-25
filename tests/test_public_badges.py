"""Local presentation policy for this repository's published assessment."""

import json
import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from unittest.mock import patch

from tools import public_badges

ROOT = Path(__file__).resolve().parents[1]


class PublicBadges(unittest.TestCase):
    def test_labels_match_public_reports(self):
        with patch.object(Path, "write_text") as write:
            public_badges.main()
            self.assertEqual(write.call_count, 2)
        for lang, word, readme in (("fr", "Niveau", "README.fr.md"), ("en", "Level", "README.md")):
            with self.subTest(lang=lang):
                folder = ROOT / "docs" / "self-assessment" / lang
                html = (folder / "report.html").read_text(encoding="utf-8")
                data = json.loads(html.split('id="data"', 1)[1].split(">", 1)[1].split("</script>", 1)[0])
                self.assertFalse(data["level"]["provisional"])
                level = data["level"]["achieved"]
                self.assertIs(type(level), int)
                self.assertIn(level, range(6))
                label = f"{word} {level}/5"
                svg = ET.parse(folder / "badge.svg").getroot()
                title = f"Atlas Agent Readiness: {label}"
                self.assertEqual(svg.get("aria-label"), title)
                self.assertEqual(svg.findtext("{*}title"), title)
                self.assertEqual([node.text for node in svg.findall(".//{*}text")], ["Atlas Agent Readiness", label])
                source = (ROOT / readme).read_text(encoding="utf-8")
                (alt,) = re.findall(f'docs/self-assessment/{lang}/badge.svg" alt="([^"]+)"', source)
                self.assertIn(label.lower(), alt.lower())
                self.assertNotRegex(alt, r"(?i)\bv\d")
                self.assertIn(f"/self-assessment/{lang}/report.html", source)

    def test_same_level_can_hide_different_verdicts(self):
        def page(lang, first, second):
            data = {
                "lang": lang,
                "repo": {"name": "agent-readiness", "commit": "same"},
                "skill_version": "1.0.0",
                "rubric": "same",
                "level": {"achieved": 4, "provisional": False},
                "totals": {"pass": 1, "partial": 1},
                "criteria": [
                    {"id": key, "status": status, "points": 2 if status == "pass" else 1}
                    for key, status in (("setup", first), ("build", second))
                ],
            }
            return '<script id="data" type="application/json">' + json.dumps(data) + "</script>"

        en = page("en", "pass", "partial")
        stale = page("fr", "partial", "pass")
        with patch.object(Path, "read_text", side_effect=[en, stale]), patch.object(Path, "write_text") as write:
            with self.assertRaisesRegex(ValueError, "matching assessments"):
                public_badges.main()
            write.assert_not_called()
