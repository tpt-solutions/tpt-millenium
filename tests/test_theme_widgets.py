#!/usr/bin/env python3
"""
Theme tests for problem widgets (12.10).

* No problem module sets a hard-coded colour in a stylesheet.
* Each problem's description box renders a different colour in light and dark
  themes, so switching theme updates every problem widget.
"""

import os
import re
import sys
import tempfile
import unittest
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from PyQt6.QtWidgets import QApplication, QLabel  # noqa: E402

from problems.registry import get_problem_specs  # noqa: E402
from utils.theme_manager import ThemeManager  # noqa: E402

_app = QApplication.instance() or QApplication([])

COLOUR_IN_STYLE = re.compile(r"setStyleSheet\(.*(#[0-9a-fA-F]{3,6}\b|\bcolor\s*:)")


class TestNoHardCodedColours(unittest.TestCase):
    def test_problem_modules_have_no_inline_colours(self):
        offenders = []
        for path in sorted((ROOT / "problems").glob("*.py")):
            for number, line in enumerate(
                path.read_text(encoding="utf-8").splitlines(), 1
            ):
                if COLOUR_IN_STYLE.search(line):
                    offenders.append(f"{path.name}:{number}: {line.strip()}")
        self.assertEqual(offenders, [])


class TestThemeSwitchUpdatesProblems(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._tmp = tempfile.TemporaryDirectory()
        cls.manager = ThemeManager(themes_dir=cls._tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls._tmp.cleanup()

    def _pixel(self, widget, theme_key, target=None):
        """Render ``target`` (default: the widget) under a theme and return the top-left pixel colour."""
        widget.setStyleSheet(self.manager.get_theme_stylesheet(theme_key))
        widget.resize(900, 1000)
        widget.show()
        for _ in range(3):
            _app.processEvents()
        surface = target if target is not None else widget
        colour = surface.grab().toImage().pixelColor(4, 4)
        widget.hide()
        return colour.name()

    def test_every_problem_widget_follows_theme(self):
        for spec in get_problem_specs(include_entry_points=False):
            with self.subTest(problem=spec.key):
                widget = spec.load_widget_class()()
                light = self._pixel(widget, "light")
                dark = self._pixel(widget, "dark")
                self.assertNotEqual(
                    light, dark, f"{spec.key}: widget colour did not change with theme"
                )

                description = widget.findChild(QLabel, "problemDescription")
                if description is not None:
                    light_box = self._pixel(widget, "light", description)
                    dark_box = self._pixel(widget, "dark", description)
                    self.assertNotEqual(
                        light_box,
                        dark_box,
                        f"{spec.key}: description box did not change",
                    )
                widget.deleteLater()


if __name__ == "__main__":
    unittest.main()
