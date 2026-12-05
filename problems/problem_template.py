"""
Worked example for adding a problem to TPT Millennium.

It subclasses the two templates, so it needs no base classes:

1. ``computation_thread_template.ProblemComputationThread`` runs ``compute()``
   in the background and handles Stop and the timeout.
2. ``widget_template.ProblemWidget`` builds the GUI.

Steps for a real problem:

1. Copy this file to ``problems/<your_problem>.py`` and rename the classes.
2. Implement ``compute()`` on the thread. Call ``self.check_stop()`` in loops.
3. Add parameters in ``build_parameters()`` and pass them to ``create_thread()``.
4. Register the widget in ``problems/registry.py`` (see ``BUILTIN_PROBLEMS``).
5. Add tests under ``tests/`` (the template tests show how).
"""

from problems.computation_thread_template import ProblemComputationThread
from problems.widget_template import ProblemWidget


class ProblemTemplateThread(ProblemComputationThread):
    """Example computation: sum of squares up to ``limit``."""

    def __init__(self, limit=1000, timeout_seconds=300):
        super().__init__(timeout_seconds=timeout_seconds, limit=limit)
        self.limit = int(limit)

    def compute(self):
        total = 0
        for n in range(1, self.limit + 1):
            self.check_stop()
            total += n * n
            if n % 100 == 0:
                self.progress_updated.emit(int(100 * n / self.limit))
        self.progress_updated.emit(100)
        return f"Sum of squares for n <= {self.limit}: {total}"


class ProblemTemplateWidget(ProblemWidget):
    """Example GUI for ``ProblemTemplateThread``."""

    TITLE = "Example Problem"
    DESCRIPTION = "Example computation: the sum of squares up to a limit."

    def build_parameters(self, layout):
        from PyQt6.QtWidgets import QHBoxLayout, QLabel, QSpinBox

        inputs = super().build_parameters(layout)
        row = QHBoxLayout()
        row.addWidget(QLabel("Limit:"))
        limit = QSpinBox()
        limit.setRange(1, 10_000_000)
        limit.setValue(1000)
        row.addWidget(limit)
        row.addStretch()
        layout.addLayout(row)
        inputs["limit"] = limit
        return inputs

    def create_thread(self, **parameters):
        timeout = parameters.pop("timeout", 300)
        return ProblemTemplateThread(limit=parameters["limit"], timeout_seconds=timeout)
