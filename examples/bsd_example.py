#!/usr/bin/env python3
"""
Headless example: Birch-Swinnerton-Dyer.

Creates the computation thread directly and runs it in this process, so no
window or event loop is needed. Run from the repository root:

    python examples/bsd_example.py

A recorded run is in examples/sample_outputs/bsd.txt.
"""

import os
import sys

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from PyQt6.QtCore import QCoreApplication  # noqa: E402

from problems.bsd_conjecture import BSDComputationThread  # noqa: E402


def main():
    QCoreApplication.instance() or QCoreApplication([])
    thread = BSDComputationThread(
        curve_type="General", start_conductor=11, num_curves=2
    )
    results = []
    thread.result_ready.connect(results.append)
    thread.run()  # synchronous: runs the computation in this thread
    print(results[-1] if results else "no result")


if __name__ == "__main__":
    main()
