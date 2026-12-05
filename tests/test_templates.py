#!/usr/bin/env python3
"""
Tests for the problem templates and the template computation thread.

Covers: templates import and instantiate without base classes (R17),
the timeout stops a long computation (12.2), Stop works (R11 for templates),
and errors reach the GUI as a short summary (R10).
"""

import os
import sys
import time
import unittest

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from PyQt6.QtWidgets import QApplication  # noqa: E402

from problems.computation_thread_template import (  # noqa: E402
    ComputationStopped,
    ProblemComputationThread,
)
from problems.problem_template import (  # noqa: E402
    ProblemTemplateThread,
    ProblemTemplateWidget,
)
from problems.widget_template import ProblemWidget  # noqa: E402

_app = QApplication.instance() or QApplication([])


class SlowThread(ProblemComputationThread):
    """Loops for a long time, checking for stop/timeout on every step."""

    def compute(self):
        for _ in range(10_000_000):
            self.check_stop()
            time.sleep(0.001)
        return "finished"


class BrokenThread(ProblemComputationThread):
    def compute(self):
        raise ValueError("bad input value")


def run_thread(thread, timeout_ms=15000):
    """Start a thread and wait for it, returning the emitted results."""
    results, errors, statuses = [], [], []
    thread.result_ready.connect(results.append)
    thread.error_occurred.connect(errors.append)
    thread.status_updated.connect(statuses.append)
    thread.start()
    if not thread.wait(timeout_ms):
        thread.terminate()
        thread.wait()
        raise AssertionError("thread did not finish in time")
    # Signals from the worker thread are queued to the GUI thread; deliver them.
    for _ in range(5):
        _app.processEvents()
    return results, errors, statuses


class TestTemplatesInstantiate(unittest.TestCase):
    """Each template is usable on its own (R17)."""

    def test_widget_template_instantiates(self):
        widget = ProblemWidget()
        self.assertTrue(widget.start_button.isEnabled())
        self.assertFalse(widget.stop_button.isEnabled())
        self.assertEqual(widget.get_parameters(), {"timeout": 300})

    def test_thread_template_instantiates(self):
        thread = ProblemComputationThread(timeout_seconds=5, n=3)
        self.assertEqual(thread.parameters, {"n": 3})
        self.assertIsNone(thread.start_time)

    def test_problem_template_example_runs(self):
        widget = ProblemTemplateWidget()
        self.assertEqual(widget.get_parameters(), {"timeout": 300, "limit": 1000})
        results, errors, _ = run_thread(
            ProblemTemplateThread(limit=100, timeout_seconds=0)
        )
        self.assertEqual(errors, [])
        self.assertIn("338350", results[-1])  # sum of squares 1..100

    def test_compute_not_implemented_in_base_thread(self):
        results, errors, _ = run_thread(ProblemComputationThread(timeout_seconds=0))
        self.assertEqual(len(errors), 1)
        self.assertIn("compute()", errors[0])


class TestTimeoutAndStop(unittest.TestCase):
    """The timeout and Stop interrupt a long computation (12.2, R11)."""

    def test_timeout_stops_long_computation(self):
        thread = SlowThread(timeout_seconds=1)
        start = time.time()
        results, errors, _ = run_thread(thread)
        elapsed = time.time() - start

        self.assertTrue(thread.timed_out)
        self.assertLess(elapsed, 10, "timeout did not stop the computation")
        self.assertEqual(results, ["Computation timed out after 1 seconds"])
        self.assertEqual(errors, [])

    def test_stop_request_ends_computation(self):
        thread = SlowThread(timeout_seconds=0)
        results = []
        thread.result_ready.connect(results.append)
        thread.start()
        time.sleep(0.2)
        thread.stop()
        self.assertTrue(thread.wait(5000), "stop() did not end the computation")
        _app.processEvents()
        self.assertEqual(results, ["Computation stopped by user"])

    def test_zero_timeout_disables_timeout(self):
        thread = ProblemTemplateThread(limit=50, timeout_seconds=0)
        results, _, _ = run_thread(thread)
        self.assertFalse(thread.timed_out)
        self.assertEqual(len(results), 1)

    def test_check_stop_raises_after_stop(self):
        thread = ProblemComputationThread(timeout_seconds=0)
        thread.stop()
        with self.assertRaises(ComputationStopped):
            thread.check_stop()


class TestErrorReporting(unittest.TestCase):
    """Errors show a one-line summary; the traceback is logged, not shown (R10)."""

    def test_error_summary_has_no_traceback(self):
        results, errors, _ = run_thread(BrokenThread(timeout_seconds=0))
        self.assertEqual(errors, ["Computation failed: bad input value"])
        self.assertNotIn("Traceback", results[-1])
        self.assertNotIn("File ", results[-1])


if __name__ == "__main__":
    unittest.main()
