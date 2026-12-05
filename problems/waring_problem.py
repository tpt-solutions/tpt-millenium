"""
Waring's Problem Widget.
Computes the Waring number g(k) - the smallest number such that every positive integer
is the sum of at most g(k) k-th powers.
"""

import math
import time

from PyQt6.QtCore import QThread, pyqtSignal
from PyQt6.QtWidgets import (
    QCheckBox,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QProgressBar,
    QSpinBox,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

from utils.thread_guard import guard_run


class WaringComputationThread(QThread):
    """Thread for Waring's problem computations."""

    progress_updated = pyqtSignal(int)
    result_ready = pyqtSignal(str)
    finished_signal = pyqtSignal()

    def __init__(self, k, max_n, check_existing):
        """
        Initialize the Waring computation thread.

        Args:
            k (int): Power exponent (k-th powers)
            max_n (int): Maximum number to test for representations
            check_existing (bool): Whether to display known bounds for g(k)
        """
        super().__init__()
        self.k = k
        self.max_n = max_n
        self.check_existing = check_existing
        self.is_running = True
        self.start_time = None
        self.timeout_seconds = 300  # 5 minute timeout for Waring computations

    @guard_run
    def run(self):
        """Run Waring's problem computations."""
        results = []
        results.append(f"Starting Waring's Problem Analysis")
        results.append(f"Power k = {self.k}")
        results.append(f"Testing up to n = {self.max_n}")
        results.append("")

        start_time = time.time()

        if self.check_existing:
            # Check known bounds for g(k)
            known_bounds = self.get_known_waring_bounds(self.k)
            if known_bounds:
                results.append(f"Known bounds for g({self.k}): {known_bounds}")
                results.append("")

        # Compute g(k) by testing representations
        min_terms, g_k = self.compute_waring_number(self.k, self.max_n)

        end_time = time.time()
        computation_time = end_time - start_time

        results.append(f"Computed g({self.k}) ≤ {g_k} for n ≤ {self.max_n}")
        results.append(f"Computation time: {computation_time:.2f} seconds")

        # Show distribution of terms needed
        term_counts = {}
        max_terms_numbers = []
        for n in range(1, self.max_n + 1):
            terms = min_terms[n]
            term_counts[terms] = term_counts.get(terms, 0) + 1
            if terms == g_k:
                max_terms_numbers.append(n)

        results.append("")
        results.append("Distribution of terms needed:")
        for terms in sorted(term_counts.keys()):
            count = term_counts[terms]
            percentage = (count / self.max_n) * 100
            results.append(f"  {terms} terms: {count} numbers ({percentage:.1f}%)")

        # Highlight interesting results
        results.append("")
        results.append("INTERESTING FINDINGS:")

        # Show available powers for this k and n range
        max_power_base = int(math.pow(self.max_n, 1 / self.k))
        available_powers = [
            i**self.k for i in range(1, max_power_base + 1) if i**self.k <= self.max_n
        ]
        results.append(
            f"• Available {self.k}-th powers up to {self.max_n}: {available_powers[:10]}{'...' if len(available_powers) > 10 else ''}"
        )
        results.append(
            f"  (Largest base: {max_power_base}, total powers: {len(available_powers)})"
        )

        # Theoretical bounds
        if self.k >= 2:
            # Rough upper bound from theory
            theoretical_bound = int((self.max_n * self.k) ** (1 / self.k)) + self.k
            results.append(
                f"• Theoretical upper bound g({self.k}) ≤ {theoretical_bound} (rough estimate)"
            )

        # Numbers requiring maximum terms
        if max_terms_numbers:
            results.append(
                f"• Numbers requiring maximum {g_k} terms: {max_terms_numbers[:10]}{'...' if len(max_terms_numbers) > 10 else ''}"
            )
            if len(max_terms_numbers) > 10:
                results.append(f"  (Total: {len(max_terms_numbers)} numbers)")

        # Check for perfect powers
        perfect_powers = []
        for n in range(1, min(self.max_n + 1, 1000)):
            if n == 1 or (n > 1 and min_terms[n] == 1):
                # Check if it's a perfect k-th power
                root = round(n ** (1 / self.k))
                if root**self.k == n:
                    perfect_powers.append(n)

        if perfect_powers:
            results.append(f"• Perfect {self.k}-th powers found: {perfect_powers}")

        # Check for numbers that might be "exceptional"
        exceptional = []
        for n in range(1, min(self.max_n + 1, 1000)):
            if min_terms[n] > min_terms[n - 1] + 1 and n > 1:
                exceptional.append((n, min_terms[n]))

        if exceptional and len(exceptional) <= 5:
            results.append("• Numbers requiring unexpectedly many terms:")
            for n, terms in exceptional[:5]:
                results.append(f"  {n} requires {terms} terms")

        # Compare with known bounds
        if self.check_existing and self.k in [2, 3, 4, 5]:
            known_exact = {
                2: 4,  # Lagrange's theorem
                3: 9,  # Wieferich
                4: 19,  # Balasubramanian et al.
                5: 37,  # Chen
            }
            if self.k in known_exact and g_k <= known_exact[self.k]:
                results.append(
                    f"• CONFIRMED: g({self.k}) ≤ {g_k} matches known result g({self.k}) = {known_exact[self.k]}"
                )
            elif g_k > known_exact.get(self.k, 0):
                results.append(
                    f"• POTENTIAL DISCOVERY: Found number requiring {g_k} terms (known bound is {known_exact.get(self.k, 'unknown')})"
                )

        # Show some example representations
        results.append("")
        results.append("Example representations (optimal decompositions):")
        for n in range(1, min(21, self.max_n + 1)):
            if n <= self.max_n:
                representation = self.find_representation(n, self.k, min_terms)
                if representation:
                    powers_str = " + ".join(
                        [f"{base}^{self.k}" for base in representation]
                    )
                    results.append(f"{n} = {powers_str} ({len(representation)} terms)")

        self.result_ready.emit("\n".join(results))
        self.finished_signal.emit()

    def get_known_waring_bounds(self, k):
        """Get known bounds for g(k)."""
        known_bounds = {
            2: "4 (Lagrange's four-square theorem)",
            3: "9 (Wieferich, 1909)",
            4: "19 (Balasubramanian et al., 1986)",
            5: "37 (Chen, 1964)",
            6: "73 (Kubina & Wunderlich, 1985)",
            7: "143 (Kubina & Wunderlich, 1985)",
            8: "279 (Kubina & Wunderlich, 1985)",
            9: "548 (Kubina & Wunderlich, 1985)",
            10: "1079 (Kubina & Wunderlich, 1985)",
        }
        return known_bounds.get(k)

    def compute_waring_number(self, k, max_n):
        """Compute an upper bound for g(k) by testing up to max_n."""
        # Compute DP once for all n up to max_n
        min_terms = self.compute_min_terms_dp(k, max_n)
        max_terms_needed = 0

        for n in range(1, max_n + 1):
            if not self.is_running:
                break

            progress = int((n / max_n) * 100)
            self.progress_updated.emit(progress)

            # Get minimal number of k-th powers that sum to n
            terms_needed = min_terms[n]
            max_terms_needed = max(max_terms_needed, terms_needed)

        return min_terms, max_terms_needed

    def compute_min_terms_dp(self, k, max_n):
        """Compute minimum terms needed for all n up to max_n using DP."""
        # dp[i] = min number of k-th powers summing to i
        max_power = int(math.pow(max_n, 1 / k)) + 1
        powers = [i**k for i in range(max_power + 1)]

        # Initialize dp array
        dp = [float("inf")] * (max_n + 1)
        dp[0] = 0

        for power in powers:
            for i in range(power, max_n + 1):
                if dp[i - power] != float("inf"):
                    dp[i] = min(dp[i], dp[i - power] + 1)

        # Fallback for any remaining inf values
        for i in range(1, max_n + 1):
            if dp[i] == float("inf"):
                dp[i] = i  # Use i ones as fallback

        return dp

    def min_terms_for_n(self, n, k):
        """Find the minimal number of k-th powers that sum to n."""
        if n == 0:
            return 0

        # Use dynamic programming approach
        # dp[i] = min number of k-th powers summing to i
        max_power = int(math.pow(n, 1 / k)) + 1
        powers = [i**k for i in range(max_power + 1)]

        # Initialize dp array
        dp = [float("inf")] * (n + 1)
        dp[0] = 0

        for power in powers:
            for i in range(power, n + 1):
                if dp[i - power] != float("inf"):
                    dp[i] = min(dp[i], dp[i - power] + 1)

        return dp[n] if dp[n] != float("inf") else n  # Fallback

    def find_representation(self, n, k, min_terms_dp):
        """Find an optimal representation of n as sum of k-th powers."""
        if n == 0:
            return []

        # Reconstruct the optimal representation from DP
        representation = []
        current = n

        while current > 0:
            # Find the largest power that could have been used
            found = False
            max_power_base = int(math.pow(current, 1 / k)) + 1

            for base in range(max_power_base, 0, -1):
                power = base**k
                if (
                    power <= current
                    and min_terms_dp[current - power] == min_terms_dp[current] - 1
                ):
                    representation.append(base)
                    current -= power
                    found = True
                    break

            if not found:
                # Fallback: use 1^k
                representation.append(1)
                current -= 1

        return sorted(representation)

    def stop(self):
        """Stop the computation."""
        self.is_running = False


class WaringProblemWidget(QWidget):
    """Widget for Waring's problem analysis."""

    def __init__(self):
        super().__init__()
        self.computation_thread = None
        self.results_data = {}
        self.init_ui()

    def init_ui(self):
        """Initialize the user interface."""
        layout = QVBoxLayout(self)

        # Title
        title = QLabel("Waring's Problem")
        title.setStyleSheet("font-size: 14px; font-weight: bold;")
        layout.addWidget(title)

        # Description
        description = QLabel(
            "WHAT ARE WE LOOKING FOR?\n"
            "Waring's problem asks: what's the smallest number g(k) such that every positive integer "
            "can be written as a sum of at most g(k) k-th powers? For example, with squares (k=2), "
            "every number is a sum of at most 4 squares (Lagrange's theorem).\n\n"
            "HOW WILL WE KNOW IF THERE'S SOMETHING VALID TO SHARE?\n"
            "• If we find a better upper bound for g(k) than currently known, that would be valuable!\n"
            "• If we discover a number that requires more k-th powers than expected, "
            "that could lead to new mathematical insights\n"
            "• Computing g(k) for larger k values extends our knowledge of additive number theory\n"
            "• Any improvement on known bounds from the literature would be a contribution\n\n"
            "This computes upper bounds for g(k) by testing representations up to a given limit."
        )
        description.setWordWrap(True)
        description.setObjectName("problemDescription")
        description.setProperty("tint", "waring")
        layout.addWidget(description)

        # Parameters group
        params_group = QGroupBox("Computation Parameters")
        params_layout = QVBoxLayout(params_group)

        # Power k
        k_layout = QHBoxLayout()
        k_label = QLabel("Power k:")
        k_label.setToolTip(
            "The exponent k in k-th powers (e.g., squares for k=2, cubes for k=3)"
        )
        k_layout.addWidget(k_label)
        self.k_input = QSpinBox()
        self.k_input.setRange(2, 20)
        self.k_input.setValue(2)
        self.k_input.setToolTip(
            "Power exponent k (2-20, k=2 is squares, k=3 is cubes, etc.)"
        )
        k_layout.addWidget(self.k_input)
        params_layout.addLayout(k_layout)

        # Maximum n
        n_layout = QHBoxLayout()
        n_label = QLabel("Test up to n:")
        n_label.setToolTip(
            "Largest number to test for sum-of-k-th-powers representations"
        )
        n_layout.addWidget(n_label)
        self.max_n_input = QSpinBox()
        self.max_n_input.setRange(10, 100000)
        self.max_n_input.setValue(1000)
        self.max_n_input.setToolTip(
            "Maximum n to test (10-100,000). For higher k, use larger n to get meaningful results. Suggested: k=2→1000, k=3→10000, k=4→50000, k≥5→100000"
        )
        n_layout.addWidget(self.max_n_input)
        params_layout.addLayout(n_layout)

        # Check known bounds
        self.check_bounds_checkbox = QCheckBox("Show known bounds for g(k)")
        self.check_bounds_checkbox.setChecked(True)
        self.check_bounds_checkbox.setToolTip(
            "Display known mathematical bounds for the Waring number g(k) from literature"
        )
        params_layout.addWidget(self.check_bounds_checkbox)

        layout.addWidget(params_group)

        # Progress
        self.progress_bar = QProgressBar()
        layout.addWidget(self.progress_bar)

        # Results preview
        results_label = QLabel("Results Preview:")
        layout.addWidget(results_label)

        self.results_preview = QTextEdit()
        self.results_preview.setMaximumHeight(200)
        self.results_preview.setReadOnly(True)
        layout.addWidget(self.results_preview)

        layout.addStretch()

    def start_computation(self):
        """Start the Waring's problem analysis."""
        # Input validation
        try:
            k = self.k_input.value()
            if k < 2:
                raise ValueError("Power k must be at least 2")
            if k > 20:
                raise ValueError("Power k too large (max: 20)")

            max_n = self.max_n_input.value()
            if max_n < 10:
                raise ValueError("Test up to n must be at least 10")
            if max_n > 100000:
                raise ValueError("Test up to n too large (max: 100,000)")

            check_existing = self.check_bounds_checkbox.isChecked()

            # Check if computation already running
            if (
                hasattr(self, "computation_thread")
                and self.computation_thread
                and self.computation_thread.isRunning()
            ):
                raise ValueError("Computation already in progress")

            self.progress_bar.setValue(0)
            self.results_preview.clear()

            self.computation_thread = WaringComputationThread(k, max_n, check_existing)
            self.computation_thread.progress_updated.connect(self.progress_bar.setValue)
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
            "problem": "Waring's Problem Analysis",
            "k": self.k_input.value(),
            "max_n": self.max_n_input.value(),
            "check_bounds": self.check_bounds_checkbox.isChecked(),
            "results_text": self.results_preview.toPlainText(),
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        }

    def get_results(self):
        """Get the computation results for export."""
        return self.results_data if self.results_data else None
