#!/usr/bin/env python3
"""
Golden-result regression tests (R26).

Each case stores the normalised output of a quick, deterministic run in
``tests/golden/``. Timing lines are removed before comparing. To accept a
deliberate change, regenerate the files with::

    GOLDEN_UPDATE=1 python -m pytest tests/test_golden.py
"""

import difflib
import os
import sys
import unittest
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from tpt_millennium.runner import normalise_text, run_problem  # noqa: E402

GOLDEN_DIR = ROOT / "tests" / "golden"

# Quick, deterministic cases. Keep runs under a second or two.
GOLDEN_CASES = {
    "riemann_quick": (
        "riemann",
        {"start_height": 1000.0, "num_zeros": 2, "precision": 20},
    ),
    "waring_k2": ("waring", {"k": 2, "max_n": 50}),
    "landau_goldbach": ("landau", {"problem_number": 1, "max_value": 100}),
    "karamata_quick": (
        "karamata",
        {"problem_number": 1, "max_value": 100, "precision": 20},
    ),
}


class TestGoldenResults(unittest.TestCase):
    def test_golden_outputs_match(self):
        update = os.environ.get("GOLDEN_UPDATE") == "1"
        GOLDEN_DIR.mkdir(parents=True, exist_ok=True)
        for name, (key, overrides) in GOLDEN_CASES.items():
            with self.subTest(case=name):
                result = run_problem(key, overrides)
                self.assertFalse(result["failed"], result["results_text"][:200])
                actual = normalise_text(result["results_text"]) + "\n"
                path = GOLDEN_DIR / f"{name}.txt"
                if update or not path.exists():
                    path.write_text(actual, encoding="utf-8")
                    if not update:
                        self.fail(
                            f"golden file {path.name} was missing and has been created; review and commit it"
                        )
                    continue
                expected = path.read_text(encoding="utf-8")
                if expected != actual:
                    diff = "\n".join(
                        difflib.unified_diff(
                            expected.splitlines(),
                            actual.splitlines(),
                            "golden",
                            "actual",
                            lineterm="",
                        )
                    )
                    self.fail(f"{name} differs from golden output:\n{diff}")


if __name__ == "__main__":
    unittest.main()
