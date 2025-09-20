#!/usr/bin/env python3
"""
Problem Implementation Template for TPT Millennium
This template provides a standardized structure for implementing new mathematical problems.
"""

import math
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QSpinBox, QDoubleSpinBox, QTextEdit, QProgressBar, QGroupBox,
    QCheckBox, QComboBox, QRadioButton, QButtonGroup
)
from PyQt6.QtCore import QThread, pyqtSignal
import time


class BaseComputationThread(QThread):
    """Base class for computation threads with common functionality."""

    progress_updated = pyqtSignal(int)
    result_ready = pyqtSignal(str)
    status_updated = pyqtSignal(str)
    finished_signal = pyqtSignal()

    def __init__(self, **parameters):
        """
        Initialize the computation thread.

        Args:
            **parameters: Computation parameters specific to the problem
        """
        super().__init__()
        self.parameters = parameters
        self.is_running = True
        self.start_time = None
        self.computation_id = f"{self.__class__.__name__}_{int(time.time())}"

    def run(self):
        """Main computation method - override in subclasses."""
        self.start_time = time.time()
        try:
            self.status_updated.emit("Starting computation...")
            result = self.compute()
            if self.is_running:
                self.result_ready.emit(result)
        except Exception as e:
            if self.is_running:
                self.result_ready.emit(f"Error: {str(e)}")
        finally:
            if self.is_running:
                self.finished_signal.emit()

    def compute(self):
        """Override this method with the actual computation logic."""
        raise NotImplementedError("Subclasses must implement compute() method")

    def stop(self):
        """Stop the computation."""
        self.is_running = False

    def update_progress(self, value):
        """Update progress (0-100)."""
        if self.is_running:
            self.progress_updated.emit(value)

    def update_status(self, message):
        """Update status message."""
        if self.is_running:
            self.status_updated.emit(message)


class BaseProblemWidget(QWidget):
    """Base class for problem widgets with common UI elements."""

    def __init__(self, title, description):
        """
        Initialize the problem widget.

        Args:
            title (str): Problem title
            description (str): Problem description
        """
        super().__init__()
        self.title = title
        self.description = description
        self.computation_thread = None
        self.results_data = {}
        self.init_ui()

    def init_ui(self):
        """Initialize the user interface."""
        layout = QVBoxLayout(self)

        # Title
        title_label = QLabel(f"<b>{self.title}</b>")
        title_label.setStyleSheet("font-size: 14px;")
        layout.addWidget(title_label)

        # Description
        description_label = QLabel(self.description)
        description_label.setWordWrap(True)
        layout.addWidget(description_label)

        # Parameters section - override in subclasses
        self.setup_parameters(layout)

        # Progress section
        self.setup_progress_section(layout)

        # Results section
        self.setup_results_section(layout)

        layout.addStretch()

    def setup_parameters(self, layout):
        """Setup parameter input widgets - override in subclasses."""
        params_group = QGroupBox("Computation Parameters")
        params_layout = QVBoxLayout(params_group)
        layout.addWidget(params_group)

        # Add parameter widgets here in subclasses
        self.add_parameter_widgets(params_layout)

    def add_parameter_widgets(self, layout):
        """Add parameter input widgets - override in subclasses."""
        pass

    def setup_progress_section(self, layout):
        """Setup progress tracking section."""
        progress_group = QGroupBox("Progress")
        progress_layout = QVBoxLayout(progress_group)

        self.progress_bar = QProgressBar()
        self.progress_bar.setRange(0, 100)
        progress_layout.addWidget(self.progress_bar)

        self.status_label = QLabel("Ready")
        progress_layout.addWidget(self.status_label)

        layout.addWidget(progress_group)

    def setup_results_section(self, layout):
        """Setup results display section."""
        results_group = QGroupBox("Results")
        results_layout = QVBoxLayout(results_group)

        self.results_display = QTextEdit()
        self.results_display.setReadOnly(True)
        self.results_display.setMaximumHeight(200)
        results_layout.addWidget(self.results_display)

        layout.addWidget(results_group)

    def start_computation(self):
        """Start the computation - override in subclasses."""
        raise NotImplementedError("Subclasses must implement start_computation()")

    def stop_computation(self):
        """Stop the current computation."""
        if self.computation_thread and self.computation_thread.isRunning():
            self.computation_thread.stop()
            self.computation_thread.wait()

    def computation_finished(self):
        """Handle computation completion."""
        # Store results for export
        if hasattr(self.computation_thread, 'parameters'):
            self.results_data = {
                'problem': self.title,
                'parameters': self.computation_thread.parameters,
                'results_text': self.results_display.toPlainText(),
                'timestamp': time.strftime('%Y-%m-%d %H:%M:%S')
            }

    def get_results(self):
        """Get the computation results for export."""
        return self.results_data if self.results_data else None

    def get_parameters(self):
        """Get current parameter values - override in subclasses."""
        return {}

    def set_parameters(self, parameters):
        """Set parameter values from saved data - override in subclasses."""
        pass

    def validate_parameters(self):
        """Validate input parameters - override in subclasses."""
        return True, ""


# Template for implementing a new problem
class ProblemTemplateWidget(BaseProblemWidget):
    """Template implementation of a mathematical problem."""

    def __init__(self):
        super().__init__(
            title="Problem Template",
            description="""
            This is a template for implementing new mathematical problems in TPT Millennium.
            Replace this description with information about the specific problem you're implementing.
            """
        )

    def add_parameter_widgets(self, layout):
        """Add parameter input widgets specific to this problem."""

        # Example: Integer parameter
        int_layout = QHBoxLayout()
        int_layout.addWidget(QLabel("Integer Parameter:"))
        self.int_param = QSpinBox()
        self.int_param.setRange(1, 1000)
        self.int_param.setValue(10)
        self.int_param.setToolTip("Example integer parameter")
        int_layout.addWidget(self.int_param)
        layout.addLayout(int_layout)

        # Example: Float parameter
        float_layout = QHBoxLayout()
        float_layout.addWidget(QLabel("Float Parameter:"))
        self.float_param = QDoubleSpinBox()
        self.float_param.setRange(0.1, 100.0)
        self.float_param.setValue(1.0)
        self.float_param.setSingleStep(0.1)
        self.float_param.setToolTip("Example float parameter")
        float_layout.addWidget(self.float_param)
        layout.addLayout(float_layout)

        # Example: Text parameter
        text_layout = QHBoxLayout()
        text_layout.addWidget(QLabel("Text Parameter:"))
        self.text_param = QLineEdit("default_value")
        self.text_param.setToolTip("Example text parameter")
        text_layout.addWidget(self.text_param)
        layout.addLayout(text_layout)

        # Example: Choice parameter
        choice_layout = QHBoxLayout()
        choice_layout.addWidget(QLabel("Choice Parameter:"))
        self.choice_param = QComboBox()
        self.choice_param.addItems(["Option 1", "Option 2", "Option 3"])
        self.choice_param.setToolTip("Example choice parameter")
        choice_layout.addWidget(self.choice_param)
        layout.addLayout(choice_layout)

        # Example: Boolean parameter
        self.bool_param = QCheckBox("Enable Boolean Parameter")
        self.bool_param.setChecked(True)
        self.bool_param.setToolTip("Example boolean parameter")
        layout.addWidget(self.bool_param)

    def get_parameters(self):
        """Get current parameter values."""
        return {
            'int_param': self.int_param.value(),
            'float_param': self.float_param.value(),
            'text_param': self.text_param.text(),
            'choice_param': self.choice_param.currentText(),
            'bool_param': self.bool_param.isChecked()
        }

    def set_parameters(self, parameters):
        """Set parameter values from saved data."""
        if 'int_param' in parameters:
            self.int_param.setValue(parameters['int_param'])
        if 'float_param' in parameters:
            self.float_param.setValue(parameters['float_param'])
        if 'text_param' in parameters:
            self.text_param.setText(parameters['text_param'])
        if 'choice_param' in parameters:
            index = self.choice_param.findText(parameters['choice_param'])
            if index >= 0:
                self.choice_param.setCurrentIndex(index)
        if 'bool_param' in parameters:
            self.bool_param.setChecked(parameters['bool_param'])

    def validate_parameters(self):
        """Validate input parameters."""
        try:
            int_val = self.int_param.value()
            float_val = self.float_param.value()
            text_val = self.text_param.text().strip()

            if int_val < 1:
                return False, "Integer parameter must be >= 1"
            if float_val <= 0:
                return False, "Float parameter must be > 0"
            if not text_val:
                return False, "Text parameter cannot be empty"

            return True, ""
        except Exception as e:
            return False, f"Parameter validation error: {str(e)}"

    def start_computation(self):
        """Start the computation."""
        # Validate parameters
        valid, error_msg = self.validate_parameters()
        if not valid:
            self.results_display.setText(f"Parameter Validation Error:\n{error_msg}")
            return

        # Check if computation already running
        if hasattr(self, 'computation_thread') and self.computation_thread and self.computation_thread.isRunning():
            self.results_display.setText("Error: Computation already in progress")
            return

        # Get parameters
        params = self.get_parameters()

        # Create and start computation thread
        self.computation_thread = ProblemTemplateThread(**params)
        self.computation_thread.progress_updated.connect(self.progress_bar.setValue)
        self.computation_thread.status_updated.connect(self.status_label.setText)
        self.computation_thread.result_ready.connect(self.results_display.setText)
        self.computation_thread.finished_signal.connect(self.computation_finished)

        self.progress_bar.setValue(0)
        self.status_label.setText("Starting computation...")
        self.results_display.clear()

        self.computation_thread.start()


class ProblemTemplateThread(BaseComputationThread):
    """Computation thread for the problem template."""

    def compute(self):
        """Implement the actual computation logic here."""
        results = []
        results.append(f"Starting {self.__class__.__name__}")
        results.append(f"Parameters: {self.parameters}")
        results.append("")

        # Example computation loop
        total_steps = 10
        for i in range(total_steps):
            if not self.is_running:
                break

            # Simulate computation work
            time.sleep(0.1)  # Replace with actual computation

            # Update progress
            progress = int((i + 1) / total_steps * 100)
            self.update_progress(progress)

            # Update status
            self.update_status(f"Processing step {i + 1}/{total_steps}")

            # Add intermediate results
            results.append(f"Step {i + 1}: Processed with parameter {self.parameters.get('int_param', 0)}")

        if self.is_running:
            results.append("")
            results.append("Computation completed successfully!")
            results.append(f"Final result: {self.parameters}")

        return "\n".join(results)


# Example of how to integrate a new problem into the main window
"""
To add a new problem to the main window:

1. Create a new problem widget class inheriting from BaseProblemWidget
2. Create a corresponding computation thread inheriting from BaseComputationThread
3. Add the problem to the main window's __init__ method:

   # In gui/main_window.py, in the __init__ method:
   self.new_problem_tab = NewProblemWidget()
   self.problem_tabs.addTab(self.new_problem_tab, "New Problem Name")

4. Update the tab_names list in computation_finished method if needed
5. Add any problem-specific imports

Example:
   from problems.new_problem import NewProblemWidget
   self.new_problem_tab = NewProblemWidget()
   self.problem_tabs.addTab(self.new_problem_tab, "New Problem")
"""


if __name__ == "__main__":
    # Test the template
    print("Problem Template Test")
    print("=" * 40)

    # Test parameter validation
    widget = ProblemTemplateWidget()
    valid, error = widget.validate_parameters()
    print(f"Parameter validation: {'PASS' if valid else 'FAIL'}")
    if not valid:
        print(f"Error: {error}")

    # Test parameter getting/setting
    params = widget.get_parameters()
    print(f"Parameters: {params}")

    # Test computation thread
    thread = ProblemTemplateThread(int_param=5, float_param=2.5, text_param="test", choice_param="Option 1", bool_param=True)
    print(f"Thread created with ID: {thread.computation_id}")

    print("Template test completed successfully!")
