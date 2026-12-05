#!/usr/bin/env python3
"""
Headless example: Hodge Conjecture.

Creates the computation thread directly and runs it in this process, so no
window or event loop is needed. Run from the repository root:

    python examples/hodge_example.py

A recorded run is in examples/sample_outputs/hodge.txt.
"""

import os
import sys

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from PyQt6.QtCore import QCoreApplication  # noqa: E402

from problems.hodge_conjecture import HodgeComputationThread  # noqa: E402


def main():
    QCoreApplication.instance() or QCoreApplication([])
    thread = HodgeComputationThread(
        manifold_dimension=3, cohomology_degree=2, num_cycles=2, precision=20
    )
    results = []
    thread.result_ready.connect(results.append)
    thread.run()  # synchronous: runs the computation in this thread
    print(results[-1] if results else "no result")


if __name__ == "__main__":
    main()
