"""Local presentation policy for this repository's published assessment."""

import json
import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class PublicBadges(unittest.TestCase):
    def test_labels_match_public_reports(self):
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
