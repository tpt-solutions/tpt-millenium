#!/usr/bin/env python3
"""
Documentation checks.

* Every relative link and image in README.md points to a file that exists (R2).
* The wording removed in 12.3 to 12.7 does not come back in the README or docs (R14).
"""

import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

LINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)\)")

# Phrases that were removed from the docs because the code does not support them.
BANNED = [
    r"all 7 ",  # 12.5: six problems are open
    r"plugin system",  # 12.6: registry with entry points replaces it
    r"Odlyzko",  # 12.3: direct mpmath.zeta evaluation is used
    r"Schönhage",
    r"parallel processing",  # 12.7
    r"distributed computing",  # 12.7
    r"10\^9\+",  # 12.5 unverified claim
    r"100% test coverage",  # 12.5 unverified claim
    r"100% automated",  # 12.5 unverified claim
    r"4/7",  # 12.5
    r"your-repo",  # R3 placeholder URL
    r"base_widget",  # 12.8 module is deleted
    r"BaseProblemWidget",  # 12.8
    r"requirements-dev",  # 12.11
    r"test_navler",  # 12.4
    r"export_to_latex",  # 12.4
    r"export_to_pdf",  # 12.4
]

DOC_FILES = [
    ROOT / "README.md",
    ROOT / "PROJECT_SUMMARY.md",
    ROOT / "USER_MANUAL.md",
    *sorted((ROOT / "docs").rglob("*.md")),
    *sorted(p for p in (ROOT / "docs").rglob("*.rst") if "_build" not in p.parts),
]


class TestReadmeLinks(unittest.TestCase):
    def test_relative_links_exist(self):
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        missing = []
        for target in LINK.findall(text):
            if target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            path = target.split("#", 1)[0]
            if path and not (ROOT / path).exists():
                missing.append(target)
        self.assertEqual(missing, [])


class TestDocClaims(unittest.TestCase):
    def test_removed_wording_is_absent(self):
        hits = []
        for path in DOC_FILES:
            if not path.exists():
                continue
            text = path.read_text(encoding="utf-8", errors="replace")
            for pattern in BANNED:
                for match in re.finditer(pattern, text):
                    line = text.count("\n", 0, match.start()) + 1
                    hits.append(f"{path.relative_to(ROOT)}:{line}: {pattern}")
        self.assertEqual(hits, [])


if __name__ == "__main__":
    unittest.main()
