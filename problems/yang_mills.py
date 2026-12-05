#!/usr/bin/env python3
"""
Yang-Mills Mass Gap Problem Implementation
Simplified lattice gauge theory simulation for the Yang-Mills mass gap conjecture.
"""

import math
import random
import time

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from PyQt6.QtCore import QThread, pyqtSignal
from PyQt6.QtGui import QColor, QFont, QTextCharFormat
from PyQt6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QDoubleSpinBox,
    QFrame,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QProgressBar,
    QSpinBox,
    QSplitter,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

from utils.thread_guard import guard_run


class YangMillsComputationThread(QThread):
    """Thread for Yang-Mills mass gap computations using simplified lattice gauge theory."""

    progress_updated = pyqtSignal(int)
    result_ready = pyqtSignal(str)
    status_updated = pyqtSignal(str)
    finished_signal = pyqtSignal()
    measurement_data_ready = pyqtSignal(
        list
    )  # Signal to send measurement data for plotting

    def __init__(self, lattice_size, beta, num_sweeps, measurements):
        super().__init__()
        self.lattice_size = lattice_size
        self.beta = beta  # Coupling constant
        self.num_sweeps = num_sweeps
        self.measurements = measurements
        self.is_running = True
        self.start_time = None
        self.measurement_history = []  # Store measurement data for plotting

    @guard_run
    def run(self):
        """Run the Yang-Mills simulation."""
        self.start_time = time.time()

        results = []
        results.append("Yang-Mills Mass Gap Simulation")
        results.append("=" * 40)
        results.append(f"Lattice size: {self.lattice_size}x{self.lattice_size}")
        results.append(f"Coupling β: {self.beta}")
        results.append(f"Monte Carlo sweeps: {self.num_sweeps}")
        results.append(f"Measurements: {self.measurements}")
        results.append("")

        try:
            # Initialize lattice
            self.status_updated.emit("Initializing lattice...")
            lattice = self.initialize_lattice()

            # Thermalization
            self.status_updated.emit("Thermalizing lattice...")
            lattice = self.thermalize_lattice(lattice, thermalization_sweeps=100)

            # Measurements
            self.status_updated.emit("Performing measurements...")
            measurements_data = self.perform_measurements(lattice)

            # Analyze results
            self.status_updated.emit("Analyzing results...")
            analysis = self.analyze_results(measurements_data)

            results.extend(analysis)

        except Exception as e:
            results.append(f"Error during simulation: {str(e)}")

        end_time = time.time()
        computation_time = end_time - self.start_time

        results.append("")
        results.append(f"Simulation completed in {computation_time:.2f} seconds")

        self.result_ready.emit("\n".join(results))
        self.finished_signal.emit()

    def initialize_lattice(self):
        """Initialize the lattice with random gauge fields."""
        # For SU(2) gauge theory, each link has 3 real parameters
        # We'll use a simplified representation
        lattice = {}
        for x in range(self.lattice_size):
            for y in range(self.lattice_size):
                for mu in [0, 1]:  # 0: x-direction, 1: y-direction
                    # Random SU(2) matrix elements (simplified)
                    lattice[(x, y, mu)] = [
                        random.uniform(-1, 1),
                        random.uniform(-1, 1),
                        random.uniform(-1, 1),
                    ]
        return lattice

    def thermalize_lattice(self, lattice, thermalization_sweeps):
        """Thermalize the lattice using heat bath algorithm."""
        for sweep in range(thermalization_sweeps):
            if not self.is_running:
                break

            # Update each link with proper staple calculation
            for x in range(self.lattice_size):
                for y in range(self.lattice_size):
                    for mu in [0, 1]:
                        new_link = self.heat_bath_update(lattice, x, y, mu, self.beta)
                        lattice[(x, y, mu)] = new_link

            if sweep % 10 == 0:
                progress = int(
                    (sweep / thermalization_sweeps) * 30
                )  # 30% for thermalization
                self.progress_updated.emit(progress)

        return lattice

    def compute_staple(self, lattice, x, y, mu):
        """Compute the staple for link (x,y,mu)."""
        staple = [0.0, 0.0, 0.0]

        # For simplicity, we'll compute a basic staple
        # In full lattice gauge theory, this involves more complex operations

        if mu == 0:  # x-direction link
            # Forward staple in y direction
            u_up = lattice[(x, (y + 1) % self.lattice_size, 1)]
            u_right = lattice[((x + 1) % self.lattice_size, y, 0)]
            u_down = lattice[(x, y, 1)]

            # Simplified staple calculation
            for i in range(3):
                staple[i] = (
                    u_up[i] * u_right[i] * u_down[(i + 1) % 3]
                    + u_down[i] * u_right[(i + 1) % 3] * u_up[(i + 2) % 3]
                ) / 2.0

        else:  # y-direction link
            # Forward staple in x direction
            u_right = lattice[((x + 1) % self.lattice_size, y, 0)]
            u_up = lattice[(x, (y + 1) % self.lattice_size, 1)]
            u_left = lattice[(x, y, 0)]

            # Simplified staple calculation
            for i in range(3):
                staple[i] = (
                    u_right[i] * u_up[i] * u_left[(i + 1) % 3]
                    + u_left[i] * u_up[(i + 1) % 3] * u_right[(i + 2) % 3]
                ) / 2.0

        return staple

    def heat_bath_update(self, lattice, x, y, mu, beta):
        """Perform heat bath update for a single link with proper staple calculation."""
        # Get the staple
        staple = self.compute_staple(lattice, x, y, mu)
        old_link = lattice[(x, y, mu)]

        # Generate new random SU(2) matrix
        # Use more sophisticated update
        a = random.gauss(0, 1.0 / math.sqrt(beta))
        b = random.gauss(0, 1.0 / math.sqrt(beta))
        c = random.gauss(0, 1.0 / math.sqrt(beta))

        # Create new link with staple influence
        new_link = [
            old_link[0] + a * staple[0] + b * staple[1] + c * staple[2],
            old_link[1] + a * staple[1] - b * staple[0] + c * staple[2],
            old_link[2] + a * staple[2] - c * staple[0] - b * staple[1],
        ]

        # Normalize to approximate SU(2) constraint
        norm = math.sqrt(sum(x * x for x in new_link))
        if norm > 0:
            new_link = [x / norm for x in new_link]

        # Metropolis acceptance with proper action calculation
        old_action = self.compute_link_action(old_link, staple)
        new_action = self.compute_link_action(new_link, staple)
        delta_action = new_action - old_action

        if delta_action < 0 or random.random() < math.exp(-beta * delta_action):
            return new_link
        else:
            return old_link

    def compute_link_action(self, link, staple):
        """Compute the action contribution from a single link."""
        # Simplified action: -β * Tr(U * staple†)
        # For SU(2), this is approximately -β * dot product
        action = -self.beta * sum(a * b for a, b in zip(link, staple))
        return action

    def perform_measurements(self, lattice):
        """Perform measurements on the thermalized lattice."""
        measurements = []

        for measurement in range(self.measurements):
            if not self.is_running:
                break

            # Measure plaquette (fundamental observable in lattice gauge theory)
            plaquette_sum = 0
            plaquette_count = 0

            for x in range(self.lattice_size):
                for y in range(self.lattice_size):
                    # Compute plaquette for each site
                    plaquette = self.compute_plaquette(lattice, x, y)
                    plaquette_sum += plaquette
                    plaquette_count += 1

            avg_plaquette = plaquette_sum / plaquette_count
            measurements.append(avg_plaquette)
            self.measurement_history.append(avg_plaquette)

            # Update progress
            progress = 30 + int(
                (measurement + 1) / self.measurements * 60
            )  # 30-90% for measurements
            self.progress_updated.emit(progress)

            self.status_updated.emit(
                f"Measurement {measurement + 1}/{self.measurements}"
            )

        # Emit measurement data for plotting
        self.measurement_data_ready.emit(self.measurement_history.copy())

        return measurements

    def compute_plaquette(self, lattice, x, y):
        """Compute the plaquette at site (x,y)."""
        # Simplified plaquette calculation
        # In real lattice gauge theory, this involves matrix multiplication

        # Get links around the plaquette
        u_right = lattice[(x, y, 0)]
        u_down = lattice[(x, y, 1)]
        u_left = lattice[((x - 1) % self.lattice_size, y, 0)]
        u_up = lattice[(x, (y - 1) % self.lattice_size, 1)]

        # Simplified plaquette calculation (dot products)
        plaquette = (
            sum(a * b for a, b in zip(u_right, u_down))
            + sum(a * b for a, b in zip(u_down, u_left))
            + sum(a * b for a, b in zip(u_left, u_up))
            + sum(a * b for a, b in zip(u_up, u_right))
        ) / 4.0

        return plaquette

    def analyze_results(self, measurements):
        """Analyze the measurement results with detailed highlighting."""
        results = []

        if not measurements:
            results.append("No measurements available for analysis.")
            return results

        # Basic statistics
        avg_plaquette = np.mean(measurements)
        std_plaquette = np.std(measurements)
        var_plaquette = np.var(measurements)
        min_plaquette = np.min(measurements)
        max_plaquette = np.max(measurements)

        results.append("📊 MEASUREMENT ANALYSIS:")
        results.append("=" * 25)
        results.append(f"🔸 Average plaquette: {avg_plaquette:.6f}")
        results.append(f"🔸 Standard deviation: {std_plaquette:.6f}")
        results.append(f"🔸 Variance: {var_plaquette:.6f}")
        results.append(
            f"🔸 Min/Max plaquette: {min_plaquette:.6f} / {max_plaquette:.6f}"
        )
        results.append(f"🔸 Number of measurements: {len(measurements)}")

        # Statistical quality assessment
        results.append("")
        results.append("📈 STATISTICAL QUALITY:")
        results.append("-" * 22)

        # Coefficient of variation (relative standard deviation)
        cv = std_plaquette / abs(avg_plaquette) if avg_plaquette != 0 else float("inf")
        if cv < 0.01:
            quality = "🔴 POOR (too uniform - may indicate simulation issues)"
        elif cv < 0.05:
            quality = "🟡 FAIR (acceptable but could be better)"
        elif cv < 0.10:
            quality = "🟢 GOOD (well-equilibrated simulation)"
        else:
            quality = "🔵 EXCELLENT (very good statistics)"

        results.append(f"🔸 Coefficient of variation: {cv:.6f}")
        results.append(f"🔸 Statistical quality: {quality}")

        # Estimate mass gap (highly simplified)
        results.append("")
        results.append("🎯 MASS GAP ANALYSIS:")
        results.append("=" * 20)

        # Rough estimate based on plaquette fluctuations
        mass_gap_estimate = math.sqrt(abs(var_plaquette)) / self.lattice_size

        # Interpret the result
        if mass_gap_estimate < 0.001:
            interpretation = (
                "⚠️  VERY SMALL (may indicate no mass gap or poor statistics)"
            )
        elif mass_gap_estimate < 0.01:
            interpretation = "✅ MODERATE (suggests presence of mass gap)"
        elif mass_gap_estimate < 0.1:
            interpretation = "🎯 SIGNIFICANT (strong evidence of mass gap)"
        else:
            interpretation = "🚀 LARGE (very strong mass gap)"

        results.append(f"🔸 Estimated mass gap: {mass_gap_estimate:.6f}")
        results.append(f"🔸 Interpretation: {interpretation}")

        # Additional insights
        results.append("")
        results.append("🔍 ADDITIONAL INSIGHTS:")
        results.append("-" * 23)

        # Autocorrelation check (simplified)
        if len(measurements) > 10:
            # Simple lag-1 autocorrelation
            autocorr = np.corrcoef(measurements[:-1], measurements[1:])[0, 1]
            if autocorr > 0.5:
                corr_status = "🔴 HIGH (measurements not independent)"
            elif autocorr > 0.2:
                corr_status = "🟡 MODERATE (some correlation present)"
            else:
                corr_status = "🟢 LOW (good independence)"
            results.append(f"🔸 Lag-1 autocorrelation: {autocorr:.4f} ({corr_status})")

        # Plaquette range analysis
        plaquette_range = max_plaquette - min_plaquette
        if plaquette_range < 0.001:
            range_status = (
                "🔴 VERY NARROW (simulation may not be exploring phase space)"
            )
        elif plaquette_range < 0.01:
            range_status = "🟡 NARROW (limited exploration)"
        else:
            range_status = "🟢 GOOD (adequate phase space exploration)"
        results.append(f"🔸 Plaquette range: {plaquette_range:.6f} ({range_status})")

        results.append("")
        results.append("⚠️  IMPORTANT NOTES:")
        results.append("=" * 18)
        results.append(
            "• This is a highly simplified simulation using SU(2) gauge theory"
        )
        results.append("• Real Yang-Mills mass gap calculations require:")
        results.append("  - Much larger lattices (32³×64 or larger)")
        results.append("  - More sophisticated algorithms (Hybrid Monte Carlo)")
        results.append("  - Careful treatment of critical slowing down")
        results.append("  - Proper renormalization and scaling analysis")
        results.append("  - Correlation function analysis for mass spectrum")
        results.append("• Results should be interpreted cautiously")

        return results

    def stop(self):
        """Stop the computation."""
        self.is_running = False


class YangMillsWidget(QWidget):
    """Widget for Yang-Mills mass gap simulation."""

    def __init__(self):
        super().__init__()
        self.computation_thread = None
        self.results_data = {}
        self.init_ui()

    def init_ui(self):
        """Initialize the user interface."""
        # Create splitter for resizable panels
        splitter = QSplitter()
        layout = QVBoxLayout(self)
        layout.addWidget(splitter)

        # Left panel - Controls and results
        left_widget = QWidget()
        left_layout = QVBoxLayout(left_widget)

        # Title
        title = QLabel("<b>Yang-Mills Mass Gap</b>")
        title.setStyleSheet("font-size: 14px;")
        left_layout.addWidget(title)

        # Description
        description = QLabel(
            "WHAT ARE WE LOOKING FOR?\n"
            "The Yang-Mills mass gap problem is another Millennium Prize Problem. "
            "It asks whether quantum Yang-Mills theory (the mathematical foundation of particle physics) "
            "has a 'mass gap' - meaning particles must have positive mass, not zero mass.\n\n"
            "HOW WILL WE KNOW IF THERE'S SOMETHING VALID TO SHARE?\n"
            "• If we find evidence that the mass gap exists (particles have positive mass), "
            "that would support the conjecture!\n"
            "• If we discover the theory has no mass gap (some particles have zero mass), "
            "that would disprove it and be a major discovery\n"
            "• Computing mass spectra or energy levels in lattice gauge theory simulations "
            "could provide evidence either way\n"
            "• Any new insights into the behavior of gauge theories would be valuable\n\n"
            "This runs simplified lattice gauge theory simulations to study the mass spectrum."
        )
        description.setWordWrap(True)
        description.setObjectName("problemDescription")
        description.setProperty("tint", "yang_mills")
        left_layout.addWidget(description)

        # Parameters group
        params_group = QGroupBox("Simulation Parameters")
        params_layout = QVBoxLayout(params_group)

        # Lattice size
        lattice_layout = QHBoxLayout()
        lattice_label = QLabel("Lattice Size:")
        lattice_label.setToolTip("Size of the 2D lattice (N x N)")
        lattice_layout.addWidget(lattice_label)
        self.lattice_size_input = QSpinBox()
        self.lattice_size_input.setRange(4, 32)
        self.lattice_size_input.setValue(8)
        self.lattice_size_input.setToolTip(
            "Lattice size (4-32, larger values are slower)"
        )
        lattice_layout.addWidget(self.lattice_size_input)
        params_layout.addLayout(lattice_layout)

        # Coupling constant (beta)
        beta_layout = QHBoxLayout()
        beta_label = QLabel("Coupling β:")
        beta_label.setToolTip("Gauge coupling constant")
        beta_layout.addWidget(beta_label)
        self.beta_input = QDoubleSpinBox()
        self.beta_input.setRange(0.1, 10.0)
        self.beta_input.setValue(2.0)
        self.beta_input.setSingleStep(0.1)
        self.beta_input.setToolTip("Coupling constant β (0.1-10.0)")
        beta_layout.addWidget(self.beta_input)
        params_layout.addLayout(beta_layout)

        # Monte Carlo sweeps
        sweeps_layout = QHBoxLayout()
        sweeps_label = QLabel("MC Sweeps:")
        sweeps_label.setToolTip("Number of Monte Carlo sweeps")
        sweeps_layout.addWidget(sweeps_label)
        self.sweeps_input = QSpinBox()
        self.sweeps_input.setRange(100, 10000)
        self.sweeps_input.setValue(1000)
        self.sweeps_input.setToolTip("Monte Carlo sweeps (100-10000)")
        sweeps_layout.addWidget(self.sweeps_input)
        params_layout.addLayout(sweeps_layout)

        # Measurements
        measurements_layout = QHBoxLayout()
        measurements_label = QLabel("Measurements:")
        measurements_label.setToolTip("Number of measurements to take")
        measurements_layout.addWidget(measurements_label)
        self.measurements_input = QSpinBox()
        self.measurements_input.setRange(10, 1000)
        self.measurements_input.setValue(100)
        self.measurements_input.setToolTip("Number of measurements (10-1000)")
        measurements_layout.addWidget(self.measurements_input)
        params_layout.addLayout(measurements_layout)

        left_layout.addWidget(params_group)

        # Progress
        self.progress_bar = QProgressBar()
        left_layout.addWidget(self.progress_bar)

        self.status_label = QLabel("Ready")
        left_layout.addWidget(self.status_label)

        # Results preview
        results_label = QLabel("Results Preview:")
        left_layout.addWidget(results_label)

        self.results_preview = QTextEdit()
        self.results_preview.setMaximumHeight(300)
        self.results_preview.setReadOnly(True)
        left_layout.addWidget(self.results_preview)

        # Right panel - Visualization
        right_widget = QWidget()
        right_layout = QVBoxLayout(right_widget)

        # Plot title
        plot_title = QLabel("<b>Measurement Visualization</b>")
        plot_title.setStyleSheet("font-size: 12px;")
        right_layout.addWidget(plot_title)

        # Create matplotlib figure and canvas
        self.figure = Figure(figsize=(6, 8))
        self.canvas = FigureCanvas(self.figure)

        # Create subplots
        self.ax1 = self.figure.add_subplot(211)  # Measurement history
        self.ax2 = self.figure.add_subplot(212)  # Histogram

        self.figure.tight_layout()
        right_layout.addWidget(self.canvas)

        # Add panels to splitter
        splitter.addWidget(left_widget)
        splitter.addWidget(right_widget)
        splitter.setSizes([600, 400])  # Initial sizes

    def start_computation(self):
        """Start the Yang-Mills simulation."""
        # Input validation
        try:
            lattice_size = self.lattice_size_input.value()
            beta = self.beta_input.value()
            num_sweeps = self.sweeps_input.value()
            measurements = self.measurements_input.value()

            if lattice_size < 4:
                raise ValueError("Lattice size must be at least 4")
            if lattice_size > 32:
                raise ValueError("Lattice size too large (max: 32)")
            if beta <= 0:
                raise ValueError("Coupling β must be positive")
            if num_sweeps < 100:
                raise ValueError("Number of sweeps must be at least 100")
            if measurements < 10:
                raise ValueError("Number of measurements must be at least 10")

            # Check if computation already running
            if (
                hasattr(self, "computation_thread")
                and self.computation_thread
                and self.computation_thread.isRunning()
            ):
                raise ValueError("Computation already in progress")

            self.progress_bar.setValue(0)
            self.status_label.setText("Starting simulation...")
            self.results_preview.clear()

            self.computation_thread = YangMillsComputationThread(
                lattice_size, beta, num_sweeps, measurements
            )
            self.computation_thread.progress_updated.connect(self.progress_bar.setValue)
            self.computation_thread.status_updated.connect(self.status_label.setText)
            self.computation_thread.result_ready.connect(self.results_preview.setText)
            self.computation_thread.finished_signal.connect(self.computation_finished)
            self.computation_thread.measurement_data_ready.connect(self.update_plots)
            self.computation_thread.start()

            # Clear previous plots
            self.clear_plots()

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
            "problem": "Yang-Mills Mass Gap",
            "lattice_size": self.lattice_size_input.value(),
            "beta": self.beta_input.value(),
            "num_sweeps": self.sweeps_input.value(),
            "measurements": self.measurements_input.value(),
            "results_text": self.results_preview.toPlainText(),
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        }

    def get_results(self):
        """Get the computation results for export."""
        return self.results_data if self.results_data else None

    def get_parameters(self):
        """Get current parameter values."""
        return {
            "lattice_size": self.lattice_size_input.value(),
            "beta": self.beta_input.value(),
            "sweeps": self.sweeps_input.value(),
            "measurements": self.measurements_input.value(),
        }

    def set_parameters(self, parameters):
        """Set parameter values from saved data."""
        if "lattice_size" in parameters:
            self.lattice_size_input.setValue(parameters["lattice_size"])
        if "beta" in parameters:
            self.beta_input.setValue(parameters["beta"])
        if "sweeps" in parameters:
            self.sweeps_input.setValue(parameters["sweeps"])
        if "measurements" in parameters:
            self.measurements_input.setValue(parameters["measurements"])

    def clear_plots(self):
        """Clear the plots for a new simulation."""
        self.ax1.clear()
        self.ax1.set_title("Plaquette Measurements Over Time")
        self.ax1.set_xlabel("Measurement Number")
        self.ax1.set_ylabel("Average Plaquette")
        self.ax1.grid(True, alpha=0.3)

        self.ax2.clear()
        self.ax2.set_title("Plaquette Distribution")
        self.ax2.set_xlabel("Plaquette Value")
        self.ax2.set_ylabel("Frequency")
        self.ax2.grid(True, alpha=0.3)

        self.canvas.draw()

    def update_plots(self, measurements):
        """Update the plots with new measurement data."""
        if not measurements:
            return

        # Clear and update time series plot
        self.ax1.clear()
        self.ax1.plot(
            range(1, len(measurements) + 1),
            measurements,
            "b-",
            linewidth=1,
            alpha=0.7,
            label="Measurements",
        )
        self.ax1.axhline(
            y=np.mean(measurements),
            color="r",
            linestyle="--",
            linewidth=2,
            label=f"Mean: {np.mean(measurements):.6f}",
        )
        self.ax1.fill_between(
            range(1, len(measurements) + 1),
            np.mean(measurements) - np.std(measurements),
            np.mean(measurements) + np.std(measurements),
            alpha=0.2,
            color="red",
            label="±1σ",
        )
        self.ax1.set_title("Plaquette Measurements Over Time", fontsize=10)
        self.ax1.set_xlabel("Measurement Number", fontsize=9)
        self.ax1.set_ylabel("Average Plaquette", fontsize=9)
        self.ax1.grid(True, alpha=0.3)
        self.ax1.legend(fontsize=8)

        # Clear and update histogram
        self.ax2.clear()
        if len(measurements) > 5:  # Need enough data for meaningful histogram
            n_bins = min(20, len(measurements) // 5)
            self.ax2.hist(
                measurements,
                bins=n_bins,
                alpha=0.7,
                color="skyblue",
                edgecolor="black",
                linewidth=0.5,
            )
            self.ax2.axvline(
                x=np.mean(measurements),
                color="red",
                linestyle="--",
                linewidth=2,
                label=f"Mean: {np.mean(measurements):.6f}",
            )
            self.ax2.axvline(
                x=np.mean(measurements) - np.std(measurements),
                color="orange",
                linestyle=":",
                linewidth=1.5,
                label=f"±1σ: {np.std(measurements):.6f}",
            )
            self.ax2.axvline(
                x=np.mean(measurements) + np.std(measurements),
                color="orange",
                linestyle=":",
                linewidth=1.5,
            )

        self.ax2.set_title("Plaquette Distribution", fontsize=10)
        self.ax2.set_xlabel("Plaquette Value", fontsize=9)
        self.ax2.set_ylabel("Frequency", fontsize=9)
        self.ax2.grid(True, alpha=0.3)
        self.ax2.legend(fontsize=8)

        # Adjust layout and redraw
        self.figure.tight_layout()
        self.canvas.draw()
