#!/usr/bin/env python3
"""
Field tests for exports and saved sessions (12.15 / 9.3).

Every export format (JSON, CSV, PDF, LaTeX) must contain the input parameters,
a timestamp, the software version and the precision setting. Every saved
session must contain the same fields.
"""

import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pandas as pd  # noqa: E402

from utils.result_exporter import ResultExporter  # noqa: E402
from utils.session_manager import SessionManager  # noqa: E402
from version import __version__  # noqa: E402

TIMESTAMP = "2026-01-02 03:04:05"
RESULTS = {
    "problem": "Test Problem",
    "parameters": {"start_height": 1000, "num_zeros": 5, "precision": 42},
    "results_text": "Verified zeros: 5\nAll on critical line: yes",
    "timestamp": TIMESTAMP,
}
PARAM_NAMES = ["start_height", "num_zeros", "precision"]


class TestExportFields(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._tmp = tempfile.TemporaryDirectory()
        cls._cwd = os.getcwd()
        os.chdir(cls._tmp.name)
        exporter = ResultExporter()
        assert exporter.export_results(RESULTS, "FieldTest"), "export failed"
        cls.files = {p.suffix: p for p in Path("exports").iterdir()}

    @classmethod
    def tearDownClass(cls):
        os.chdir(cls._cwd)
        cls._tmp.cleanup()

    def test_all_four_formats_written(self):
        for suffix in (".json", ".csv", ".pdf", ".tex"):
            self.assertIn(suffix, self.files)

    def test_json_fields(self):
        data = json.loads(self.files[".json"].read_text(encoding="utf-8"))
        meta = data["metadata"]
        self.assertEqual(meta["timestamp"], TIMESTAMP)
        self.assertEqual(meta["software_version"], __version__)
        self.assertEqual(meta["precision"], 42)
        self.assertEqual(sorted(data["parameters"]), sorted(PARAM_NAMES))
        self.assertEqual(data["parameters"]["num_zeros"], 5)

    def test_csv_fields(self):
        df = pd.read_csv(self.files[".csv"])
        for column in (
            "parameter",
            "value",
            "problem",
            "timestamp",
            "software_version",
            "precision",
        ):
            self.assertIn(column, df.columns)
        params = set(df.loc[df["parameter"].isin(PARAM_NAMES), "parameter"])
        self.assertEqual(params, set(PARAM_NAMES))
        self.assertTrue((df["timestamp"] == TIMESTAMP).all())
        self.assertTrue((df["software_version"].astype(str) == __version__).all())
        self.assertTrue((df["precision"].astype(str) == "42").all())

    def test_pdf_fields(self):
        raw = self.files[".pdf"].read_bytes()
        self.assertTrue(raw.startswith(b"%PDF"))
        # Text in reportlab output is uncompressed by default, so the strings are visible.
        for needle in (
            TIMESTAMP.encode(),
            __version__.encode(),
            b"Precision",
            b"Start Height",
            b"42",
        ):
            self.assertIn(needle, raw, f"PDF is missing {needle!r}")

    def test_latex_fields(self):
        tex = self.files[".tex"].read_text(encoding="utf-8")
        self.assertIn(TIMESTAMP, tex)
        self.assertIn(f"TPT Millennium v{__version__}", tex)
        self.assertIn("Precision", tex)
        for name in PARAM_NAMES:
            self.assertIn(name.replace("_", " ").title(), tex)
        self.assertIn("42", tex)


class TestSessionFields(unittest.TestCase):
    REQUIRED = {"problem", "parameters", "timestamp", "software_version", "precision"}

    def test_created_session_has_required_fields(self):
        manager = SessionManager(sessions_dir=tempfile.mkdtemp())
        session = manager.create_session_data("Test", {"precision": 30, "n": 2})
        self.assertTrue(self.REQUIRED <= set(session))
        self.assertEqual(session["precision"], 30)

    def test_saved_session_has_required_fields(self):
        with tempfile.TemporaryDirectory() as tmp:
            manager = SessionManager(sessions_dir=tmp)
            path = manager.save_session(
                {"problem": "Hand built", "parameters": {"n": 1}}, "hand"
            )
            saved = json.loads(Path(path).read_text(encoding="utf-8"))
            self.assertTrue(self.REQUIRED <= set(saved))
            self.assertEqual(saved["software_version"], __version__)
            self.assertEqual(saved["precision"], "not specified")


if __name__ == "__main__":
    unittest.main()
