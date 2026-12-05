#!/usr/bin/env python3
"""
Landau's Problems Implementation
Four famous unsolved problems in number theory proposed by Edmund Landau in 1912.
"""

import math
import time

import numpy as np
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
    QSpinBox,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

from utils.thread_guard import guard_run


class LandauComputationThread(QThread):
    """Thread for Landau's problems computations."""

    progress_updated = pyqtSignal(int)
    result_ready = pyqtSignal(str)
    status_updated = pyqtSignal(str)
    finished_signal = pyqtSignal()

    def __init__(self, problem_number, max_value, precision):
        super().__init__()
        self.problem_number = problem_number
        self.max_value = max_value
        self.precision = precision
        self.is_running = True
        self.start_time = None

    @guard_run
    def run(self):
        """Run the Landau's problem computation."""
        self.start_time = time.time()

        results = []
        results.append("Landau's Problems - Number Theory")
        results.append("=" * 45)
        results.append(f"Problem {self.problem_number}")
        results.append(f"Max value: {self.max_value}")
        results.append(f"Precision: {self.precision}")
        results.append("")

        try:
            self.status_updated.emit("Starting computation...")
            result = self.solve_problem()
            results.extend(result)

        except Exception as e:
            results.append(f"Error during computation: {str(e)}")

        end_time = time.time()
        computation_time = end_time - self.start_time

        results.append("")
        results.append(f"Computation completed in {computation_time:.2f} seconds")

        self.result_ready.emit("\n".join(results))
        self.finished_signal.emit()

    def solve_problem(self):
        """Solve the selected Landau's problem."""
        problem_solvers = {
            1: self.solve_problem_1,  # Goldbach's conjecture
            2: self.solve_problem_2,  # Twin prime conjecture
            3: self.solve_problem_3,  # Legendre's conjecture
            4: self.solve_problem_4,  # Primes of form n² + 1
        }

        if self.problem_number in problem_solvers:
            return problem_solvers[self.problem_number]()
        else:
            return [f"Problem {self.problem_number} not implemented yet."]

    def solve_problem_1(self):
        """Problem 1: Goldbach's conjecture"""
        results = []
        results.append("Problem 1: Goldbach's Conjecture")
        results.append("-" * 35)
        results.append("Every even integer greater than 2 can be expressed")
        results.append("as the sum of two prime numbers.")
        results.append("")
        results.append("This conjecture was proposed in 1742 and remains unproven.")
        results.append("")
        results.append("Implementation: Verification for even numbers up to limit")
        results.append("")

        self.status_updated.emit("Testing Goldbach's conjecture...")

        # Generate primes up to max_value
        primes = self.sieve_of_eratosthenes(self.max_value)

        # Test Goldbach conjecture for even numbers from 4 to max_value
        verified_count = 0
        failed_numbers = []

        for n in range(4, self.max_value + 1, 2):
            if not self.is_running:
                break

            found = False
            for p in primes:
                if p > n // 2:  # Optimization: p can't be larger than n/2
                    break
                if (n - p) in primes:
                    found = True
                    break

            if found:
                verified_count += 1
            else:
                failed_numbers.append(n)

            # Update progress
            if n % 1000 == 0:
                progress = int((n / self.max_value) * 100)
                self.progress_updated.emit(progress)

        results.append("Goldbach Conjecture Verification:")
        results.append("")
        results.append(f"Range tested: 4 to {self.max_value}")
        results.append(f"Even numbers verified: {verified_count}")
        results.append(
            f"Total even numbers tested: {len(range(4, self.max_value + 1, 2))}"
        )

        if failed_numbers:
            results.append(
                f"Failed numbers: {failed_numbers[:10]}..."
            )  # Show first 10 failures
        else:
            results.append("All even numbers verified ✓")

        results.append("")
        results.append("Examples of Goldbach partitions:")
        for n in [10, 20, 30, 50, 100][:5]:  # Show first 5 examples
            if n <= self.max_value:
                partitions = []
                for p in primes:
                    if p > n // 2:
                        break
                    if (n - p) in primes:
                        partitions.append(f"{p}+{n-p}")
                        if len(partitions) >= 3:  # Show up to 3 partitions per number
                            break
                if partitions:
                    results.append(f"{n} = {', '.join(partitions)}")

        results.append("")
        results.append("Note: Goldbach's conjecture has been verified for all")
        results.append("even numbers up to about 4 × 10^18, but remains unproven.")

        return results

    def solve_problem_2(self):
        """Problem 2: Twin prime conjecture"""
        results = []
        results.append("Problem 2: Twin Prime Conjecture")
        results.append("-" * 35)
        results.append("There are infinitely many pairs of prime numbers")
        results.append("that differ by 2 (twin primes).")
        results.append("")
        results.append("Examples: (3,5), (5,7), (11,13), (17,19), (29,31), ...")
        results.append("")
        results.append("Implementation: Search for twin primes up to limit")
        results.append("")

        self.status_updated.emit("Searching for twin primes...")

        # Generate primes up to max_value
        primes = self.sieve_of_eratosthenes(self.max_value)

        # Find twin primes
        twin_primes = []
        for i in range(len(primes) - 1):
            if primes[i + 1] - primes[i] == 2:
                twin_primes.append((primes[i], primes[i + 1]))

        results.append("Twin Prime Analysis:")
        results.append("")
        results.append(f"Primes found up to {self.max_value}: {len(primes)}")
        results.append(f"Twin prime pairs found: {len(twin_primes)}")

        if twin_primes:
            results.append("")
            results.append("Twin prime pairs:")
            for pair in twin_primes[:20]:  # Show first 20 pairs
                results.append(f"  {pair[0]}, {pair[1]}")

            if len(twin_primes) > 20:
                results.append(f"  ... and {len(twin_primes) - 20} more pairs")

        # Calculate density statistics
        if len(primes) > 1:
            density = len(twin_primes) / len(primes) * 100
            results.append("")
            results.append(f"Twin prime density: {density:.2f}% of all primes")

        results.append("")
        results.append(
            "Note: The largest known twin prime pair has over 100,000 digits."
        )
        results.append(
            "The twin prime conjecture remains unproven, though it is widely"
        )
        results.append("believed to be true. Zhang (2013) proved there are infinitely")
        results.append("many prime pairs differing by at most 70,000,000.")

        return results

    def solve_problem_3(self):
        """Problem 3: Legendre's conjecture"""
        results = []
        results.append("Problem 3: Legendre's Conjecture")
        results.append("-" * 35)
        results.append("There is always at least one prime number between")
        results.append("any two consecutive perfect squares.")
        results.append("")
        results.append("In other words: For any integer n > 0, there exists")
        results.append("a prime p such that n² < p < (n+1)².")
        results.append("")
        results.append("Implementation: Verification between consecutive squares")
        results.append("")

        self.status_updated.emit("Testing Legendre's conjecture...")

        # Generate primes up to max_value²
        max_square = int(math.sqrt(self.max_value)) + 1
        primes = self.sieve_of_eratosthenes(self.max_value)

        # Test Legendre's conjecture for n from 1 to max_square
        verified_intervals = 0
        failed_intervals = []

        for n in range(1, max_square):
            if not self.is_running:
                break

            lower = n * n
            upper = (n + 1) * (n + 1)

            # Find primes in (n², (n+1)²)
            primes_in_interval = [p for p in primes if lower < p < upper]

            if primes_in_interval:
                verified_intervals += 1
            else:
                failed_intervals.append((n, lower, upper))

            # Update progress
            if n % 10 == 0:
                progress = int((n / max_square) * 100)
                self.progress_updated.emit(progress)

        results.append("Legendre's Conjecture Verification:")
        results.append("")
        results.append(f"Intervals tested: n = 1 to {max_square - 1}")
        results.append(f"Intervals with primes: {verified_intervals}")
        results.append(f"Total intervals tested: {max_square - 1}")

        if failed_intervals:
            results.append(f"Failed intervals: {len(failed_intervals)}")
            for n, lower, upper in failed_intervals[:5]:  # Show first 5 failures
                results.append(f"  n={n}: No primes between {lower} and {upper}")
        else:
            results.append("All intervals verified ✓")

        results.append("")
        results.append("Examples of primes between consecutive squares:")
        for n in range(1, min(6, max_square)):  # Show first few examples
            lower = n * n
            upper = (n + 1) * (n + 1)
            primes_in_interval = [p for p in primes if lower < p < upper][
                :3
            ]  # Show up to 3 primes
            if primes_in_interval:
                results.append(
                    f"n={n}: {lower} < {', '.join(map(str, primes_in_interval))} < {upper}"
                )

        results.append("")
        results.append("Note: Legendre's conjecture has been verified for n up to")
        results.append("about 10^6, but remains unproven. It is implied by the")
        results.append("more general conjecture that the prime gaps are bounded.")

        return results

    def solve_problem_4(self):
        """Problem 4: Primes of the form n² + 1"""
        results = []
        results.append("Problem 4: Primes of the Form n² + 1")
        results.append("-" * 35)
        results.append("Are there infinitely many primes of the form n² + 1?")
        results.append("")
        results.append("This is the fourth of Landau's four problems.")
        results.append("Known primes of this form include: 2, 5, 17, 37, 101, 197, ...")
        results.append("")
        results.append("Implementation: Search for primes of form n² + 1")
        results.append("")

        self.status_updated.emit("Searching for n² + 1 primes...")

        # Test n from 1 to sqrt(max_value)
        max_n = int(math.sqrt(self.max_value)) + 1

        found_primes = []
        for n in range(1, max_n):
            if not self.is_running:
                break

            candidate = n * n + 1

            if candidate > self.max_value:
                break

            if self.is_prime(candidate):
                found_primes.append((n, candidate))

            # Update progress
            if n % 100 == 0:
                progress = int((n / max_n) * 100)
                self.progress_updated.emit(progress)

        results.append("Primes of Form n² + 1:")
        results.append("")
        results.append(f"Range tested: n = 1 to {max_n - 1}")
        results.append(f"Primes found: {len(found_primes)}")

        if found_primes:
            results.append("")
            results.append("Found primes:")
            for n, prime in found_primes[:20]:  # Show first 20
                results.append(f"  n = {n}: {n}² + 1 = {prime}")

            if len(found_primes) > 20:
                results.append(f"  ... and {len(found_primes) - 20} more")

        # Analyze the distribution
        if len(found_primes) > 1:
            ns = [n for n, p in found_primes]
            avg_gap = np.mean(np.diff(ns))
            results.append("")
            results.append(f"Average gap between n values: {avg_gap:.2f}")

        results.append("")
        results.append("Note: It is not known whether there are infinitely many")
        results.append("primes of the form n² + 1. The largest known such prime")
        results.append("has thousands of digits. This problem remains open.")

        return results

    def sieve_of_eratosthenes(self, limit):
        """Generate primes up to limit using Sieve of Eratosthenes."""
        if limit < 2:
            return []

        sieve = [True] * (limit + 1)
        sieve[0] = sieve[1] = False

        for i in range(2, int(math.sqrt(limit)) + 1):
            if sieve[i]:
                for j in range(i * i, limit + 1, i):
                    sieve[j] = False

        return [i for i in range(2, limit + 1) if sieve[i]]

    def is_prime(self, n):
        """Check if a number is prime."""
        if n < 2:
            return False
        if n == 2:
            return True
        if n % 2 == 0:
            return False

        for i in range(3, int(math.sqrt(n)) + 1, 2):
            if n % i == 0:
                return False

        return True

    def stop(self):
        """Stop the computation."""
        self.is_running = False


class LandauProblemsWidget(QWidget):
    """Widget for Landau's problems computations."""

    def __init__(self):
        super().__init__()
        self.computation_thread = None
        self.results_data = {}
        self.init_ui()

    def init_ui(self):
        """Initialize the user interface."""
        layout = QVBoxLayout(self)

        # Title
        title = QLabel("<b>Landau's Problems</b>")
        title.setStyleSheet("font-size: 14px;")
        layout.addWidget(title)

        # Description
        description = QLabel(
            "Four famous unsolved problems in number theory proposed by Edmund Landau in 1912. "
            "These include Goldbach's conjecture, the twin prime conjecture, Legendre's conjecture, "
            "and the question of whether there are infinitely many primes of the form n² + 1."
        )
        description.setWordWrap(True)
        layout.addWidget(description)

        # Parameters group
        params_group = QGroupBox("Computation Parameters")
        params_layout = QVBoxLayout(params_group)

        # Problem selection
        problem_layout = QHBoxLayout()
        problem_label = QLabel("Problem Number:")
        problem_label.setToolTip("Select which of Landau's 4 problems to solve (1-4)")
        problem_layout.addWidget(problem_label)
        self.problem_input = QSpinBox()
        self.problem_input.setRange(1, 4)
        self.problem_input.setValue(1)
        self.problem_input.setToolTip("Problem number (1-4)")
        problem_layout.addWidget(self.problem_input)
        params_layout.addLayout(problem_layout)

        # Max value
        max_layout = QHBoxLayout()
        max_label = QLabel("Max Value:")
        max_label.setToolTip("Maximum value for computations")
        max_layout.addWidget(max_label)
        self.max_input = QSpinBox()
        self.max_input.setRange(100, 1000000)
        self.max_input.setValue(10000)
        self.max_input.setToolTip("Maximum value (100-1,000,000)")
        max_layout.addWidget(self.max_input)
        params_layout.addLayout(max_layout)

        # Precision
        precision_layout = QHBoxLayout()
        precision_label = QLabel("Precision:")
        precision_label.setToolTip("Numerical precision for computations")
        precision_layout.addWidget(precision_label)
        self.precision_input = QSpinBox()
        self.precision_input.setRange(10, 100)
        self.precision_input.setValue(50)
        self.precision_input.setToolTip("Numerical precision (10-100 decimal places)")
        precision_layout.addWidget(self.precision_input)
        params_layout.addLayout(precision_layout)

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
        """Start the Landau's problem computation."""
        # Input validation
        try:
            problem_number = self.problem_input.value()
            max_value = self.max_input.value()
            precision = self.precision_input.value()

            if problem_number < 1 or problem_number > 4:
                raise ValueError("Problem number must be between 1 and 4")
            if max_value < 100:
                raise ValueError("Max value too small (min: 100)")
            if max_value > 1000000:
                raise ValueError("Max value too large (max: 1,000,000)")
            if precision < 10:
                raise ValueError("Precision too low (min: 10)")

            # Check if computation already running
            if (
                hasattr(self, "computation_thread")
                and self.computation_thread
                and self.computation_thread.isRunning()
            ):
                raise ValueError("Computation already in progress")

            self.progress_bar.setValue(0)
            self.status_label.setText("Starting computation...")
            self.results_preview.clear()

            self.computation_thread = LandauComputationThread(
                problem_number, max_value, precision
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
            "problem": f"Landau's Problem {self.problem_input.value()}",
            "problem_number": self.problem_input.value(),
            "max_value": self.max_input.value(),
            "precision": self.precision_input.value(),
            "results_text": self.results_preview.toPlainText(),
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        }

    def get_results(self):
        """Get the computation results for export."""
        return self.results_data if self.results_data else None

    def get_parameters(self):
        """Get current parameter values."""
        return {
            "problem_number": self.problem_input.value(),
            "max_value": self.max_input.value(),
            "precision": self.precision_input.value(),
        }

    def set_parameters(self, parameters):
        """Set parameter values from saved data."""
        if "problem_number" in parameters:
            self.problem_input.setValue(parameters["problem_number"])
        if "max_value" in parameters:
            self.max_input.setValue(parameters["max_value"])
        if "precision" in parameters:
            self.precision_input.setValue(parameters["precision"])
