#!/usr/bin/env python3
"""
Headless example: Waring's Problem.

Creates the computation thread directly and runs it in this process, so no
window or event loop is needed. Run from the repository root:

    python examples/waring_example.py

A recorded run is in examples/sample_outputs/waring.txt.
"""

import os
import sys

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from PyQt6.QtCore import QCoreApplication  # noqa: E402

from problems.waring_problem import WaringComputationThread  # noqa: E402


def main():
    QCoreApplication.instance() or QCoreApplication([])
    thread = WaringComputationThread(k=3, max_n=50, check_existing=False)
    results = []
    thread.result_ready.connect(results.append)
    thread.run()  # synchronous: runs the computation in this thread
    print(results[-1] if results else "no result")


if __name__ == "__main__":
    main()
