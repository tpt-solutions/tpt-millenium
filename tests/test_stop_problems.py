#!/usr/bin/env python3
"""
Stop test for every problem computation thread (R11).

Each thread is started with parameters that would run for a long time, stopped
shortly after it begins, and must finish within a fixed limit.
"""

import os
import sys
import time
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

STOP_LIMIT_SECONDS = 30

# (label, factory). Parameters are chosen so each run is long-lived.
CASES = [
    ("Riemann", lambda: RiemannComputationThread(1000, 200, 30)),
    ("BSD", lambda: BSDComputationThread("General", 11, 100000)),
    ("Waring", lambda: WaringComputationThread(3, 100000, False)),
    ("P vs NP", lambda: PvsNPComputationThread("Randomized Testing", 1000, 1000000)),
    ("Yang-Mills", lambda: YangMillsComputationThread(32, 5.5, 100000, 1000)),
    (
        "Navier-Stokes",
        lambda: NavierStokesComputationThread(
            128, 1000, 100000, 0.01, 1.0, use_gpu=False, use_memory_opt=False
        ),
    ),
    ("Hodge", lambda: HodgeComputationThread(4, 2, 100000, 50)),
    ("Hilbert 16th", lambda: Hilbert16thComputationThread(4, 100000, 100000, 0.01)),
    ("Smale", lambda: SmaleComputationThread(1, 50, 10000000)),
    ("Landau", lambda: LandauComputationThread(1, 10000000, 50)),
    ("Karamata", lambda: KaramataComputationThread(1, 10000000, 50)),
]


class TestStopEveryProblem(unittest.TestCase):
    """Stop must end every problem's computation promptly."""

    def test_stop_ends_each_problem(self):
        failures = []
        for label, factory in CASES:
            with self.subTest(problem=label):
                thread = factory()
                thread.start()
                time.sleep(0.5)
                thread.stop()
                started = time.time()
                finished = thread.wait(STOP_LIMIT_SECONDS * 1000)
                elapsed = time.time() - started
                if not finished:
                    thread.terminate()
                    thread.wait()
                    failures.append(label)
                self.assertTrue(
                    finished,
                    f"{label}: still running {elapsed:.1f}s after stop()",
                )
        _app.processEvents()
        self.assertEqual(failures, [])


if __name__ == "__main__":
    unittest.main()
