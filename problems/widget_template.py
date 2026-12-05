"""
Widget template for a new TPT Millennium problem.

This module does not depend on any base class. It provides a parameter form,
Start / Stop buttons, a progress bar, a status line and a results pane. Copy
it, rename the classes, add your parameters in ``build_parameters()``, and
implement ``create_thread()``.

The computation thread lives in ``computation_thread_template.py``.
"""

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QProgressBar,
    QPushButton,
    QSpinBox,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

from problems.computation_thread_template import ProblemComputationThread


class ProblemWidget(QWidget):
    """Template GUI for one problem."""

    TITLE = "Problem Template"
    DESCRIPTION = "Describe what this computation checks and what the results mean."

    def __init__(self, parent=None):
        super().__init__(parent)
        self.computation_thread = None
        self.results_data = {}
        self.init_ui()

    # ----- UI --------------------------------------------------------------

    def init_ui(self):
        layout = QVBoxLayout(self)

        title = QLabel(f"<b>{self.TITLE}</b>")
        title.setTextFormat(Qt.TextFormat.RichText)
        layout.addWidget(title)

        description = QLabel(self.DESCRIPTION)
        description.setWordWrap(True)
        layout.addWidget(description)

        self.parameter_inputs = self.build_parameters(layout)

        buttons = QHBoxLayout()
        self.start_button = QPushButton("Start Computation")
        self.start_button.clicked.connect(self.start_computation)
        buttons.addWidget(self.start_button)

        self.stop_button = QPushButton("Stop")
        self.stop_button.setEnabled(False)
        self.stop_button.clicked.connect(self.stop_computation)
        buttons.addWidget(self.stop_button)
        layout.addLayout(buttons)

        self.progress_bar = QProgressBar()
        self.progress_bar.setRange(0, 100)
        layout.addWidget(self.progress_bar)

        self.status_label = QLabel("Ready")
        layout.addWidget(self.status_label)

        self.results_display = QTextEdit()
        self.results_display.setReadOnly(True)
        layout.addWidget(self.results_display)

    def build_parameters(self, layout):
        """Add parameter controls to ``layout`` and return a name-to-widget dict."""
        inputs = {}
        row = QHBoxLayout()
        row.addWidget(QLabel("Timeout (seconds):"))
        timeout = QSpinBox()
        timeout.setRange(0, 3600)
        timeout.setValue(300)
        timeout.setToolTip("0 disables the timeout")
        row.addWidget(timeout)
        row.addStretch()
        layout.addLayout(row)
        inputs["timeout"] = timeout
        return inputs

    # ----- Parameters ------------------------------------------------------

    def get_parameters(self):
        """Return the current parameter values as a dict."""
        return {name: widget.value() for name, widget in self.parameter_inputs.items()}

    def set_parameters(self, parameters):
        """Set controls from a dict. Unknown keys are ignored."""
        for name, value in parameters.items():
            widget = self.parameter_inputs.get(name)
            if widget is not None:
                try:
                    widget.setValue(int(value))
                except (TypeError, ValueError):
                    continue

    # ----- Computation -----------------------------------------------------

    def create_thread(self, **parameters):
        """Return a configured computation thread. Override in your problem."""
        timeout = parameters.pop("timeout", 300)
        return ProblemComputationThread(timeout_seconds=timeout, **parameters)

    def start_computation(self):
        if self.computation_thread is not None and self.computation_thread.isRunning():
            self.status_label.setText("Computation already in progress")
            return

        self.computation_thread = self.create_thread(**self.get_parameters())
        self.computation_thread.progress_updated.connect(self.progress_bar.setValue)
        self.computation_thread.status_updated.connect(self.status_label.setText)
        self.computation_thread.result_ready.connect(self.results_display.setText)
        self.computation_thread.error_occurred.connect(self.handle_error)
        self.computation_thread.finished_signal.connect(self.computation_finished)

        self.start_button.setEnabled(False)
        self.stop_button.setEnabled(True)
        self.progress_bar.setValue(0)
        self.results_display.clear()
        self.computation_thread.start()

    def stop_computation(self):
        if self.computation_thread is not None and self.computation_thread.isRunning():
            self.computation_thread.stop()
            self.computation_thread.wait()
        self.start_button.setEnabled(True)
        self.stop_button.setEnabled(False)
        self.status_label.setText("Stopped")

    def computation_finished(self):
        self.start_button.setEnabled(True)
        self.stop_button.setEnabled(False)
        self.results_data = {
            "problem": self.TITLE,
            "parameters": self.get_parameters(),
            "results_text": self.results_display.toPlainText(),
        }

    def handle_error(self, summary):
        self.status_label.setText(summary)

    def get_results(self):
        """Return the last results dict, or None if nothing has run yet."""
        return self.results_data or None
