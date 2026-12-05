"""
Guard for QThread.run() methods.

An exception that escapes ``QThread.run()`` makes PyQt6 abort the whole
process. ``guard_run`` catches it instead:

* the full traceback goes to the error log (R10),
* the GUI receives a one-line summary through ``result_ready``,
* ``finished_signal`` is emitted so the Start/Stop buttons are re-enabled.

Usage::

    class MyThread(QThread):
        result_ready = pyqtSignal(str)
        finished_signal = pyqtSignal()

        @guard_run
        def run(self):
            ...
"""

import functools

from utils.error_logger import log_error


def guard_run(run_method):
    """Wrap a ``run(self)`` method so exceptions are logged and reported."""

    @functools.wraps(run_method)
    def wrapper(self, *args, **kwargs):
        try:
            return run_method(self, *args, **kwargs)
        except Exception as exc:
            log_error(f"{type(self).__name__} failed", exc_info=True)
            summary = f"Computation failed: {exc}"
            if hasattr(self, "result_ready"):
                self.result_ready.emit(summary)
            if hasattr(self, "finished_signal"):
                self.finished_signal.emit()
            return None

    return wrapper
