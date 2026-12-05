#!/usr/bin/env python3
"""
Headless smoke test (R13): every problem runs once with tiny parameters.

Each computation runs synchronously through ``run()`` under the offscreen Qt
platform. The test fails if a run emits no result, or if the result is an
error summary (``Computation failed``), which is what the run guard emits when
an exception escapes ``run()``.
"""

import os
import sys
import unittest

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from PyQt6.QtWidgets import QApplication  # noqa: E402

from problems.bsd_conjecture import BSDComputationThread  # noqa: E402
from problems.hilbert_16th import Hilbert16thComputationThread  # noqa: E402
from problems.hodge_conjecture import HodgeComputationThread  # noqa: E402
from problems.karamata_problems import KaramataComputationThread  # noqa: E402
from problems.landau_problems import LandauComputationThread  # noqa: E402
from problems.navier_stokes import NavierStokesComputationThread  # noqa: E402
from problems.p_vs_np import PvsNPComputationThread  # noqa: E402
from problems.riemann_zeros import RiemannComputationThread  # noqa: E402
from problems.smale_problems import SmaleComputationThread  # noqa: E402
from problems.waring_problem import WaringComputationThread  # noqa: E402
from problems.yang_mills import YangMillsComputationThread  # noqa: E402

_app = QApplication.instance() or QApplication([])

SMOKE_CASES = [
    ("Riemann", lambda: RiemannComputationThread(1000, 2, 20)),
    ("BSD", lambda: BSDComputationThread("General", 11, 2)),
    ("Waring k=3", lambda: WaringComputationThread(3, 50, False)),
    ("Waring k=2 (check existing)", lambda: WaringComputationThread(2, 50, True)),
    ("P vs NP", lambda: PvsNPComputationThread("Randomized Testing", 10, 10)),
    ("Yang-Mills", lambda: YangMillsComputationThread(4, 5.5, 2, 2)),
    (
        "Navier-Stokes",
        lambda: NavierStokesComputationThread(
            8, 100, 2, 0.01, 1.0, use_gpu=False, use_memory_opt=False
        ),
    ),
    ("Hodge", lambda: HodgeComputationThread(3, 2, 2, 20)),
    ("Hilbert 16th", lambda: Hilbert16thComputationThread(2, 5, 5, 0.1)),
    ("Smale", lambda: SmaleComputationThread(1, 20, 5)),
    ("Landau", lambda: LandauComputationThread(1, 100, 20)),
    ("Karamata", lambda: KaramataComputationThread(1, 100, 20)),
]


class TestProblemSmoke(unittest.TestCase):
    """Each problem produces a normal result with tiny parameters."""

    def test_every_problem_runs(self):
        for label, factory in SMOKE_CASES:
            with self.subTest(problem=label):
                results = []
                thread = factory()
                thread.result_ready.connect(results.append)
                thread.run()
                self.assertTrue(results, f"{label}: no result emitted")
                self.assertFalse(
                    results[-1].startswith("Computation failed"),
                    f"{label}: {results[-1]}",
                )


if __name__ == "__main__":
    unittest.main()
