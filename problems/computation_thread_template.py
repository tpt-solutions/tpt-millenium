"""
Computation thread template for a new TPT Millennium problem.

This module does not depend on any base class. Copy it, rename the class,
and implement ``compute()``.

Timeout and Stop work by checking a flag and a clock inside your loops:

    for n in range(limit):
        self.check_stop()          # raises ComputationStopped on Stop or timeout
        ...

A ``QTimer`` created inside ``run()`` never fires on a worker thread, so the
check has to happen in the loop itself.
"""

import time

from PyQt6.QtCore import QThread, pyqtSignal

from utils.error_logger import log_error


class ComputationStopped(Exception):
    """Raised by ``check_stop()`` when Stop was requested or the timeout passed."""


class ProblemComputationThread(QThread):
    """Runs one computation in the background and reports through signals."""

    progress_updated = pyqtSignal(int)
    status_updated = pyqtSignal(str)
    result_ready = pyqtSignal(str)
    error_occurred = pyqtSignal(str)
    finished_signal = pyqtSignal()

    def __init__(self, timeout_seconds=300, **parameters):
        """
        Args:
            timeout_seconds (float): Maximum run time. 0 or less disables the timeout.
            **parameters: Problem-specific parameters, stored in ``self.parameters``.
        """
        super().__init__()
        self.parameters = parameters
        self.timeout_seconds = timeout_seconds
        self.start_time = None
        self.timed_out = False
        self._stop_requested = False
        self._deadline = None

    # ----- Lifecycle -------------------------------------------------------

    def run(self):
        """Run ``compute()`` and emit the outcome. Do not override this method."""
        self.start_time = time.time()
        if self.timeout_seconds and self.timeout_seconds > 0:
            self._deadline = self.start_time + self.timeout_seconds

        try:
            self.status_updated.emit("Starting computation...")
            result = self.compute()
            self.result_ready.emit(result)
            self.status_updated.emit("Computation completed")
        except ComputationStopped:
            if self.timed_out:
                message = f"Computation timed out after {self.timeout_seconds} seconds"
            else:
                message = "Computation stopped by user"
            self.status_updated.emit(message)
            self.result_ready.emit(message)
        except Exception as exc:
            # Full traceback goes to the log; the GUI gets a one-line summary.
            log_error(f"{type(self).__name__} failed", exc_info=True)
            summary = f"Computation failed: {exc}"
            self.error_occurred.emit(summary)
            self.result_ready.emit(summary)
        finally:
            self._deadline = None
            self.finished_signal.emit()

    def stop(self):
        """Request a stop. The computation exits at its next ``check_stop()``."""
        self._stop_requested = True

    # ----- Helpers for compute() -------------------------------------------

    def should_stop(self):
        """Return True if Stop was requested or the timeout has passed."""
        if self._stop_requested:
            return True
        if self._deadline is not None and time.time() >= self._deadline:
            self.timed_out = True
            return True
        return False

    def check_stop(self):
        """Raise ``ComputationStopped`` if the computation should end now."""
        if self.should_stop():
            raise ComputationStopped()

    # ----- Override this -----------------------------------------------------

    def compute(self):
        """Run the computation and return the results as text.

        Call ``self.check_stop()`` regularly inside long loops and emit
        ``progress_updated`` (0 to 100) as the work advances.
        """
        raise NotImplementedError("Subclasses must implement compute()")
