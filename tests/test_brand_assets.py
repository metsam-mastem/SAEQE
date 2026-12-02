import unittest
from pathlib import Path
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]
ENTITIES = ("volt", "arc", "tempest", "echo")


class BrandAssetDraftTests(unittest.TestCase):
    def test_all_entity_icon_drafts_are_valid_accessible_svg(self):
        for entity in ENTITIES:
            with self.subTest(entity=entity):
                path = ROOT / "assets" / "brand" / "icons" / f"{entity}-icon-draft.svg"
                root = ET.parse(path).getroot()
                self.assertEqual(root.tag, "{http://www.w3.org/2000/svg}svg")
                self.assertTrue(root.attrib.get("viewBox"))
                self.assertTrue(root.find("{http://www.w3.org/2000/svg}title") is not None)
                self.assertTrue(root.find("{http://www.w3.org/2000/svg}desc") is not None)

    def test_motion_drafts_include_reduced_motion_fallback(self):
        for entity in ENTITIES:
            with self.subTest(entity=entity):
                path = ROOT / "assets" / "brand" / "motion" / f"{entity}-motion-draft.svg"
                source = path.read_text(encoding="utf-8")
                ET.parse(path)
                self.assertIn("prefers-reduced-motion:reduce", source)
                self.assertIn("animation:none", source)
                self.assertNotIn("<script", source)
                self.assertNotIn("<animate", source)


if __name__ == "__main__":
    unittest.main()
