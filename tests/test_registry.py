#!/usr/bin/env python3
"""Tests for the problem registry (R24) and status badges (R27)."""

import os
import sys
import unittest
from unittest import mock

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from problems import registry  # noqa: E402
from problems.registry import (  # noqa: E402
    STATUS_LEVELS,
    ProblemSpec,
    get_problem_specs,
)


class TestRegistry(unittest.TestCase):
    def test_eleven_builtin_problems_with_unique_keys(self):
        specs = get_problem_specs(include_entry_points=False)
        self.assertEqual(len(specs), 11)
        self.assertEqual(len({s.key for s in specs}), 11)

    def test_every_widget_class_loads(self):
        for spec in get_problem_specs(include_entry_points=False):
            with self.subTest(problem=spec.key):
                cls = spec.load_widget_class()
                self.assertTrue(isinstance(cls, type))

    def test_every_status_is_a_known_level(self):
        for spec in get_problem_specs(include_entry_points=False):
            self.assertIn(spec.status, STATUS_LEVELS)

    def test_invalid_status_is_rejected(self):
        with self.assertRaises(ValueError):
            ProblemSpec("x", "X", "m:C", status="proven")

    def test_bad_widget_path_is_reported(self):
        with self.assertRaises(ValueError):
            ProblemSpec("x", "X", "no_colon_here").load_widget_class()

    def test_entry_point_problem_is_added(self):
        extra = ProblemSpec(
            "extra",
            "Extra Problem",
            "problems.riemann_zeros:RiemannZerosWidget",
            "illustrative",
        )

        class FakeEntryPoint:
            name = "extra"

            def load(self):
                return extra

        with mock.patch.object(
            registry, "entry_points", return_value=[FakeEntryPoint()]
        ):
            keys = [s.key for s in get_problem_specs()]
        self.assertIn("extra", keys)
        self.assertEqual(keys[-1], "extra")

    def test_broken_entry_point_is_skipped(self):
        class Broken:
            name = "broken"

            def load(self):
                raise ImportError("missing package")

        with mock.patch.object(registry, "entry_points", return_value=[Broken()]):
            specs = get_problem_specs()
        self.assertEqual(len(specs), 11)

    def test_builtin_wins_over_duplicate_entry_point(self):
        duplicate = ProblemSpec(
            "riemann", "Impostor", "problems.riemann_zeros:RiemannZerosWidget"
        )

        class FakeEntryPoint:
            name = "riemann"

            def load(self):
                return duplicate

        with mock.patch.object(
            registry, "entry_points", return_value=[FakeEntryPoint()]
        ):
            specs = {s.key: s for s in get_problem_specs()}
        self.assertEqual(specs["riemann"].title, "Riemann Hypothesis")


if __name__ == "__main__":
    unittest.main()
