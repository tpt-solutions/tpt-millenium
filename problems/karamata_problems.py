#!/usr/bin/env python3
"""
Karamata's Problems Implementation
Selected problems and conjectures from Jovan Karamata's work in analytic number theory.
"""

import math
import time

import mpmath as mp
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


class KaramataComputationThread(QThread):
    """Thread for Karamata's problems computations."""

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

        # Set mpmath precision
        mp.mp.dps = self.precision

    @guard_run
    def run(self):
        """Run the Karamata's problem computation."""
        self.start_time = time.time()

        results = []
        results.append("Karamata's Problems - Analytic Number Theory")
        results.append("=" * 55)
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
        """Solve the selected Karamata's problem."""
        problem_solvers = {
            1: self.solve_problem_1,  # Prime number theorem verification
            2: self.solve_problem_2,  # Riemann zeta function zeros
            3: self.solve_problem_3,  # Mertens' theorems
            4: self.solve_problem_4,  # Chebyshev's bias
            5: self.solve_problem_5,  # Distribution of prime gaps
            6: self.solve_problem_6,  # Karamata's Tauberian theorems
        }

        if self.problem_number in problem_solvers:
            return problem_solvers[self.problem_number]()
        else:
            return [f"Problem {self.problem_number} not implemented yet."]

    def solve_problem_1(self):
        """Problem 1: Prime Number Theorem verification"""
        results = []
        results.append("Problem 1: Prime Number Theorem")
        results.append("-" * 35)
        results.append("π(x) ~ x/ln(x) as x → ∞")
        results.append("")
        results.append("The prime number theorem gives the asymptotic distribution")
        results.append("of prime numbers. Karamata worked extensively on related")
        results.append("Tauberian theorems and analytic number theory.")
        results.append("")
        results.append("Implementation: Comparison of π(x) with x/ln(x)")
        results.append("")

        self.status_updated.emit("Computing prime counting function...")

        # Generate primes up to max_value
        primes = self.sieve_of_eratosthenes(self.max_value)

        # Compute π(x) and x/ln(x) for various x
        test_points = []
        for i in range(1, int(math.log10(self.max_value)) + 1):
            x = 10**i
            if x <= self.max_value:
                pi_x = sum(1 for p in primes if p <= x)
                li_x = x / math.log(x) if x > 1 else 0
                ratio = pi_x / li_x if li_x > 0 else 0
                test_points.append((x, pi_x, li_x, ratio))

        results.append("Prime Number Theorem Verification:")
        results.append("")
        results.append("x        π(x)      x/ln(x)   π(x)/(x/ln(x))")
        results.append("-" * 45)

        for x, pi_x, li_x, ratio in test_points:
            results.append("8")

        results.append("")
        results.append("The ratio π(x)/(x/ln(x)) should approach 1 as x increases.")
        results.append("This is a consequence of the prime number theorem.")

        # Compute the logarithmic integral for better approximation
        results.append("")
        results.append("Using the logarithmic integral li(x) for better approximation:")
        results.append("")

        for x, pi_x, li_x, ratio in test_points[-3:]:  # Show last 3 points
            li_x_integral = float(mp.li(x))
            ratio_li = pi_x / li_x_integral if li_x_integral > 0 else 0
            results.append("8")

        results.append("")
        results.append("Note: The logarithmic integral li(x) provides a better")
        results.append("approximation than x/ln(x). The prime number theorem")
        results.append(
            "was proved independently by Hadamard and de la Vallée-Poussin in 1896."
        )

        return results

    def solve_problem_2(self):
        """Problem 2: Riemann zeta function zeros"""
        results = []
        results.append("Problem 2: Riemann Zeta Function Zeros")
        results.append("-" * 40)
        results.append("Investigation of zeros of the Riemann zeta function.")
        results.append("")
        results.append("The Riemann hypothesis states that all non-trivial zeros")
        results.append("of ζ(s) lie on the critical line Re(s) = 1/2.")
        results.append("")
        results.append("Implementation: Search for zeta function zeros")
        results.append("")

        self.status_updated.emit("Searching for zeta zeros...")

        # Search for zeros in the critical strip 0 < Re(s) < 1
        # We'll use a simple method to find zeros numerically

        zeros_found = []
        search_points = 100  # Number of test points per imaginary part

        for n in range(
            1, min(20, self.max_value // 1000 + 1)
        ):  # Search up to t = max_value/1000
            if not self.is_running:
                break

            t = n * 2 * math.pi  # Search along lines Re(s) = 1/2

            # Check for sign changes of zeta(1/2 + it)
            s1 = complex(0.5, t)
            s2 = complex(0.5, t + 0.01)

            try:
                z1 = complex(mp.zeta(s1))
                z2 = complex(mp.zeta(s2))

                # Check if there's a zero between s1 and s2
                if z1.real * z2.real < 0 or z1.imag * z2.imag < 0:
                    # Refine the zero location using bisection
                    zero = self.find_zero_bisection(0.5, t, t + 0.01)
                    if zero:
                        zeros_found.append(zero)

            except:
                continue

            if n % 5 == 0:
                progress = int((n / 20) * 100)
                self.progress_updated.emit(progress)

        results.append("Riemann Zeta Function Zeros Search:")
        results.append("")
        results.append(
            f"Search range: t = 0 to {min(40, self.max_value // 1000 * 2 * math.pi):.1f}"
        )
        results.append(f"Zeros found on critical line: {len(zeros_found)}")

        if zeros_found:
            results.append("")
            results.append("Zeros found (first 10):")
            for i, zero in enumerate(zeros_found[:10]):
                results.append(f"  Zero {i+1}: {zero.real:.6f} + {zero.imag:.6f}i")

        results.append("")
        results.append("Known first few zeros of ζ(s):")
        results.append("  1/2 + 14.134725i")
        results.append("  1/2 + 21.022040i")
        results.append("  1/2 + 25.010857i")
        results.append("  1/2 + 30.424876i")
        results.append("  1/2 + 32.935062i")
        results.append("")
        results.append("Note: All known non-trivial zeros lie on the critical line,")
        results.append("but the Riemann hypothesis remains unproven. Karamata")
        results.append("contributed to the theory of the zeta function and related")
        results.append("Tauberian theorems.")

        return results

    def solve_problem_3(self):
        """Problem 3: Mertens' theorems"""
        results = []
        results.append("Problem 3: Mertens' Theorems")
        results.append("-" * 30)
        results.append("Asymptotic behavior of products over primes.")
        results.append("")
        results.append("Mertens' theorems give asymptotics for ∏_{p≤x} (1 - 1/p)")
        results.append("and related products. Karamata generalized these results.")
        results.append("")
        results.append("Implementation: Mertens product computation")
        results.append("")

        self.status_updated.emit("Computing Mertens products...")

        # Generate primes up to max_value
        primes = self.sieve_of_eratosthenes(self.max_value)

        # Compute Mertens function M(x) = ∑_{k=1}^x μ(k)
        mertens_values = self.compute_mertens_function(min(self.max_value, 10000))

        # Compute the Mertens product ∏_{p≤x} (1 - 1/p)
        mertens_products = []
        current_product = 1.0

        for i, p in enumerate(primes):
            if p > self.max_value:
                break

            current_product *= 1.0 - 1.0 / p

            if i % 10 == 0:  # Record every 10th prime
                mertens_products.append((p, current_product))

        results.append("Mertens' Theorems Analysis:")
        results.append("")
        results.append("Mertens' First Theorem:")
        results.append("∏_{p≤x} (1 - 1/p) ∼ e^{-γ}/ln(x) as x → ∞")
        results.append("")
        results.append("Product values:")

        for p, product in mertens_products[-10:]:  # Show last 10 values
            expected = math.exp(-0.57721566490153286) / math.log(p)  # e^{-γ}/ln(x)
            ratio = product / expected if expected > 0 else 0
            results.append("6")

        results.append("")
        results.append("Mertens' Second Theorem:")
        results.append("∑_{p≤x} ln(p)/p = ln(x) + M + o(1)")
        results.append("where M is the Meissel-Mertens constant.")
        results.append("")
        results.append("Note: Mertens' theorems provide important asymptotic")
        results.append("results in analytic number theory. Karamata extended")
        results.append("these results to more general settings.")

        return results

    def solve_problem_4(self):
        """Problem 4: Chebyshev's bias"""
        results = []
        results.append("Problem 4: Chebyshev's Bias")
        results.append("-" * 30)
        results.append("Asymmetry in the distribution of primes in residue classes.")
        results.append("")
        results.append("Chebyshev observed that there seem to be more primes")
        results.append("of the form 4k+3 than 4k+1. This bias remains unexplained.")
        results.append("")
        results.append("Implementation: Prime distribution analysis")
        results.append("")

        self.status_updated.emit("Analyzing prime distribution...")

        # Generate primes up to max_value
        primes = [
            p for p in self.sieve_of_eratosthenes(self.max_value) if p > 2
        ]  # Exclude 2

        # Count primes in different residue classes modulo 4
        mod4_counts = {1: 0, 3: 0}

        for p in primes:
            mod4_counts[p % 4] += 1

        total_primes = len(primes)
        mod1_percent = (mod4_counts[1] / total_primes * 100) if total_primes > 0 else 0
        mod3_percent = (mod4_counts[3] / total_primes * 100) if total_primes > 0 else 0

        results.append("Chebyshev's Bias Analysis:")
        results.append("")
        results.append(f"Primes analyzed: {total_primes} (excluding 2)")
        results.append(f"Primes ≡ 1 mod 4: {mod4_counts[1]} ({mod1_percent:.2f}%)")
        results.append(f"Primes ≡ 3 mod 4: {mod4_counts[3]} ({mod3_percent:.2f}%)")
        results.append(f"Bias: {mod4_counts[3] - mod4_counts[1]} more primes ≡ 3 mod 4")

        # Analyze the bias as a function of x
        bias_values = []
        cumulative_mod1 = 0
        cumulative_mod3 = 0

        for i, p in enumerate(primes):
            if p % 4 == 1:
                cumulative_mod1 += 1
            elif p % 4 == 3:
                cumulative_mod3 += 1

            if i % 100 == 0 and i > 0:  # Record every 100 primes
                bias = cumulative_mod3 - cumulative_mod1
                bias_values.append((p, bias))

        results.append("")
        results.append("Bias evolution (every 100th prime):")
        for p, bias in bias_values[-10:]:  # Show last 10 values
            results.append(f"  At p={p}: bias = {bias}")

        results.append("")
        results.append("Note: Chebyshev's bias refers to the observed excess")
        results.append("of primes congruent to 3 modulo 4. While the bias")
        results.append("is well-documented, no satisfactory explanation exists.")
        results.append(
            "Karamata contributed to the analytic theory related to this phenomenon."
        )

        return results

    def solve_problem_5(self):
        """Problem 5: Distribution of prime gaps"""
        results = []
        results.append("Problem 5: Prime Gaps Distribution")
        results.append("-" * 35)
        results.append("Statistical properties of gaps between consecutive primes.")
        results.append("")
        results.append("The prime gaps d_n = p_{n+1} - p_n show interesting")
        results.append("statistical properties. Cramér's conjecture suggests")
        results.append("that gaps are O((ln n)^2).")
        results.append("")
        results.append("Implementation: Prime gap analysis")
        results.append("")

        self.status_updated.emit("Analyzing prime gaps...")

        # Generate primes up to max_value
        primes = self.sieve_of_eratosthenes(self.max_value)

        # Compute prime gaps
        gaps = []
        for i in range(len(primes) - 1):
            gap = primes[i + 1] - primes[i]
            gaps.append(gap)

        if gaps:
            # Basic statistics
            max_gap = max(gaps)
            avg_gap = sum(gaps) / len(gaps)
            median_gap = sorted(gaps)[len(gaps) // 2]

            # Find largest gaps
            gap_with_primes = sorted(zip(gaps, primes[:-1], primes[1:]), reverse=True)

            results.append("Prime Gaps Analysis:")
            results.append("")
            results.append(f"Total prime gaps analyzed: {len(gaps)}")
            results.append(f"Maximum gap: {max_gap}")
            results.append(f"Average gap: {avg_gap:.2f}")
            results.append(f"Median gap: {median_gap}")
            results.append("")
            results.append("Largest prime gaps:")
            for gap, p1, p2 in gap_with_primes[:10]:
                results.append(f"  {gap}: between {p1} and {p2}")

            # Gap size distribution
            gap_counts = {}
            for gap in gaps:
                gap_counts[gap] = gap_counts.get(gap, 0) + 1

            results.append("")
            results.append("Most common gap sizes:")
            sorted_gaps = sorted(gap_counts.items(), key=lambda x: x[1], reverse=True)
            for gap, count in sorted_gaps[:10]:
                percentage = (count / len(gaps)) * 100
                results.append(".1f")

            results.append("")
            results.append("Note: The study of prime gaps is a central topic")
            results.append("in analytic number theory. Recent work by Zhang (2013),")
            results.append("Maynard, Tao, and others has shown that there are")
            results.append("infinitely many bounded prime gaps, but the exact")
            results.append("nature of the maximal gaps remains unknown.")

        return results

    def solve_problem_6(self):
        """Problem 6: Karamata's Tauberian theorems"""
        results = []
        results.append("Problem 6: Karamata's Tauberian Theorems")
        results.append("-" * 40)
        results.append("Relations between asymptotic behavior of sequences")
        results.append("and analytic properties of their generating functions.")
        results.append("")
        results.append("Tauberian theorems provide converses to Abel's theorem")
        results.append("and related results. Karamata's work generalized")
        results.append("many classical Tauberian theorems.")
        results.append("")
        results.append("Implementation: Demonstration of Tauberian principles")
        results.append("")

        self.status_updated.emit("Demonstrating Tauberian theorems...")

        results.append("Karamata's Tauberian Theorems:")
        results.append("")
        results.append("Tauberian theorems relate the asymptotic behavior of")
        results.append(
            "sequences to analytic properties of their generating functions."
        )
        results.append("")
        results.append("Example: If a_n → L, then the generating function")
        results.append("∑ a_n z^n has radius of convergence related to L.")
        results.append("")
        results.append("Karamata's generalization provides conditions for")
        results.append("converse results in various settings.")
        results.append("")
        results.append("Applications in analytic number theory:")
        results.append("- Prime number theorem (from zeta function)")
        results.append("- Dirichlet series asymptotics")
        results.append("- Wiener-Ikehara theorem")
        results.append("")
        results.append("Note: Karamata's Tauberian theorems are fundamental")
        results.append("tools in analytic number theory, providing the")
        results.append("bridge between complex analysis and number theory.")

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

    def find_zero_bisection(self, real_part, t1, t2, max_iter=20):
        """Find a zero of zeta(s) using bisection method."""
        for _ in range(max_iter):
            t_mid = (t1 + t2) / 2
            s1 = complex(real_part, t1)
            s_mid = complex(real_part, t_mid)

            try:
                z1 = complex(mp.zeta(s1))
                z_mid = complex(mp.zeta(s_mid))

                if z1.real * z_mid.real <= 0:
                    t2 = t_mid
                else:
                    t1 = t_mid
            except:
                break

        return complex(real_part, (t1 + t2) / 2)

    def compute_mertens_function(self, limit):
        """Compute Mertens function M(x) = ∑_{k=1}^x μ(k)."""
        mertens = [0] * (limit + 1)
        mu = [0] * (limit + 1)
        mu[1] = 1

        for i in range(1, limit + 1):
            for j in range(2 * i, limit + 1, i):
                mu[j] -= mu[i]

        for i in range(1, limit + 1):
            mertens[i] = mertens[i - 1] + mu[i]

        return mertens

    def stop(self):
        """Stop the computation."""
        self.is_running = False


class KaramataProblemsWidget(QWidget):
    """Widget for Karamata's problems computations."""

    def __init__(self):
        super().__init__()
        self.computation_thread = None
        self.results_data = {}
        self.init_ui()

    def init_ui(self):
        """Initialize the user interface."""
        layout = QVBoxLayout(self)

        # Title
        title = QLabel("<b>Karamata's Problems</b>")
        title.setStyleSheet("font-size: 14px;")
        layout.addWidget(title)

        # Description
        description = QLabel(
            "Selected problems and conjectures from Jovan Karamata's work in analytic number theory. "
            "Karamata made fundamental contributions to Tauberian theorems, prime number theory, "
            "and the analytic theory of arithmetic functions."
        )
        description.setWordWrap(True)
        layout.addWidget(description)

        # Parameters group
        params_group = QGroupBox("Computation Parameters")
        params_layout = QVBoxLayout(params_group)

        # Problem selection
        problem_layout = QHBoxLayout()
        problem_label = QLabel("Problem Number:")
        problem_label.setToolTip("Select which Karamata problem to solve (1-6)")
        problem_layout.addWidget(problem_label)
        self.problem_input = QSpinBox()
        self.problem_input.setRange(1, 6)
        self.problem_input.setValue(1)
        self.problem_input.setToolTip("Problem number (1-6)")
        problem_layout.addWidget(self.problem_input)
        params_layout.addLayout(problem_layout)

        # Max value
        max_layout = QHBoxLayout()
        max_label = QLabel("Max Value:")
        max_label.setToolTip("Maximum value for computations")
        max_layout.addWidget(max_label)
        self.max_input = QSpinBox()
        self.max_input.setRange(1000, 100000)
        self.max_input.setValue(10000)
        self.max_input.setToolTip("Maximum value (1000-100,000)")
        max_layout.addWidget(self.max_input)
        params_layout.addLayout(max_layout)

        # Precision
        precision_layout = QHBoxLayout()
        precision_label = QLabel("Precision:")
        precision_label.setToolTip("Numerical precision for computations")
        precision_layout.addWidget(precision_label)
        self.precision_input = QSpinBox()
        self.precision_input.setRange(15, 50)
        self.precision_input.setValue(25)
        self.precision_input.setToolTip("Numerical precision (15-50 decimal places)")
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
        """Start the Karamata's problem computation."""
        # Input validation
        try:
            problem_number = self.problem_input.value()
            max_value = self.max_input.value()
            precision = self.precision_input.value()

            if problem_number < 1 or problem_number > 6:
                raise ValueError("Problem number must be between 1 and 6")
            if max_value < 1000:
                raise ValueError("Max value too small (min: 1000)")
            if max_value > 100000:
                raise ValueError("Max value too large (max: 100,000)")
            if precision < 15:
                raise ValueError("Precision too low (min: 15)")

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

            self.computation_thread = KaramataComputationThread(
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
            "problem": f"Karamata's Problem {self.problem_input.value()}",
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
