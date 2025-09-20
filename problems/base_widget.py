#!/usr/bin/env python3
"""
Base widget class for TPT Millennium problem implementations.
Provides a standardized interface and common functionality for all problem widgets.
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QSpinBox, QDoubleSpinBox, QTextEdit, QProgressBar, QGroupBox,
    QCheckBox, QComboBox, QPushButton, QFrame, QSplitter
)
from PyQt6.QtCore import QThread, pyqtSignal, Qt, QTimer
from PyQt6.QtGui import QFont
import time
import traceback


class BaseComputationThread(QThread):
    """Base class for computation threads with standardized signals and error handling."""

    progress_updated = pyqtSignal(int)
    status_updated = pyqtSignal(str)
    result_ready = pyqtSignal(str)
    computation_finished = pyqtSignal()
    error_occurred = pyqtSignal(str)

    def __init__(self, **kwargs):
        super().__init__()
        self.is_running = True
        self.start_time = None
        self.parameters = kwargs
        self.timeout_timer = None
        self.max_timeout = kwargs.get('timeout', 300)  # Default 5 minutes

    def run(self):
        """Standardized run method with error handling and timeout."""
        self.start_time = time.time()

        try:
            # Set up timeout timer
            if self.max_timeout > 0:
                self.timeout_timer = QTimer()
                self.timeout_timer.timeout.connect(self.handle_timeout)
                self.timeout_timer.setSingleShot(True)
                self.timeout_timer.start(self.max_timeout * 1000)  # Convert to milliseconds

            self.status_updated.emit("Starting computation...")
            result = self.solve_problem()
            self.result_ready.emit(result)

        except Exception as e:
            error_msg = f"Computation error: {str(e)}\n{traceback.format_exc()}"
            self.error_occurred.emit(error_msg)
            self.result_ready.emit(error_msg)

        finally:
            if self.timeout_timer:
                self.timeout_timer.stop()
            self.computation_finished.emit()

    def solve_problem(self):
        """Override this method in subclasses to implement the actual computation."""
        raise NotImplementedError("Subclasses must implement solve_problem()")

    def handle_timeout(self):
        """Handle computation timeout."""
        self.is_running = False
        self.status_updated.emit("Computation timed out")
        self.result_ready.emit("Computation timed out after {} seconds".format(self.max_timeout))

    def stop(self):
        """Stop the computation."""
        self.is_running = False
        if self.timeout_timer:
            self.timeout_timer.stop()


class BaseProblemWidget(QWidget):
    """Base widget class providing standardized UI and functionality for problem implementations."""

    def __init__(self, problem_name="", problem_description="", parameters=None):
        super().__init__()
        self.problem_name = problem_name
        self.problem_description = problem_description
        self.parameters = parameters or {}
        self.computation_thread = None
        self.results_data = {}

        # Initialize UI
        self.init_ui()

    def init_ui(self):
        """Initialize the user interface with standardized layout."""
        layout = QVBoxLayout(self)

        # Title section
        title_layout = QHBoxLayout()
        self.title_label = QLabel(f"<b>{self.problem_name}</b>")
        self.title_label.setFont(QFont("Arial", 14, QFont.Weight.Bold))
        title_layout.addWidget(self.title_label)
        title_layout.addStretch()
        layout.addLayout(title_layout)

        # Description section
        if self.problem_description:
            description_label = QLabel(self.problem_description)
            description_label.setWordWrap(True)
            description_label.setStyleSheet("padding: 5px; background-color: #f0f0f0; border-radius: 3px;")
            layout.addWidget(description_label)

        # Parameters section
        self.params_group = QGroupBox("Computation Parameters")
        self.params_layout = QVBoxLayout(self.params_group)

        # Add parameter controls (to be overridden by subclasses)
        self.setup_parameters()

        layout.addWidget(self.params_group)

        # Control buttons
        button_layout = QHBoxLayout()

        self.start_button = QPushButton("Start Computation")
        self.start_button.clicked.connect(self.start_computation)
        self.start_button.setStyleSheet("QPushButton { background-color: #4CAF50; color: white; padding: 8px 16px; border: none; border-radius: 4px; }")
        button_layout.addWidget(self.start_button)

        self.stop_button = QPushButton("Stop")
        self.stop_button.clicked.connect(self.stop_computation)
        self.stop_button.setEnabled(False)
        self.stop_button.setStyleSheet("QPushButton { background-color: #f44336; color: white; padding: 8px 16px; border: none; border-radius: 4px; }")
        button_layout.addWidget(self.stop_button)

        self.export_button = QPushButton("Export Results")
        self.export_button.clicked.connect(self.export_results)
        self.export_button.setStyleSheet("QPushButton { background-color: #2196F3; color: white; padding: 8px 16px; border: none; border-radius: 4px; }")
        button_layout.addWidget(self.export_button)

        layout.addLayout(button_layout)

        # Progress section
        progress_layout = QHBoxLayout()
        progress_layout.addWidget(QLabel("Progress:"))
        self.progress_bar = QProgressBar()
        self.progress_bar.setRange(0, 100)
        progress_layout.addWidget(self.progress_bar)
        layout.addLayout(progress_layout)

        # Status label
        self.status_label = QLabel("Ready")
        self.status_label.setStyleSheet("font-weight: bold; color: #666;")
        layout.addWidget(self.status_label)

        # Results section
        results_label = QLabel("Computation Results:")
        results_label.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        layout.addWidget(results_label)

        self.results_display = QTextEdit()
        self.results_display.setReadOnly(True)
        self.results_display.setFont(QFont("Consolas", 10))
        self.results_display.setMinimumHeight(300)
        layout.addWidget(self.results_display)

        # Add stretch to push everything to the top
        layout.addStretch()

    def setup_parameters(self):
        """Override this method to add parameter controls."""
        # Default implementation - add common parameters
        self.add_parameter_spinbox("timeout", "Timeout (seconds)", 300, 30, 3600,
                                 "Maximum computation time before timeout")
        self.add_parameter_spinbox("precision", "Numerical Precision", 50, 10, 100,
                                 "Decimal places for numerical computations")

    def add_parameter_spinbox(self, param_name, label_text, default_value, min_value, max_value, tooltip=""):
        """Add a spinbox parameter control."""
        layout = QHBoxLayout()

        label = QLabel(label_text + ":")
        if tooltip:
            label.setToolTip(tooltip)
        layout.addWidget(label)

        spinbox = QSpinBox()
        spinbox.setRange(min_value, max_value)
        spinbox.setValue(default_value)
        if tooltip:
            spinbox.setToolTip(tooltip)

        # Store reference for parameter retrieval
        setattr(self, f"{param_name}_input", spinbox)

        layout.addWidget(spinbox)
        layout.addStretch()

        self.params_layout.addLayout(layout)

    def add_parameter_doublespinbox(self, param_name, label_text, default_value, min_value, max_value, decimals=2, tooltip=""):
        """Add a double spinbox parameter control."""
        layout = QHBoxLayout()

        label = QLabel(label_text + ":")
        if tooltip:
            label.setToolTip(tooltip)
        layout.addWidget(label)

        spinbox = QDoubleSpinBox()
        spinbox.setRange(min_value, max_value)
        spinbox.setValue(default_value)
        spinbox.setDecimals(decimals)
        if tooltip:
            spinbox.setToolTip(tooltip)

        # Store reference for parameter retrieval
        setattr(self, f"{param_name}_input", spinbox)

        layout.addWidget(spinbox)
        layout.addStretch()

        self.params_layout.addLayout(layout)

    def add_parameter_lineedit(self, param_name, label_text, default_value="", tooltip=""):
        """Add a line edit parameter control."""
        layout = QHBoxLayout()

        label = QLabel(label_text + ":")
        if tooltip:
            label.setToolTip(tooltip)
        layout.addWidget(label)

        lineedit = QLineEdit(default_value)
        if tooltip:
            lineedit.setToolTip(tooltip)

        # Store reference for parameter retrieval
        setattr(self, f"{param_name}_input", lineedit)

        layout.addWidget(lineedit)

        self.params_layout.addLayout(layout)

    def add_parameter_combobox(self, param_name, label_text, options, default_index=0, tooltip=""):
        """Add a combobox parameter control."""
        layout = QHBoxLayout()

        label = QLabel(label_text + ":")
        if tooltip:
            label.setToolTip(tooltip)
        layout.addWidget(label)

        combobox = QComboBox()
        combobox.addItems(options)
        combobox.setCurrentIndex(default_index)
        if tooltip:
            combobox.setToolTip(tooltip)

        # Store reference for parameter retrieval
        setattr(self, f"{param_name}_input", combobox)

        layout.addWidget(combobox)
        layout.addStretch()

        self.params_layout.addLayout(layout)

    def add_parameter_checkbox(self, param_name, label_text, default_checked=False, tooltip=""):
        """Add a checkbox parameter control."""
        layout = QHBoxLayout()

        checkbox = QCheckBox(label_text)
        checkbox.setChecked(default_checked)
        if tooltip:
            checkbox.setToolTip(tooltip)

        # Store reference for parameter retrieval
        setattr(self, f"{param_name}_input", checkbox)

        layout.addWidget(checkbox)
        layout.addStretch()

        self.params_layout.addLayout(layout)

    def get_parameters(self):
        """Get current parameter values."""
        params = {}

        # Get values from all parameter inputs
        for attr_name in dir(self):
            if attr_name.endswith('_input'):
                param_name = attr_name[:-6]  # Remove '_input' suffix
                input_widget = getattr(self, attr_name)

                if isinstance(input_widget, QSpinBox):
                    params[param_name] = input_widget.value()
                elif isinstance(input_widget, QDoubleSpinBox):
                    params[param_name] = input_widget.value()
                elif isinstance(input_widget, QLineEdit):
                    params[param_name] = input_widget.text()
                elif isinstance(input_widget, QComboBox):
                    params[param_name] = input_widget.currentText()
                elif isinstance(input_widget, QCheckBox):
                    params[param_name] = input_widget.isChecked()

        return params

    def set_parameters(self, parameters):
        """Set parameter values from a dictionary."""
        for param_name, value in parameters.items():
            input_name = f"{param_name}_input"
            if hasattr(self, input_name):
                input_widget = getattr(self, input_name)

                try:
                    if isinstance(input_widget, QSpinBox):
                        input_widget.setValue(int(value))
                    elif isinstance(input_widget, QDoubleSpinBox):
                        input_widget.setValue(float(value))
                    elif isinstance(input_widget, QLineEdit):
                        input_widget.setText(str(value))
                    elif isinstance(input_widget, QComboBox):
                        index = input_widget.findText(str(value))
                        if index >= 0:
                            input_widget.setCurrentIndex(index)
                    elif isinstance(input_widget, QCheckBox):
                        input_widget.setChecked(bool(value))
                except (ValueError, TypeError):
                    # Skip invalid parameter values
                    continue

    def create_computation_thread(self, **kwargs):
        """Create and return a computation thread. Override in subclasses."""
        raise NotImplementedError("Subclasses must implement create_computation_thread()")

    def start_computation(self):
        """Start the computation with input validation."""
        try:
            # Validate parameters
            params = self.get_parameters()
            if not self.validate_parameters(params):
                return

            # Check if computation already running
            if hasattr(self, 'computation_thread') and self.computation_thread and self.computation_thread.isRunning():
                self.status_label.setText("Computation already in progress")
                return

            # Create and start computation thread
            self.computation_thread = self.create_computation_thread(**params)

            # Connect signals
            self.computation_thread.progress_updated.connect(self.progress_bar.setValue)
            self.computation_thread.status_updated.connect(self.status_label.setText)
            self.computation_thread.result_ready.connect(self.results_display.setText)
            self.computation_thread.computation_finished.connect(self.computation_finished)
            self.computation_thread.error_occurred.connect(self.handle_error)

            # Update UI
            self.start_button.setEnabled(False)
            self.stop_button.setEnabled(True)
            self.progress_bar.setValue(0)
            self.results_display.clear()

            # Start computation
            self.computation_thread.start()

        except Exception as e:
            error_msg = f"Failed to start computation: {str(e)}"
            self.status_label.setText(error_msg)
            self.results_display.setText(error_msg)

    def stop_computation(self):
        """Stop the current computation."""
        if self.computation_thread and self.computation_thread.isRunning():
            self.computation_thread.stop()
            self.computation_thread.wait()
        self.start_button.setEnabled(True)
        self.stop_button.setEnabled(False)
        self.status_label.setText("Stopped")

    def computation_finished(self):
        """Handle computation completion."""
        self.start_button.setEnabled(True)
        self.stop_button.setEnabled(False)
        self.status_bar.showMessage("Computation completed")

        # Store results for export
        self.results_data = {
            'problem': self.problem_name,
            'parameters': self.get_parameters(),
            'results_text': self.results_display.toPlainText(),
            'timestamp': time.strftime('%Y-%m-%d %H:%M:%S')
        }

    def handle_error(self, error_msg):
        """Handle computation errors."""
        self.status_label.setText("Error occurred")
        self.results_display.setText(error_msg)

    def validate_parameters(self, params):
        """Validate parameters before computation. Override in subclasses."""
        # Basic validation - check for empty required fields
        for key, value in params.items():
            if isinstance(value, str) and not value.strip():
                self.status_label.setText(f"Parameter '{key}' cannot be empty")
                return False
        return True

    def export_results(self):
        """Export current results."""
        if not self.results_data:
            self.status_label.setText("No results available to export")
            return

        try:
            from utils.result_exporter import ResultExporter
            exporter = ResultExporter()
            success = exporter.export_results(self.results_data, self.problem_name.replace(" ", ""))

            if success:
                self.status_label.setText("Results exported successfully")
            else:
                self.status_label.setText("Export failed")

        except Exception as e:
            self.status_label.setText(f"Export error: {str(e)}")

    def get_results(self):
        """Get the computation results for export."""
        return self.results_data if self.results_data else None

    def update_status(self, message):
        """Update the status label."""
        self.status_label.setText(message)

    def update_progress(self, value):
        """Update the progress bar."""
        self.progress_bar.setValue(value)

    def append_result(self, text):
        """Append text to the results display."""
        self.results_display.append(text)

    def clear_results(self):
        """Clear the results display."""
        self.results_display.clear()

    def set_result_text(self, text):
        """Set the results display text."""
        self.results_display.setText(text)
