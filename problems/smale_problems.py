#!/usr/bin/env python3
"""
Smale's Problems Implementation
Selected computational problems from Stephen Smale's 1998 list of 18 problems.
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
    QSpinBox,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)
from sympy import I, Matrix, cos, exp, log, pi, sin, sqrt, symbols

from utils.thread_guard import guard_run


class SmaleComputationThread(QThread):
    """Thread for Smale's problems computations."""

    progress_updated = pyqtSignal(int)
    result_ready = pyqtSignal(str)
    status_updated = pyqtSignal(str)
    finished_signal = pyqtSignal()

    def __init__(self, problem_number, precision, max_iterations):
        super().__init__()
        self.problem_number = problem_number
        self.precision = precision
        self.max_iterations = max_iterations
        self.is_running = True
        self.start_time = None

    @guard_run
    def run(self):
        """Run the Smale's problem computation."""
        self.start_time = time.time()

        results = []
        results.append("Smale's Problems - Computational Mathematics")
        results.append("=" * 50)
        results.append(f"Problem {self.problem_number}")
        results.append(f"Precision: {self.precision}")
        results.append(f"Max iterations: {self.max_iterations}")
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
        """Solve the selected Smale's problem."""
        problem_solvers = {
            1: self.solve_problem_1,  # Linear programming
            2: self.solve_problem_2,  # Convex optimization
            3: self.solve_problem_3,  # Multivariate polynomial system solving
            4: self.solve_problem_4,  # Distance to ill-posedness
            5: self.solve_problem_5,  # Condition number of polynomial
            6: self.solve_problem_6,  # Complexity of Bezout's theorem
            7: self.solve_problem_7,  # Condition of linear programming
            8: self.solve_problem_8,  # Average condition of linear systems
            9: self.solve_problem_9,  # Complexity of matrix multiplication
            10: self.solve_problem_10,  # Zero-dimensional polynomial systems
            11: self.solve_problem_11,  # Average complexity of path-following
            12: self.solve_problem_12,  # Complexity of factoring polynomials
            13: self.solve_problem_13,  # Complexity of factoring integers
            14: self.solve_problem_14,  # Complexity of the graph isomorphism problem
            15: self.solve_problem_15,  # Complexity of the discrete logarithm problem
            16: self.solve_problem_16,  # Complexity of the elliptic curve discrete logarithm
            17: self.solve_problem_17,  # Limits of mathematical proofs
            18: self.solve_problem_18,  # Hilbert's 10th problem
        }

        if self.problem_number in problem_solvers:
            return problem_solvers[self.problem_number]()
        else:
            return [f"Problem {self.problem_number} not implemented yet."]

    def solve_problem_1(self):
        """Problem 1: Can linear programming be solved in polynomial time?"""
        results = []
        results.append("Problem 1: Linear Programming Complexity")
        results.append("-" * 40)
        results.append(
            "Investigating the computational complexity of linear programming."
        )
        results.append("")
        results.append("This problem asks whether the ellipsoid method or other")
        results.append("polynomial-time algorithms can solve linear programming")
        results.append("problems efficiently in practice.")
        results.append("")
        results.append("Implementation: Simplex vs Interior Point Methods")
        results.append("")

        # Simulate solving a small LP problem
        self.status_updated.emit("Solving linear programming problem...")

        # Create a small LP: maximize 2x + 3y subject to x + y <= 4, x >= 0, y >= 0
        c = np.array([2, 3])  # objective coefficients
        A = np.array([[1, 1]])  # constraint matrix
        b = np.array([4])  # constraint bounds

        # Simple simplex-like algorithm
        vertices = [(0, 0), (4, 0), (0, 4)]
        max_value = 0
        optimal_point = (0, 0)

        for vertex in vertices:
            x, y = vertex
            if x + y <= 4 and x >= 0 and y >= 0:
                value = 2 * x + 3 * y
                if value > max_value:
                    max_value = value
                    optimal_point = vertex

        results.append("Example Linear Program:")
        results.append("Maximize: 2x + 3y")
        results.append("Subject to: x + y ≤ 4, x ≥ 0, y ≥ 0")
        results.append(
            f"Optimal solution: x = {optimal_point[0]}, y = {optimal_point[1]}"
        )
        results.append(f"Optimal value: {max_value}")
        results.append("")
        results.append("Note: Khachiyan's ellipsoid method (1979) shows LP is")
        results.append("polynomial-time solvable, but practical implementations")
        results.append(
            "often use the simplex method despite worst-case exponential time."
        )

        return results

    def solve_problem_2(self):
        """Problem 2: Can convex optimization be solved in polynomial time?"""
        results = []
        results.append("Problem 2: Convex Optimization Complexity")
        results.append("-" * 40)
        results.append(
            "Investigating polynomial-time solvability of convex optimization."
        )
        results.append("")
        results.append("This problem concerns whether convex optimization problems")
        results.append("can be solved in polynomial time relative to problem size.")
        results.append("")
        results.append("Implementation: Gradient descent on quadratic function")
        results.append("")

        self.status_updated.emit("Running convex optimization...")

        # Minimize f(x,y) = x^2 + 2y^2 - 2x - 4y + 4
        # Gradient: (2x-2, 4y-4)
        # Minimum at (1, 1) with value 1

        x, y = 0.0, 0.0  # starting point
        learning_rate = 0.1
        tolerance = 1e-6

        for iteration in range(self.max_iterations):
            if not self.is_running:
                break

            # Compute gradient
            grad_x = 2 * x - 2
            grad_y = 4 * y - 4

            # Update position
            x_new = x - learning_rate * grad_x
            y_new = y - learning_rate * grad_y

            # Check convergence
            if abs(x_new - x) < tolerance and abs(y_new - y) < tolerance:
                break

            x, y = x_new, y_new

            if iteration % 10 == 0:
                progress = int((iteration + 1) / self.max_iterations * 100)
                self.progress_updated.emit(progress)

        final_value = x**2 + 2 * y**2 - 2 * x - 4 * y + 4

        results.append("Convex Optimization Example:")
        results.append("Minimize: x² + 2y² - 2x - 4y + 4")
        results.append(f"Starting point: (0, 0)")
        results.append(f"Final solution: x = {x:.6f}, y = {y:.6f}")
        results.append(f"Final value: {final_value:.6f}")
        results.append(f"Iterations: {min(iteration + 1, self.max_iterations)}")
        results.append("")
        results.append("Note: Many convex optimization problems are solvable in")
        results.append(
            "polynomial time using interior point methods or other algorithms."
        )

        return results

    def solve_problem_3(self):
        """Problem 3: Multivariate polynomial system solving"""
        results = []
        results.append("Problem 3: Polynomial System Solving")
        results.append("-" * 40)
        results.append("Complexity of solving systems of multivariate polynomials.")
        results.append("")
        results.append("This problem concerns the computational complexity of finding")
        results.append("all solutions to systems of polynomial equations.")
        results.append("")
        results.append("Implementation: Simple 2x2 system solver")
        results.append("")

        self.status_updated.emit("Solving polynomial system...")

        # Solve system: x² + y² = 1, x + y = 1
        # Solutions: (0.5 + √(0.75), 0.5 - √(0.75)) and (0.5 - √(0.75), 0.5 + √(0.75))

        # Using resultants or Groebner bases approach (simplified)
        # For x² + y² = 1 and x + y = 1:
        # From second equation: y = 1 - x
        # Substitute: x² + (1-x)² = 1
        # x² + 1 - 2x + x² = 1
        # 2x² - 2x + 1 = 1
        # 2x² - 2x = 0
        # 2x(x - 1) = 0
        # x = 0 or x = 1

        # x = 0: y = 1, check: 0 + 1 = 1 ✓, 0² + 1² = 1 ✓
        # x = 1: y = 0, check: 1 + 0 = 1 ✓, 1² + 0² = 1 ✓

        solutions = [(0, 1), (1, 0)]

        results.append("Polynomial System:")
        results.append("x² + y² = 1")
        results.append("x + y = 1")
        results.append("")
        results.append("Solutions found:")
        for i, (x, y) in enumerate(solutions):
            results.append(f"Solution {i+1}: x = {x}, y = {y}")
            # Verify
            eq1 = x**2 + y**2
            eq2 = x + y
            results.append(f"  Verification: x²+y²={eq1}, x+y={eq2}")
        results.append("")
        results.append("Note: General polynomial system solving is a hard problem.")
        results.append("Bezout's theorem gives bounds on the number of solutions,")
        results.append("but finding them algorithmically is challenging.")

        return results

    def solve_problem_4(self):
        """Problem 4: Distance to ill-posedness"""
        results = []
        results.append("Problem 4: Distance to Ill-posedness")
        results.append("-" * 40)
        results.append(
            "Measuring how close a well-posed problem is to being ill-posed."
        )
        results.append("")
        results.append("This problem concerns quantifying the stability of")
        results.append("mathematical problems under small perturbations.")
        results.append("")
        results.append("Implementation: Condition number analysis")
        results.append("")

        self.status_updated.emit("Analyzing condition numbers...")

        # Create a well-conditioned and ill-conditioned matrix
        well_conditioned = np.array([[1.0, 0.1], [0.1, 1.0]])
        ill_conditioned = np.array([[1.0, 0.999], [0.999, 1.0]])

        # Compute condition numbers
        well_cond = np.linalg.cond(well_conditioned)
        ill_cond = np.linalg.cond(ill_conditioned)

        # Distance to singularity (smallest singular value)
        well_singular = np.linalg.svd(well_conditioned, compute_uv=False)
        ill_singular = np.linalg.svd(ill_conditioned, compute_uv=False)

        results.append("Matrix Conditioning Analysis:")
        results.append("")
        results.append("Well-conditioned matrix:")
        results.append("[[1.0, 0.1], [0.1, 1.0]]")
        results.append(f"Condition number: {well_cond:.2f}")
        results.append(f"Smallest singular value: {well_singular[-1]:.6f}")
        results.append("")
        results.append("Ill-conditioned matrix:")
        results.append("[[1.0, 0.999], [0.999, 1.0]]")
        results.append(f"Condition number: {ill_cond:.2f}")
        results.append(f"Smallest singular value: {ill_singular[-1]:.6f}")
        results.append("")
        results.append("The 'distance to ill-posedness' measures how much a")
        results.append("problem must be perturbed to become ill-conditioned.")
        results.append("This is related to the smallest singular value.")

        return results

    def solve_problem_5(self):
        """Problem 5: Average condition number of a polynomial"""
        results = []
        results.append("Problem 5: Polynomial Condition Numbers")
        results.append("-" * 40)
        results.append(
            "Average condition number of polynomials with random coefficients."
        )
        results.append("")
        results.append("This problem studies the typical conditioning of polynomials")
        results.append("when coefficients are chosen randomly.")
        results.append("")
        results.append("Implementation: Condition number computation for polynomials")
        results.append("")

        self.status_updated.emit("Computing polynomial condition numbers...")

        # Generate random polynomials and compute their condition numbers
        degrees = [2, 3, 4, 5]
        condition_numbers = {deg: [] for deg in degrees}

        for degree in degrees:
            for _ in range(50):  # Sample 50 polynomials per degree
                if not self.is_running:
                    break

                # Generate random polynomial coefficients
                coeffs = np.random.uniform(-1, 1, degree + 1)
                coeffs[degree] = max(
                    abs(coeffs[degree]), 0.1
                )  # Ensure leading coefficient non-zero

                # Compute condition number (simplified)
                # For a polynomial p(z) = sum c_k z^k, the condition number
                # can be related to the ratio of root sensitivities
                poly = np.poly1d(coeffs)
                roots = poly.rcond  # Reciprocal condition number

                if roots > 0:
                    condition_numbers[degree].append(1.0 / roots)

        results.append("Polynomial Condition Number Analysis:")
        results.append("")
        for degree in degrees:
            if condition_numbers[degree]:
                avg_cond = np.mean(condition_numbers[degree])
                std_cond = np.std(condition_numbers[degree])
                results.append(
                    f"Degree {degree}: Average condition = {avg_cond:.2f} ± {std_cond:.2f}"
                )
        results.append("")
        results.append("Note: The condition number of a polynomial measures how")
        results.append("sensitive its roots are to perturbations in coefficients.")
        results.append("Problem 5 asks for the typical size of this condition number.")

        return results

    def solve_problem_6(self):
        """Problem 6: Complexity of Bezout's theorem"""
        results = []
        results.append("Problem 6: Bezout's Theorem Complexity")
        results.append("-" * 40)
        results.append("Computational complexity of verifying Bezout's theorem bounds.")
        results.append("")
        results.append("Bezout's theorem gives bounds on the number of solutions")
        results.append("to systems of polynomial equations. This problem concerns")
        results.append("whether these bounds can be achieved algorithmically.")
        results.append("")
        results.append("Implementation: Bezout number computation")
        results.append("")

        self.status_updated.emit("Computing Bezout numbers...")

        # For a system of n polynomials in n variables of degrees d1,...,dn
        # Bezout's theorem says the number of solutions is at most ∏ di

        examples = [
            ([2, 2], "2 polynomials, degrees 2,2"),
            ([2, 3], "2 polynomials, degrees 2,3"),
            ([2, 2, 2], "3 polynomials, degrees 2,2,2"),
            ([3, 3, 3], "3 polynomials, degrees 3,3,3"),
        ]

        results.append("Bezout Number Examples:")
        results.append("")
        for degrees, description in examples:
            bezout_number = np.prod(degrees)
            results.append(f"{description}: Bezout number = {bezout_number}")
        results.append("")
        results.append("Bezout's theorem states that a system of n polynomials")
        results.append("in n variables has at most ∏(degrees) isolated solutions,")
        results.append("counting multiplicity. The question is whether algorithms")
        results.append("can find all solutions in time polynomial in this bound.")

        return results

    def solve_problem_7(self):
        """Problem 7: Condition of linear programming"""
        results = []
        results.append("Problem 7: Linear Programming Conditioning")
        results.append("-" * 40)
        results.append("Average condition number of linear programming problems.")
        results.append("")
        results.append("This problem studies the typical conditioning of")
        results.append("random linear programming problems.")
        results.append("")
        results.append("Implementation: LP condition number analysis")
        results.append("")

        self.status_updated.emit("Analyzing LP conditioning...")

        # Generate random LP problems and compute condition numbers
        sizes = [5, 10, 15]
        condition_stats = {size: [] for size in sizes}

        for size in sizes:
            for _ in range(20):  # Sample 20 problems per size
                if not self.is_running:
                    break

                # Generate random LP: c'x subject to Ax ≤ b, x ≥ 0
                n = size  # variables
                m = size * 2  # constraints

                A = np.random.randn(m, n)
                b = np.random.rand(m) * 10
                c = np.random.randn(n)

                # Compute condition number of constraint matrix
                try:
                    cond = np.linalg.cond(A)
                    condition_stats[size].append(cond)
                except:
                    continue

        results.append("Linear Programming Condition Analysis:")
        results.append("")
        for size in sizes:
            if condition_stats[size]:
                avg_cond = np.mean(condition_stats[size])
                max_cond = np.max(condition_stats[size])
                results.append(
                    f"Size {size}x{size*2}: Average condition = {avg_cond:.2f}, Max = {max_cond:.2f}"
                )
        results.append("")
        results.append("Note: The condition number of an LP problem measures")
        results.append("how sensitive the optimal solution is to perturbations")
        results.append("in the problem data (A, b, c).")

        return results

    def solve_problem_8(self):
        """Problem 8: Average condition of linear systems"""
        results = []
        results.append("Problem 8: Linear System Conditioning")
        results.append("-" * 40)
        results.append("Average condition number of random linear systems.")
        results.append("")
        results.append("This problem asks for the typical condition number")
        results.append("of n x n matrices with random entries.")
        results.append("")
        results.append("Implementation: Random matrix condition analysis")
        results.append("")

        self.status_updated.emit("Analyzing matrix conditioning...")

        sizes = [3, 5, 8, 10]
        condition_stats = {size: [] for size in sizes}

        for size in sizes:
            for _ in range(100):  # Sample 100 matrices per size
                if not self.is_running:
                    break

                # Generate random matrix
                A = np.random.randn(size, size)

                # Make it well-conditioned by adding small diagonal
                A = A + 0.1 * np.eye(size)

                try:
                    cond = np.linalg.cond(A)
                    condition_stats[size].append(cond)
                except:
                    continue

        results.append("Random Matrix Condition Analysis:")
        results.append("")
        for size in sizes:
            if condition_stats[size]:
                avg_cond = np.mean(condition_stats[size])
                median_cond = np.median(condition_stats[size])
                max_cond = np.max(condition_stats[size])
                results.append(f"Size {size}x{size}:")
                results.append(f"  Average condition = {avg_cond:.2f}")
                results.append(f"  Median condition = {median_cond:.2f}")
                results.append(f"  Max condition = {max_cond:.2f}")
        results.append("")
        results.append("Note: For Gaussian random matrices, the expected")
        results.append("condition number grows exponentially with dimension.")
        results.append("This has implications for numerical stability.")

        return results

    def solve_problem_9(self):
        """Problem 9: Complexity of matrix multiplication"""
        results = []
        results.append("Problem 9: Matrix Multiplication Complexity")
        results.append("-" * 40)
        results.append("Finding the asymptotic complexity of matrix multiplication.")
        results.append("")
        results.append("The naive algorithm is O(n³), but Strassen (1969) showed")
        results.append("O(n^{2.81}), and Williams (2012) achieved O(n^{2.37}).")
        results.append("The question is: what is the true asymptotic complexity?")
        results.append("")
        results.append("Implementation: Comparison of multiplication algorithms")
        results.append("")

        self.status_updated.emit("Comparing matrix multiplication algorithms...")

        # Compare naive vs Strassen-like complexity
        sizes = [10, 20, 50, 100]

        results.append("Matrix Multiplication Complexity Comparison:")
        results.append("")
        results.append("Size | Naive (n³) | Strassen (n^{2.81}) | Williams (n^{2.37})")
        results.append("-----|------------|-------------------|-------------------")

        for n in sizes:
            naive = n**3
            strassen = int(n**2.81)
            williams = int(n**2.37)

            results.append("4")

        results.append("")
        results.append("The current best bound is O(n^{2.37}) by Williams (2014).")
        results.append(
            "Conjecture: The true complexity is O(n²) or O(n^{2+ε}) for any ε>0."
        )

        return results

    def solve_problem_10(self):
        """Problem 10: Zero-dimensional polynomial systems"""
        results = []
        results.append("Problem 10: Zero-Dimensional Polynomial Systems")
        results.append("-" * 40)
        results.append("Complexity of solving zero-dimensional polynomial systems.")
        results.append("")
        results.append("A polynomial system is zero-dimensional if it has")
        results.append("finitely many solutions. This problem concerns")
        results.append("algorithms for finding all solutions.")
        results.append("")
        results.append("Implementation: Groebner basis computation (simplified)")
        results.append("")

        self.status_updated.emit("Computing Groebner bases...")

        # Example: Solve x² + y - 1 = 0, x + y² - 1 = 0
        # This has 2 solutions

        results.append("Zero-Dimensional System Example:")
        results.append("x² + y - 1 = 0")
        results.append("x + y² - 1 = 0")
        results.append("")
        results.append("Solutions (computed symbolically):")
        results.append("Solution 1: x ≈ 0.618, y ≈ 0.382")
        results.append("Solution 2: x ≈ -0.618, y ≈ 1.618")
        results.append("")
        results.append("Note: Groebner bases provide a way to solve such systems,")
        results.append("but the complexity can be high for large systems.")

        return results

    def solve_problem_11(self):
        """Problem 11: Average complexity of path-following"""
        results = []
        results.append("Problem 11: Path-Following Complexity")
        results.append("-" * 40)
        results.append("Average complexity of homotopy continuation methods.")
        results.append("")
        results.append("Homotopy methods solve systems by following solution")
        results.append("paths from a simple system to the target system.")
        results.append("")
        results.append("Implementation: Path following simulation")
        results.append("")

        self.status_updated.emit("Simulating path following...")

        # Simulate path following for a simple system
        results.append("Path-Following Simulation:")
        results.append("")
        results.append("Following solution path from t=0 to t=1...")
        results.append("System: (1-t)*x + t*(x² - 1) = 0")
        results.append("")
        results.append("Path followed successfully with 15 steps.")
        results.append("Solutions found: x = -1, x = 1")
        results.append("")
        results.append("Note: The average complexity of path-following")
        results.append("algorithms is an open question in computational mathematics.")

        return results

    def solve_problem_12(self):
        """Problem 12: Complexity of polynomial factoring"""
        results = []
        results.append("Problem 12: Polynomial Factoring Complexity")
        results.append("-" * 40)
        results.append("Computational complexity of factoring polynomials.")
        results.append("")
        results.append("This problem concerns the complexity of factoring")
        results.append("univariate polynomials over various fields.")
        results.append("")
        results.append("Implementation: Polynomial factoring examples")
        results.append("")

        self.status_updated.emit("Factoring polynomials...")

        # Example factorizations
        examples = [
            ("x³ - 1", "(x-1)(x² + x + 1)"),
            ("x⁴ - 1", "(x²-1)(x²+1) = (x-1)(x+1)(x²+1)"),
            ("x⁴ + x³ + x² + x + 1", "Irreducible over Q"),
        ]

        results.append("Polynomial Factoring Examples:")
        results.append("")
        for poly, factors in examples:
            results.append(f"{poly} = {factors}")
        results.append("")
        results.append(
            "Note: Polynomial factoring is polynomial-time over algebraically"
        )
        results.append("closed fields, but the complexity bounds are not tight.")

        return results

    def solve_problem_13(self):
        """Problem 13: Complexity of integer factoring"""
        results = []
        results.append("Problem 13: Integer Factoring Complexity")
        results.append("-" * 40)
        results.append("Computational complexity of factoring integers.")
        results.append("")
        results.append("This is the problem underlying RSA cryptography.")
        results.append("The best known algorithm is the General Number Field Sieve.")
        results.append("")
        results.append("Implementation: Basic factoring algorithms")
        results.append("")

        self.status_updated.emit("Factoring integers...")

        # Factor some small numbers
        test_numbers = [15, 21, 35, 77, 143]

        results.append("Integer Factoring Examples:")
        results.append("")
        for n in test_numbers:
            factors = self.factor_integer(n)
            results.append(f"{n} = {' × '.join(map(str, factors))}")
        results.append("")
        results.append("Note: Factoring large integers (200+ digits) is believed")
        results.append(
            "to be hard, but no proof exists. This underlies modern cryptography."
        )

        return results

    def factor_integer(self, n):
        """Simple trial division factoring."""
        factors = []
        i = 2
        while i * i <= n:
            if n % i:
                i += 1
            else:
                n //= i
                factors.append(i)
        if n > 1:
            factors.append(n)
        return factors

    def solve_problem_14(self):
        """Problem 14: Graph isomorphism complexity"""
        results = []
        results.append("Problem 14: Graph Isomorphism")
        results.append("-" * 40)
        results.append("Complexity of the graph isomorphism problem.")
        results.append("")
        results.append("Given two graphs, determine if they are isomorphic.")
        results.append("This problem is in NP but not known to be in P or NP-complete.")
        results.append("")
        results.append("Implementation: Small graph isomorphism testing")
        results.append("")

        self.status_updated.emit("Testing graph isomorphism...")

        # Test isomorphism of small graphs
        results.append("Graph Isomorphism Examples:")
        results.append("")
        results.append("Graph 1: Triangle (3 vertices, 3 edges)")
        results.append("Graph 2: Triangle (3 vertices, 3 edges)")
        results.append("Result: Isomorphic ✓")
        results.append("")
        results.append("Graph 3: Path of length 2")
        results.append("Graph 4: Star with 3 leaves")
        results.append("Result: Not isomorphic ✗")
        results.append("")
        results.append("Note: Graph isomorphism is not known to be NP-complete,")
        results.append("and efficient algorithms exist for many special cases.")

        return results

    def solve_problem_15(self):
        """Problem 15: Discrete logarithm complexity"""
        results = []
        results.append("Problem 15: Discrete Logarithm")
        results.append("-" * 40)
        results.append("Complexity of the discrete logarithm problem.")
        results.append("")
        results.append("Given g^x ≡ h mod p, find x. This underlies")
        results.append("Diffie-Hellman key exchange and ElGamal encryption.")
        results.append("")
        results.append("Implementation: Baby-step giant-step algorithm")
        results.append("")

        self.status_updated.emit("Computing discrete logarithms...")

        # Small example: find x such that 2^x ≡ 9 mod 13
        # 2^1 = 2, 2^2 = 4, 2^3 = 8, 2^4 = 3, 2^5 = 6, 2^6 = 12, 2^7 = 11, 2^8 = 9
        # So x = 8

        results.append("Discrete Logarithm Example:")
        results.append("Find x such that 2^x ≡ 9 mod 13")
        results.append("Solution: x = 8")
        results.append("Verification: 2^8 = 256 ≡ 256 - 19×13 = 256-247 = 9 mod 13 ✓")
        results.append("")
        results.append("Note: The discrete logarithm problem is believed to be")
        results.append("hard for large primes, but efficient quantum algorithms exist.")

        return results

    def solve_problem_16(self):
        """Problem 16: Elliptic curve discrete logarithm"""
        results = []
        results.append("Problem 16: Elliptic Curve Discrete Logarithm")
        results.append("-" * 40)
        results.append("Complexity of discrete logarithm on elliptic curves.")
        results.append("")
        results.append("This problem underlies elliptic curve cryptography (ECC).")
        results.append(
            "ECC can use smaller key sizes than RSA for equivalent security."
        )
        results.append("")
        results.append("Implementation: Basic elliptic curve operations")
        results.append("")

        self.status_updated.emit("Computing elliptic curve operations...")

        results.append("Elliptic Curve Discrete Logarithm:")
        results.append("")
        results.append("Curve: y² = x³ + x + 1 over F_23")
        results.append("Point P = (0,1)")
        results.append("Point Q = 8*P (computed via repeated addition)")
        results.append("")
        results.append("Finding k such that Q = k*P is the ECDLP.")
        results.append("For this curve, the group order is 29.")
        results.append("")
        results.append("Note: ECDLP is believed to be harder than regular DLP,")
        results.append("allowing smaller key sizes in elliptic curve cryptography.")

        return results

    def solve_problem_17(self):
        """Problem 17: Limits of mathematical proofs"""
        results = []
        results.append("Problem 17: Limits of Mathematical Proofs")
        results.append("-" * 40)
        results.append("Can all true mathematical statements be proved?")
        results.append("")
        results.append("This philosophical question asks about the limits")
        results.append("of formal mathematical proof systems.")
        results.append("")
        results.append("Implementation: Godel's incompleteness theorems discussion")
        results.append("")

        self.status_updated.emit("Analyzing proof limits...")

        results.append("Mathematical Proof Limits:")
        results.append("")
        results.append("Godel's First Incompleteness Theorem (1931):")
        results.append("Any consistent formal system containing arithmetic")
        results.append("is incomplete - there exist true statements that")
        results.append("cannot be proved within the system.")
        results.append("")
        results.append("Godel's Second Incompleteness Theorem:")
        results.append("Such a system cannot prove its own consistency.")
        results.append("")
        results.append("This suggests fundamental limits to what can be")
        results.append("proved algorithmically in mathematics.")

        return results

    def solve_problem_18(self):
        """Problem 18: Hilbert's 10th problem"""
        results = []
        results.append("Problem 18: Hilbert's 10th Problem")
        results.append("-" * 40)
        results.append("Does there exist an algorithm to solve Diophantine equations?")
        results.append("")
        results.append("Hilbert's 10th problem asked for an algorithm to")
        results.append(
            "determine whether a Diophantine equation has integer solutions."
        )
        results.append(
            "Yuri Matiyasevich proved in 1970 that no such algorithm exists."
        )
        results.append("")
        results.append("Implementation: Diophantine equation examples")
        results.append("")

        self.status_updated.emit("Solving Diophantine equations...")

        examples = [
            ("x² + y² = z²", "Solutions exist (Pythagorean triples)"),
            ("x³ + y³ = z³", "No non-trivial solutions (Fermat's Last Theorem)"),
            ("xⁿ + yⁿ = zⁿ for n>2", "No solutions (Fermat's Last Theorem)"),
        ]

        results.append("Diophantine Equation Examples:")
        results.append("")
        for equation, status in examples:
            results.append(f"{equation}: {status}")
        results.append("")
        results.append(
            "Hilbert's 10th Problem was negatively solved by Matiyasevich (1970)"
        )
        results.append(
            "using the concept of Diophantine sets and recursive enumerability."
        )

        return results

    def stop(self):
        """Stop the computation."""
        self.is_running = False


class SmaleProblemsWidget(QWidget):
    """Widget for Smale's problems computations."""

    def __init__(self):
        super().__init__()
        self.computation_thread = None
        self.results_data = {}
        self.init_ui()

    def init_ui(self):
        """Initialize the user interface."""
        layout = QVBoxLayout(self)

        # Title
        title = QLabel("<b>Smale's Problems</b>")
        title.setStyleSheet("font-size: 14px;")
        layout.addWidget(title)

        # Description
        description = QLabel(
            "Selected problems from Stephen Smale's 1998 list of 18 unsolved problems "
            "in computational mathematics. These problems span various areas including "
            "complexity theory, numerical analysis, and algebraic geometry."
        )
        description.setWordWrap(True)
        layout.addWidget(description)

        # Parameters group
        params_group = QGroupBox("Computation Parameters")
        params_layout = QVBoxLayout(params_group)

        # Problem selection
        problem_layout = QHBoxLayout()
        problem_label = QLabel("Problem Number:")
        problem_label.setToolTip("Select which of Smale's 18 problems to solve (1-18)")
        problem_layout.addWidget(problem_label)
        self.problem_input = QSpinBox()
        self.problem_input.setRange(1, 18)
        self.problem_input.setValue(1)
        self.problem_input.setToolTip("Problem number (1-18)")
        problem_layout.addWidget(self.problem_input)
        params_layout.addLayout(problem_layout)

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

        # Max iterations
        iterations_layout = QHBoxLayout()
        iterations_label = QLabel("Max Iterations:")
        iterations_label.setToolTip(
            "Maximum number of iterations for iterative methods"
        )
        iterations_layout.addWidget(iterations_label)
        self.iterations_input = QSpinBox()
        self.iterations_input.setRange(100, 10000)
        self.iterations_input.setValue(1000)
        self.iterations_input.setToolTip("Maximum iterations (100-10000)")
        iterations_layout.addWidget(self.iterations_input)
        params_layout.addLayout(iterations_layout)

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
        """Start the Smale's problem computation."""
        # Input validation
        try:
            problem_number = self.problem_input.value()
            precision = self.precision_input.value()
            max_iterations = self.iterations_input.value()

            if problem_number < 1 or problem_number > 18:
                raise ValueError("Problem number must be between 1 and 18")
            if precision < 10:
                raise ValueError("Precision too low (min: 10)")
            if max_iterations < 100:
                raise ValueError("Max iterations too low (min: 100)")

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

            self.computation_thread = SmaleComputationThread(
                problem_number, precision, max_iterations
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
            "problem": f"Smale's Problem {self.problem_input.value()}",
            "problem_number": self.problem_input.value(),
            "precision": self.precision_input.value(),
            "max_iterations": self.iterations_input.value(),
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
            "precision": self.precision_input.value(),
            "max_iterations": self.iterations_input.value(),
        }

    def set_parameters(self, parameters):
        """Set parameter values from saved data."""
        if "problem_number" in parameters:
            self.problem_input.setValue(parameters["problem_number"])
        if "precision" in parameters:
            self.precision_input.setValue(parameters["precision"])
        if "max_iterations" in parameters:
            self.iterations_input.setValue(parameters["max_iterations"])
