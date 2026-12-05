#!/usr/bin/env python3
"""
Known-answer checks for the problems marked "verified" in the registry (R27).

* Waring: g(2) = 4 (Lagrange's four-square theorem), and 7 needs four squares.
* Landau problem 1 (Goldbach): every even number 4..100 is a sum of two primes,
  with the standard partitions of 10 and 100.
"""

import os
import re
import sys
import unittest

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tpt_millennium.runner import run_problem  # noqa: E402


class TestWaringKnownAnswers(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = run_problem("waring", {"k": 2, "max_n": 50})
        cls.text = cls.result["results_text"]

    def test_run_succeeds(self):
        self.assertFalse(self.result["failed"], self.text[:200])

    def test_g2_bound_is_four(self):
        self.assertIn("Computed g(2) ≤ 4 for n ≤ 50", self.text)

    def test_seven_needs_four_squares(self):
        match = re.search(r"Numbers requiring maximum 4 terms: \[([0-9, ]+)", self.text)
        self.assertIsNotNone(match, "no list of numbers needing 4 terms")
        self.assertIn(7, [int(x) for x in match.group(1).split(",") if x.strip()])

    def test_seven_representation(self):
        self.assertIn("7 = 1^2 + 1^2 + 1^2 + 2^2 (4 terms)", self.text)


class TestGoldbachKnownAnswers(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = run_problem("landau", {"problem_number": 1, "max_value": 100})
        cls.text = cls.result["results_text"]

    def test_run_succeeds(self):
        self.assertFalse(self.result["failed"], self.text[:200])

    def test_all_even_numbers_verified(self):
        self.assertIn("Even numbers verified: 49", self.text)
        self.assertIn("All even numbers verified", self.text)

    def test_standard_partitions(self):
        self.assertIn("10 = 3+7, 5+5", self.text)
        self.assertIn("100 = 3+97, 11+89, 17+83", self.text)


if __name__ == "__main__":
    unittest.main()
