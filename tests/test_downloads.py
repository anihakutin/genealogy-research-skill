"""Regression coverage for the portable, no-code guide."""
from collections import Counter
from pathlib import Path
import re
import subprocess
import sys
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / "downloads/genealogy-research-guide.md"
ZIP = ROOT / "downloads/genealogy-research-plugin.zip"

class DownloadTests(unittest.TestCase):
    def test_guide_navigation(self):
        guide = GUIDE.read_text()
        ids = Counter(re.findall(r'<a id="([^"]+)"></a>', guide))
        self.assertTrue(ids)
        self.assertTrue(all(count == 1 for count in ids.values()))
        targets = re.findall(r"\]\((#[^\s)]+)\)", guide)
        self.assertTrue(targets)
        for target in targets:
            self.assertEqual(ids[target[1:]], 1, target)
        for ref in (ROOT / "genealogy-research/references").glob("*.md"):
            self.assertIn(f"](#ref-{ref.stem})", guide)
        self.assertNotRegex(guide, r"\]\((?:\.\./|references/|[\w-]+\.md(?:#|\)))")
        self.assertIn("](#ref-resource-catalog--3-immigration-citizenship-and-united-states-records)", guide)
        self.assertIn("https://github.com/anihakutin/genealogy-research-skill/blob/main/genealogy-research/scripts/press_search.py", guide)

    def test_plugin_preserves_original_paths_and_bytes(self):
        prefix = "genealogy-research/skills/genealogy-research/"
        with ZipFile(ZIP) as archive:
            self.assertIsNone(archive.testzip())
            for path in (ROOT / "genealogy-research").rglob("*"):
                if path.is_file() and "__pycache__" not in path.parts:
                    relative = path.relative_to(ROOT / "genealogy-research").as_posix()
                    self.assertEqual(archive.read(prefix + relative), path.read_bytes(), relative)
            self.assertEqual(archive.read("genealogy-research/plugin.json"), (ROOT / "plugin/plugin.json").read_bytes())

    def test_reproducible_build(self):
        before = (GUIDE.read_bytes(), ZIP.read_bytes())
        subprocess.run([sys.executable, str(ROOT / "scripts/build_downloads.py")], cwd=ROOT, check=True, capture_output=True)
        self.assertEqual(before, (GUIDE.read_bytes(), ZIP.read_bytes()))
