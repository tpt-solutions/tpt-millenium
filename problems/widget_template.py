#!/usr/bin/env python3
"""
Template for problem widgets in TPT Millennium.
Provides a standardized structure for implementing new mathematical problem GUIs.
"""

from problems.base_widget import BaseProblemWidget, BaseComputationThread


class ProblemComputationThread(BaseComputationThread):
    """
    Computation thread for [PROBLEM NAME].

    This thread handles the actual mathematical computation
    for the problem, running in a separate thread to keep
    the GUI responsive.
    """

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        # Extract problem-specific parameters
        self.param1 = kwargs.get('param1', 10)
        self.param2 = kwargs.get('param2', 20.0)
        self.param3 = kwargs.get('param3', 'default')
        # Add more parameters as needed

    def solve_problem(self):
        """
        Main computation method.

        Returns:
            str: Formatted results string
        """
        results = []
        results.append("[PROBLEM NAME] - Computational Results")
        results.append("=" * 50)
        results.append(f"Parameters:")
        results.append(f"  param1: {self.param1}")
        results.append(f"  param2: {self.param2}")
        results.append(f"  param3: {self.param3}")
        results.append("")

        try:
            self.status_updated.emit("Starting computation...")

            # Example computation loop
            total_iterations = 100

            for i in range(total_iterations):
                if not self.is_running:
                    break

                # Perform computation step
                intermediate_result = self.compute_step(i)

                # Update progress
                progress = int((i + 1) / total_iterations * 100)
                self.progress_updated.emit(progress)

                # Update status periodically
                if i % 20 == 0:
                    self.status_updated.emit(f"Computing... {i+1}/{total_iterations}")

            # Generate final results
            final_result = self.compute_final_result()

            results.append("Computation Results:")
            results.append(f"Final result: {final_result}")
            results.append("")
            results.append("Analysis:")
            results.append("- Key finding 1: [description]")
            results.append("- Key finding 2: [description]")
            results.append("- Conclusion: [summary]")

        except Exception as e:
            results.append(f"Error during computation: {str(e)}")

        computation_time = time.time() - self.start_time
        results.append("")
        results.append(f"Computation completed in {computation_time:.2f} seconds")

        return "\n".join(results)

    def compute_step(self, step_number):
        """
        Perform a single computation step.

        Args:
            step_number (int): Current step number

        Returns:
            Any: Result of this computation step
        """
        # Implement your step-by-step computation here
        # This method is called repeatedly during the computation

        # Example computation
        result = self.param1 * step_number + self.param2

        # Simulate computation time
        import time
        time.sleep(0.01)

        return result

    def compute_final_result(self):
        """
        Compute the final result from all steps.

        Returns:
            Any: Final computation result
        """
        # Implement final result computation here
        # This could aggregate results from all steps

        # Example final computation
        final_result = self.param1 ** 2 + self.param2

        return final_result


class ProblemWidget(BaseProblemWidget):
    """
    Widget for [PROBLEM NAME] computations.

    This widget provides the user interface for configuring
    and running computations for [PROBLEM NAME].
    """

    def __init__(self):
        problem_name = "[PROBLEM NAME]"
        problem_description = """
        [Brief description of the mathematical problem]

        This problem involves [explain what the problem is about].
        The computation will [describe what the algorithm does].

        Key parameters:
        - param1: [description of parameter 1]
        - param2: [description of parameter 2]
        - param3: [description of parameter 3]
        """

        super().__init__(problem_name, problem_description)

    def setup_parameters(self):
        """Set up the parameter controls for this problem."""
        # Add problem-specific parameter controls

        # Integer parameter
        self.add_parameter_spinbox(
            "param1",
            "Parameter 1",
            10,  # default value
            1,   # min value
            100, # max value
            "Description of what parameter 1 controls"
        )

        # Float parameter
        self.add_parameter_doublespinbox(
            "param2",
            "Parameter 2",
            20.5,  # default value
            0.0,   # min value
            100.0, # max value
            2,     # decimal places
            "Description of what parameter 2 controls"
        )

        # String parameter (dropdown)
        self.add_parameter_combobox(
            "param3",
            "Parameter 3",
            ["option1", "option2", "option3"],  # options
            0,  # default index
            "Description of what parameter 3 controls"
        )

        # Boolean parameter
        self.add_parameter_checkbox(
            "param4",
            "Enable advanced mode",
            False,  # default checked state
            "Description of what the checkbox controls"
        )

        # Text parameter
        self.add_parameter_lineedit(
            "param5",
            "Parameter 5",
            "default text",  # default value
            "Description of what parameter 5 controls"
        )

    def create_computation_thread(self, **kwargs):
        """Create and return the computation thread."""
        return ProblemComputationThread(**kwargs)

    def validate_parameters(self, params):
        """Validate the input parameters."""
        # Call parent validation first
        if not super().validate_parameters(params):
            return False

        # Add problem-specific validation
        if params.get('param1', 0) <= 0:
            self.status_label.setText("Parameter 1 must be positive")
            return False

        if params.get('param2', 0) < 0:
            self.status_label.setText("Parameter 2 cannot be negative")
            return False

        if not params.get('param5', '').strip():
            self.status_label.setText("Parameter 5 cannot be empty")
            return False

        return True


# Example usage for testing
if __name__ == "__main__":
    # This section allows testing the widget independently
    import sys
    from PyQt6.QtWidgets import QApplication

    app = QApplication(sys.argv)

    # Create and show the widget
    widget = ProblemWidget()
    widget.show()

    # Start the application
    sys.exit(app.exec())
