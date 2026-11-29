"""Regression checks for the public NAVI-OS profile surface."""
from pathlib import Path
import re
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]

class CommandCenterTests(unittest.TestCase):
    def test_language_parity_and_navigation(self):
        en = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertEqual(en, (ROOT / "README.en.md").read_text(encoding="utf-8"))
        for file, locale in (("README.md", "en"), ("README.pt-BR.md", "pt-BR")):
            body = (ROOT / file).read_text(encoding="utf-8")
            for item in ("NAVI-OS / Command Center", "#navi-os--command-center", "docs/ARCHITECTURE.md", "docs/ROADMAP.md", "docs/HANDOFF.md", "assets/universe.", "assets/banner.svg", "docs/NEF.md", "docs/UNIVERSAL_AGENT_INTERFACE.md"):
                self.assertIn(item, body)
            for path in re.findall(r'(?:src|srcset)="(assets/navi-command\.[^"]+)"', body):
                self.assertTrue((ROOT / path).is_file(), path)
            self.assertIn(f"assets/navi-command.{locale}.light.svg", body)
            self.assertIn(f"assets/navi-command.{locale}.svg", body)
    def test_engineering_first_showcase(self):
        from scripts.showcase import load
        expected = list(load())
        game_cards = ["cdos-nintendods-recomp", "ccod-xbox-recomp", "csotn-saturn-recomp"]
        engineering = [slug for slug in expected if slug not in game_cards]
        for name, heading, community_heading in (("README.md", "## Featured projects", "## Gaming community"), ("README.pt-BR.md", "## Projetos em destaque", "## Comunidade de jogos")):
            body = (ROOT / name).read_text(encoding="utf-8")
            showcase = body.split(heading, 1)[1].split("<details>", 1)[0]
            self.assertEqual(re.findall(r'assets/projects/([a-z0-9-]+)\.svg', showcase), engineering)
            community = body.split(community_heading, 1)[1].split('## NAVI-OS / Command Center', 1)[0]
            self.assertEqual(re.findall(r'assets/projects/([a-z0-9-]+)\.svg', community), game_cards)
            self.assertTrue(set(expected) <= set(engineering + game_cards))
            self.assertIn('docs/PROJECT_INTELLIGENCE.md', body)
            self.assertIn("fork", showcase)
            for slug in sorted(set(expected + game_cards)):
                ET.parse(ROOT / "assets" / "projects" / (slug + ".svg"))
            self.assertIn("cdos-nintendods-recomp", body.split("<details>", 1)[1])
            self.assertIn("csotn-saturn-recomp", body.split("<details>", 1)[1])

    def test_safe_static_artwork(self):
        ns = "{http://www.w3.org/2000/svg}"
        for locale in ("en", "pt-BR"):
            for theme in ("", ".light"):
                root = ET.parse(ROOT / "assets" / f"navi-command.{locale}{theme}.svg").getroot()
                self.assertEqual(root.tag, ns + "svg")
                self.assertTrue(root.find(ns + "title").text)
                self.assertTrue(root.find(ns + "desc").text)
                for element in root.iter():
                    self.assertNotIn(element.tag.rsplit("}", 1)[-1], ("script", "foreignObject", "image", "a"))
                    self.assertFalse(any(key.lower().startswith("on") or key.endswith("href") for key in element.attrib))
                text = " ".join(root.itertext())
                for name in ("NAVI CORE", "NEF", "AGENT INTERFACE", "NAVI GRAPHIFY", "HOMEPAGE", "NAVI ABYSS"):
                    self.assertIn(name, text)
    def test_technology_registry(self):
        ns = "{http://www.w3.org/2000/svg}"
        terms = ("JSON Schema", "RecompLauncher SDK", "A2UI", "JSON Render", "AG-UI",
                 "React Flow", "ECharts", "Monaco Editor", "Feature Assurance")
        for locale, readme in (("en", "README.md"), ("pt-BR", "README.pt-BR.md")):
            body = (ROOT / readme).read_text(encoding="utf-8")
            self.assertIn("docs/TECHNOLOGY_REGISTRY.md", body)
            for theme in ("", ".light"):
                svg = ET.parse(ROOT / "assets" / f"stack.{locale}{theme}.svg").getroot()
                self.assertEqual(svg.tag, ns + "svg")
                self.assertTrue(svg.find(ns + "title").text)
                content = " ".join(svg.itertext())
                for term in terms:
                    self.assertIn(term, content)
                    self.assertIn(term, body)
                self.assertIn("research candidates" if locale == "en" else "candidatos em pesquisa", content)
                width, height = map(float, svg.get("viewBox").split()[2:])
                for element in svg.iter():
                    self.assertNotIn(element.tag.rsplit("}", 1)[-1], ("script", "foreignObject", "image", "a"))
                    self.assertFalse(any(key.lower().startswith("on") or key.endswith("href") for key in element.attrib))
                    if element.tag == ns + "rect":
                        self.assertLessEqual(float(element.get("x", 0)) + float(element.get("width", 0)), width)
                        self.assertLessEqual(float(element.get("y", 0)) + float(element.get("height", 0)), height)
        self.assertTrue((ROOT / "docs/TECHNOLOGY_REGISTRY.md").is_file())

    def test_reference_docs(self):
        for name in ("ARCHITECTURE.md", "ROADMAP.md", "HANDOFF.md"):
            self.assertTrue((ROOT / "docs" / name).is_file())

if __name__ == "__main__":
    unittest.main()
