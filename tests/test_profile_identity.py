"""Regression checks for the professional profile identity."""
from pathlib import Path
from urllib.parse import unquote, urlsplit
import unicodedata
import unittest
import os
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]


class ProfileIdentityTests(unittest.TestCase):
    def test_bilingual_identity_and_governance(self):
        en = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertEqual(en, (ROOT / "README.en.md").read_text(encoding="utf-8"))
        pt = (ROOT / "README.pt-BR.md").read_text(encoding="utf-8")
        for body, heading in ((en, "## About me"), (pt, "## Sobre mim")):
            self.assertIn(heading, body)
            self.assertIn("Gustavo Oliveira", body)
            for path in ("MANIFESTO.md", "docs/CAREER.md", "docs/CASE_STUDIES.md"):
                self.assertIn(path, body)
                self.assertTrue((ROOT / path).is_file())
        self.assertIn("self-taught developer from Brazil", en)
        self.assertIn("desenvolvedor autodidata, do Brasil", pt)

    def test_recruiter_first_navigation(self):
        for filename, featured in (
            ("README.md", "## Featured projects"),
            ("README.pt-BR.md", "## Projetos em destaque"),
        ):
            body = (ROOT / filename).read_text(encoding="utf-8")
            self.assertIn(featured, body)
            self.assertEqual(len(re.findall(r'src="assets/projects/[^"]+\.svg"', body)), 4)
            self.assertEqual(body.count('width="420"'), 4)
            self.assertLess(len(body.split()), 450)
            self.assertEqual(body.count("<details>"), body.count("</details>"))

    def test_landing_local_navigation(self):
        for filename in ("README.md", "README.en.md", "README.pt-BR.md"):
            body = (ROOT / filename).read_text(encoding="utf-8")
            for href in re.findall(r"\]\(([^)\s]+)\)", body):
                parsed = urlsplit(href)
                if parsed.scheme or parsed.netloc:
                    continue
                target = ROOT / unquote(parsed.path) if parsed.path else ROOT / filename
                self.assertTrue(target.is_file(), f"Missing landing link: {href}")
                if parsed.fragment:
                    headings = re.findall(r"^#{1,6}\s+(.+)$", target.read_text(encoding="utf-8"), re.M)
                    slugs = {
                        re.sub(r"[^\w\- ]", "", unicodedata.normalize("NFC", h).casefold()).replace(" ", "-")
                        for h in headings
                    }
                    self.assertIn(unquote(parsed.fragment), slugs, f"Missing heading: {href}")

    def test_public_biography_privacy(self):
        # Owner-approved generic biography. Never commit a list of private terms.
        en = (ROOT / "README.md").read_text(encoding="utf-8")
        pt = (ROOT / "README.pt-BR.md").read_text(encoding="utf-8")
        self.assertIn("a technical background in industrial maintenance and electronics", en)
        self.assertIn("experiência em manutenção industrial e eletroeletrônica", pt)
        terms = [t.strip().casefold() for t in os.environ.get("PROFILE_RESTRICTED_TERMS", "").split(",") if t.strip()]
        if terms:
            for path in [*ROOT.glob("*.md"), *(ROOT / "docs").rglob("*.md"), *(ROOT / "assets").rglob("*.svg"), *(ROOT / "docs").rglob("*.html"), *(ROOT / "docs").rglob("*.json")]:
                content = path.read_text(encoding="utf-8").casefold()
                self.assertFalse(any(term in content for term in terms), f"Restricted public content: {path.name}")

    def test_project_card_visual_contract(self):
        ns = "{http://www.w3.org/2000/svg}"
        cards = list((ROOT / "assets" / "projects").glob("*.svg"))
        self.assertGreaterEqual(len(cards), 9)
        dynamic = {"chad-recomp", "cdos-nintendods-recomp", "ccod-xbox-recomp",
                   "csotn-saturn-recomp", "starlight-bi", "spec-to-proof"}
        for path in cards:
            root = ET.parse(path).getroot()
            self.assertEqual(root.get("viewBox"), "0 0 440 160", path.name)
            self.assertTrue(root.find(ns + "title").text)
            self.assertTrue(root.find(ns + "desc").text)
            self.assertIn("prefers-color-scheme:light", root.find(ns + "style").text)
            ids = {node.get("id"): node for node in root.iter() if node.get("id")}
            if path.stem in dynamic:
                self.assertTrue(ids["stars"].text.isdecimal())
                self.assertTrue(ids["forks"].text.isdecimal())
            for node in root.iter():
                self.assertNotIn(node.tag.rsplit("}", 1)[-1], ("script", "foreignObject", "image", "a"))
                self.assertFalse(any(k.lower().startswith("on") or k.endswith("href") for k in node.attrib))

    def test_proposed_lab_is_not_claimed_as_complete(self):
        career = (ROOT / "docs/CAREER.md").read_text(encoding="utf-8")
        self.assertIn("AutoAudit Lab** (proposed, not implemented)", career)


if __name__ == "__main__":
    unittest.main()
