#!/usr/bin/env python3
"""
Hilbert's 16th Problem Implementation
Limit cycle bounds for polynomial vector fields.
"""

import math
import time

import numpy as np
import sympy as sp
from PyQt6.QtCore import QThread, pyqtSignal
from PyQt6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QDoubleSpinBox,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QProgressBar,
    QSlider,
    QSpinBox,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)
from sympy import I, Matrix, Poly, Rational, diff, exp, pi, sqrt, symbols

from utils.thread_guard import guard_run


class Hilbert16thComputationThread(QThread):
    """Thread for Hilbert's 16th Problem limit cycle computations."""

    progress_updated = pyqtSignal(int)
    result_ready = pyqtSignal(str)
    status_updated = pyqtSignal(str)
    finished_signal = pyqtSignal()

    def __init__(self, polynomial_degree, num_trajectories, time_steps, step_size):
        super().__init__()
        self.polynomial_degree = polynomial_degree
        self.num_trajectories = num_trajectories
        self.time_steps = time_steps
        self.step_size = step_size
        self.is_running = True
        self.start_time = None

    @guard_run
    def run(self):
        """Run the Hilbert's 16th Problem computations."""
        self.start_time = time.time()

        results = []
        results.append("Hilbert's 16th Problem - Limit Cycle Analysis")
        results.append("=" * 50)
        results.append(f"Polynomial degree: {self.polynomial_degree}")
        results.append(f"Number of trajectories: {self.num_trajectories}")
        results.append(f"Time steps: {self.time_steps}")
        results.append(f"Step size: {self.step_size}")
        results.append("")

        try:
            # Generate polynomial vector field
            self.status_updated.emit("Generating polynomial vector field...")
            vector_field = self.generate_polynomial_vector_field()

            # Compute trajectories
            self.status_updated.emit("Computing trajectories...")
            trajectories, limit_cycles = self.compute_trajectories(vector_field)

            # Analyze limit cycles
            self.status_updated.emit("Analyzing limit cycles...")
            cycle_analysis = self.analyze_limit_cycles(trajectories, limit_cycles)

            # Generate results
            self.status_updated.emit("Generating computational results...")
            computation_results = self.generate_results(
                vector_field, trajectories, limit_cycles, cycle_analysis
            )

            results.extend(computation_results)

        except Exception as e:
            results.append(f"Error during computation: {str(e)}")

        end_time = time.time()
        computation_time = end_time - self.start_time

        results.append("")
        results.append(f"Computation completed in {computation_time:.2f} seconds")

        self.result_ready.emit("\n".join(results))
        self.finished_signal.emit()

    def generate_polynomial_vector_field(self):
        """Generate a polynomial vector field of given degree."""
        x, y = symbols("x y")

        # Generate random polynomial coefficients
        # P(x,y) dx/dt = P(x,y), dy/dt = Q(x,y) where P,Q are polynomials
        max_coeff = 5
        min_coeff = -5

        # Generate P(x,y) - polynomial for dx/dt
        p_coeffs = {}
        for i in range(self.polynomial_degree + 1):
            for j in range(self.polynomial_degree + 1 - i):
                if i + j > 0:  # Avoid constant term
                    coeff = np.random.randint(min_coeff, max_coeff + 1)
                    if coeff != 0:
                        p_coeffs[(i, j)] = coeff

        # Generate Q(x,y) - polynomial for dy/dt
        q_coeffs = {}
        for i in range(self.polynomial_degree + 1):
            for j in range(self.polynomial_degree + 1 - i):
                if i + j > 0:  # Avoid constant term
                    coeff = np.random.randint(min_coeff, max_coeff + 1)
                    if coeff != 0:
                        q_coeffs[(i, j)] = coeff

        # Construct polynomials
        P = 0
        for (i, j), coeff in p_coeffs.items():
            P += coeff * x**i * y**j

        Q = 0
        for (i, j), coeff in q_coeffs.items():
            Q += coeff * x**i * y**j

        # Ensure we have at least some terms
        if not p_coeffs:
            P = x  # Simple linear term
        if not q_coeffs:
            Q = -y  # Simple linear term

        return {
            "P": P,
            "Q": Q,
            "p_coeffs": p_coeffs,
            "q_coeffs": q_coeffs,
            "variables": (x, y),
        }

    def compute_trajectories(self, vector_field):
        """Compute trajectories of the vector field."""
        P = vector_field["P"]
        Q = vector_field["Q"]
        x, y = vector_field["variables"]

        trajectories = []
        limit_cycles = []

        # Generate random initial conditions
        np.random.seed(42)  # For reproducibility

        for traj_idx in range(self.num_trajectories):
            if not self.is_running:
                break

            self.status_updated.emit(
                f"Computing trajectory {traj_idx + 1}/{self.num_trajectories}"
            )

            # Random initial condition (avoid origin)
            x0 = np.random.uniform(-2, 2)
            y0 = np.random.uniform(-2, 2)
            while x0**2 + y0**2 < 0.1:  # Avoid too close to origin
                x0 = np.random.uniform(-2, 2)
                y0 = np.random.uniform(-2, 2)

            # Compute trajectory using numerical integration
            trajectory = self.integrate_trajectory(P, Q, x0, y0, x, y)

            trajectories.append(
                {"index": traj_idx, "initial_condition": (x0, y0), "points": trajectory}
            )

            # Check for limit cycle
            cycle = self.detect_limit_cycle(trajectory)
            if cycle:
                limit_cycles.append({"trajectory_index": traj_idx, "cycle": cycle})

            progress = 30 + int(
                (traj_idx + 1) / self.num_trajectories * 60
            )  # 30-90% for trajectories
            self.progress_updated.emit(progress)

        return trajectories, limit_cycles

    def integrate_trajectory(self, P, Q, x0, y0, x, y):
        """Integrate a single trajectory using Runge-Kutta method."""
        trajectory = [(x0, y0)]

        current_x, current_y = x0, y0

        for step in range(self.time_steps):
            if not self.is_running:
                break

            # Evaluate vector field at current point
            try:
                P_val = float(P.subs([(x, current_x), (y, current_y)]))
                Q_val = float(Q.subs([(x, current_x), (y, current_y)]))
            except:
                # If evaluation fails (e.g., complex numbers), stop trajectory
                break

            # Check for numerical instability
            if not (np.isfinite(P_val) and np.isfinite(Q_val)):
                break

            # Runge-Kutta 4th order integration
            k1x = self.step_size * P_val
            k1y = self.step_size * Q_val

            k2x = self.step_size * float(
                P.subs([(x, current_x + k1x / 2), (y, current_y + k1y / 2)])
            )
            k2y = self.step_size * float(
                Q.subs([(x, current_x + k1x / 2), (y, current_y + k1y / 2)])
            )

            k3x = self.step_size * float(
                P.subs([(x, current_x + k2x / 2), (y, current_y + k2y / 2)])
            )
            k3y = self.step_size * float(
                Q.subs([(x, current_x + k2x / 2), (y, current_y + k2y / 2)])
            )

            k4x = self.step_size * float(
                P.subs([(x, current_x + k3x), (y, current_y + k3y)])
            )
            k4y = self.step_size * float(
                Q.subs([(x, current_x + k3x), (y, current_y + k3y)])
            )

            # Update position
            current_x += (k1x + 2 * k2x + 2 * k3x + k4x) / 6
            current_y += (k1y + 2 * k2y + 2 * k3y + k4y) / 6

            # Check bounds
            if abs(current_x) > 10 or abs(current_y) > 10:
                break

            trajectory.append((current_x, current_y))

        return trajectory

    def detect_limit_cycle(self, trajectory):
        """Detect if a trajectory forms a limit cycle."""
        if len(trajectory) < 20:  # Need minimum points
            return None

        # Check if trajectory returns close to starting point
        start_point = np.array(trajectory[0])
        end_point = np.array(trajectory[-1])

        distance = np.linalg.norm(end_point - start_point)

        if distance < 0.1:  # Close enough to be considered a cycle
            # Compute cycle properties
            points = np.array(trajectory)
            center = np.mean(points, axis=0)
            radii = np.linalg.norm(points - center, axis=1)
            avg_radius = np.mean(radii)

            return {
                "center": center,
                "radius": avg_radius,
                "period_estimate": len(trajectory) * self.step_size,
                "points": trajectory,
            }

        return None

    def analyze_limit_cycles(self, trajectories, limit_cycles):
        """Analyze the detected limit cycles."""
        analysis = []

        analysis.append("Limit Cycle Analysis:")
        analysis.append("-" * 20)
        analysis.append(f"Total trajectories computed: {len(trajectories)}")
        analysis.append(f"Limit cycles detected: {len(limit_cycles)}")

        if limit_cycles:
            radii = [cycle["cycle"]["radius"] for cycle in limit_cycles]
            analysis.append(f"Cycle radii range: {min(radii):.3f} - {max(radii):.3f}")

            periods = [cycle["cycle"]["period_estimate"] for cycle in limit_cycles]
            analysis.append(
                f"Cycle periods range: {min(periods):.3f} - {max(periods):.3f}"
            )

            # Check for nested cycles
            sorted_cycles = sorted(limit_cycles, key=lambda c: c["cycle"]["radius"])
            nested_count = 0
            for i in range(1, len(sorted_cycles)):
                if (
                    sorted_cycles[i]["cycle"]["radius"]
                    > sorted_cycles[i - 1]["cycle"]["radius"] * 1.2
                ):
                    nested_count += 1

            analysis.append(f"Potentially nested cycles: {nested_count}")

        # Hilbert's 16th Problem context
        analysis.append("")
        analysis.append("Hilbert's 16th Problem Context:")
        analysis.append("-" * 30)
        analysis.append("The second part of Hilbert's 16th Problem asks:")
        analysis.append("What is the maximum number of limit cycles that")
        analysis.append("a polynomial vector field of degree n can have?")

        if self.polynomial_degree <= 2:
            known_bounds = {
                1: 0,  # Linear systems have no limit cycles
                2: 4,  # Quadratic systems: at most 4 limit cycles (known)
            }
            max_known = known_bounds.get(self.polynomial_degree, "unknown")
            analysis.append(
                f"For degree {self.polynomial_degree}: at most {max_known} limit cycles"
            )
        else:
            analysis.append(
                f"For degree {self.polynomial_degree}: bound is unknown (open problem)"
            )

        return analysis

    def generate_results(self, vector_field, trajectories, limit_cycles, analysis):
        """Generate comprehensive results."""
        results = []

        # Vector field description
        results.append("Polynomial Vector Field:")
        results.append("-" * 22)
        results.append(f"dx/dt = {vector_field['P']}")
        results.append(f"dy/dt = {vector_field['Q']}")
        results.append(f"Polynomial degree: {self.polynomial_degree}")
        results.append("")

        # Trajectory summary
        results.append("Trajectory Computation:")
        results.append("-" * 21)
        results.append(f"Total trajectories: {len(trajectories)}")
        results.append(f"Time steps per trajectory: {self.time_steps}")
        results.append(f"Integration step size: {self.step_size}")
        results.append("")

        # Limit cycle results
        results.append("Limit Cycle Results:")
        results.append("-" * 19)

        if limit_cycles:
            for i, cycle_data in enumerate(limit_cycles):
                cycle = cycle_data["cycle"]
                results.append(f"Cycle {i + 1}:")
                results.append(
                    f"  Center: ({cycle['center'][0]:.3f}, {cycle['center'][1]:.3f})"
                )
                results.append(f"  Radius: {cycle['radius']:.3f}")
                results.append(f"  Period: {cycle['period_estimate']:.3f}")
                results.append(
                    f"  From trajectory: {cycle_data['trajectory_index'] + 1}"
                )
                results.append("")
        else:
            results.append("No limit cycles detected in the computed trajectories.")
            results.append("This could be due to:")
            results.append("- Insufficient trajectory count")
            results.append("- Unfavorable initial conditions")
            results.append("- Vector field properties (e.g., no cycles)")
            results.append("- Numerical precision limitations")

        results.append("")
        results.extend(analysis)

        # Mathematical notes
        results.append("")
        results.append("Mathematical Notes:")
        results.append("-" * 17)
        results.append("This implementation uses numerical integration")
        results.append("to detect limit cycles in polynomial vector fields.")
        results.append("")
        results.append("Key limitations:")
        results.append("- Numerical precision affects cycle detection")
        results.append("- Finite time integration may miss slow cycles")
        results.append("- Random initial conditions may miss some cycles")
        results.append("- Higher-degree polynomials are computationally intensive")

        return results

    def stop(self):
        """Stop the computation."""
        self.is_running = False


class Hilbert16thWidget(QWidget):
    """Widget for Hilbert's 16th Problem limit cycle analysis."""

    def __init__(self):
        super().__init__()
        self.computation_thread = None
        self.results_data = {}
        self.init_ui()

    def init_ui(self):
        """Initialize the user interface."""
        layout = QVBoxLayout(self)

        # Title
        title = QLabel("<b>Hilbert's 16th Problem</b>")
        title.setStyleSheet("font-size: 14px;")
        layout.addWidget(title)

        # Description
        description = QLabel(
            "Limit cycle bounds for polynomial vector fields. "
            "This problem asks for the maximum number of limit cycles that "
            "polynomial differential equations can have."
        )
        description.setWordWrap(True)
        layout.addWidget(description)

        # Parameters group
        params_group = QGroupBox("Limit Cycle Analysis Parameters")
        params_layout = QVBoxLayout(params_group)

        # Polynomial degree
        degree_layout = QHBoxLayout()
        degree_label = QLabel("Polynomial Degree:")
        degree_label.setToolTip("Degree of the polynomial vector field")
        degree_layout.addWidget(degree_label)
        self.degree_input = QSpinBox()
        self.degree_input.setRange(1, 5)
        self.degree_input.setValue(2)
        self.degree_input.setToolTip(
            "Polynomial degree (1-5, higher values are slower)"
        )
        degree_layout.addWidget(self.degree_input)
        params_layout.addLayout(degree_layout)

        # Number of trajectories
        traj_layout = QHBoxLayout()
        traj_label = QLabel("Number of Trajectories:")
        traj_label.setToolTip("Number of trajectories to compute")
        traj_layout.addWidget(traj_label)
        self.trajectories_input = QSpinBox()
        self.trajectories_input.setRange(10, 200)
        self.trajectories_input.setValue(50)
        self.trajectories_input.setToolTip("Trajectories to compute (10-200)")
        traj_layout.addWidget(self.trajectories_input)
        params_layout.addLayout(traj_layout)

        # Time steps
        time_layout = QHBoxLayout()
        time_label = QLabel("Time Steps:")
        time_label.setToolTip("Integration steps per trajectory")
        time_layout.addWidget(time_label)
        self.time_steps_input = QSpinBox()
        self.time_steps_input.setRange(100, 2000)
        self.time_steps_input.setValue(500)
        self.time_steps_input.setToolTip("Time steps per trajectory (100-2000)")
        time_layout.addWidget(self.time_steps_input)
        params_layout.addLayout(time_layout)

        # Step size
        step_layout = QHBoxLayout()
        step_label = QLabel("Step Size:")
        step_label.setToolTip("Integration step size")
        step_layout.addWidget(step_label)
        self.step_size_input = QDoubleSpinBox()
        self.step_size_input.setRange(0.001, 0.1)
        self.step_size_input.setValue(0.01)
        self.step_size_input.setSingleStep(0.001)
        self.step_size_input.setDecimals(4)
        self.step_size_input.setToolTip("Integration step size (0.001-0.1)")
        step_layout.addWidget(self.step_size_input)
        params_layout.addLayout(step_layout)

        layout.addWidget(params_group)

        # Progress
        self.progress_bar = QProgressBar()
        layout.addWidget(self.progress_bar)

        self.status_label = QLabel("Ready")
        layout.addWidget(self.status_label)

        # Results preview
        results_label = QLabel("Computation Results:")
        layout.addWidget(results_label)

        self.results_preview = QTextEdit()
        self.results_preview.setMaximumHeight(400)
        self.results_preview.setReadOnly(True)
        layout.addWidget(self.results_preview)

        layout.addStretch()

    def start_computation(self):
        """Start the Hilbert's 16th Problem computation."""
        # Input validation
        try:
            polynomial_degree = self.degree_input.value()
            num_trajectories = self.trajectories_input.value()
            time_steps = self.time_steps_input.value()
            step_size = self.step_size_input.value()

            if polynomial_degree < 1:
                raise ValueError("Polynomial degree must be at least 1")
            if polynomial_degree > 5:
                raise ValueError("Polynomial degree too high (max: 5)")
            if num_trajectories < 10:
                raise ValueError("Number of trajectories must be at least 10")
            if num_trajectories > 200:
                raise ValueError("Too many trajectories (max: 200)")
            if time_steps < 100:
                raise ValueError("Time steps must be at least 100")
            if step_size <= 0:
                raise ValueError("Step size must be positive")
            if step_size > 0.1:
                raise ValueError("Step size too large (max: 0.1)")

            # Check if computation already running
            if (
                hasattr(self, "computation_thread")
                and self.computation_thread
                and self.computation_thread.isRunning()
            ):
                raise ValueError("Computation already in progress")

            self.progress_bar.setValue(0)
            self.status_label.setText("Starting limit cycle analysis...")
            self.results_preview.clear()

            self.computation_thread = Hilbert16thComputationThread(
                polynomial_degree, num_trajectories, time_steps, step_size
            )
            self.computation_thread.progress_updated.connect(self.progress_bar.setValue)
            self.computation_thread.status_updated.connect(self.status_label.setText)
            self.computation_thread.result_ready.connect(self.results_preview.setText)
            self.computation_thread.finished_signal.connect(self.computation_finished)
            self.computation_thread.start()

        except ValueError as e:
            self.results_preview.setText(f"Input Validation Error:\n{str(e)}")
        except Exception as e:
            self.results_preview.setText(f"Unexpected Error:\n{str(e)}")

    def stop_computation(self):
        """Stop the current computation."""
        if self.computation_thread and self.computation_thread.isRunning():
            self.computation_thread.stop()
            self.computation_thread.wait()

    def computation_finished(self):
        """Handle computation completion."""
        # Store results for export
        self.results_data = {
            "problem": "Hilbert's 16th Problem",
            "polynomial_degree": self.degree_input.value(),
            "num_trajectories": self.trajectories_input.value(),
            "time_steps": self.time_steps_input.value(),
            "step_size": self.step_size_input.value(),
            "results_text": self.results_preview.toPlainText(),
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        }

    def get_results(self):
        """Get the computation results for export."""
        return self.results_data if self.results_data else None

    def get_parameters(self):
        """Get current parameter values."""
        return {
            "polynomial_degree": self.degree_input.value(),
            "num_trajectories": self.trajectories_input.value(),
            "time_steps": self.time_steps_input.value(),
            "step_size": self.step_size_input.value(),
        }

    def set_parameters(self, parameters):
        """Set parameter values from saved data."""
        if "polynomial_degree" in parameters:
            self.degree_input.setValue(parameters["polynomial_degree"])
        if "num_trajectories" in parameters:
            self.trajectories_input.setValue(parameters["num_trajectories"])
        if "time_steps" in parameters:
            self.time_steps_input.setValue(parameters["time_steps"])
        if "step_size" in parameters:
            self.step_size_input.setValue(parameters["step_size"])
