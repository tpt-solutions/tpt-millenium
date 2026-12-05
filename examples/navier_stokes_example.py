#!/usr/bin/env python3
"""
Headless example: Navier-Stokes Equations.

Creates the computation thread directly and runs it in this process, so no
window or event loop is needed. Run from the repository root:

    python examples/navier_stokes_example.py

A recorded run is in examples/sample_outputs/navier_stokes.txt.
"""

import os
import sys

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from PyQt6.QtCore import QCoreApplication  # noqa: E402

from problems.navier_stokes import NavierStokesComputationThread  # noqa: E402


def main():
    QCoreApplication.instance() or QCoreApplication([])
    thread = NavierStokesComputationThread(
        grid_size=8,
        reynolds_number=100.0,
        time_steps=2,
        viscosity=0.01,
        inlet_velocity=1.0,
        use_gpu=False,
        use_memory_opt=False,
    )
    results = []
    thread.result_ready.connect(results.append)
    thread.run()  # synchronous: runs the computation in this thread
    print(results[-1] if results else "no result")


if __name__ == "__main__":
    main()
