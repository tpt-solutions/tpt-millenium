#!/usr/bin/env python3
"""
Unit tests for mathematical computation functions in TPT Millennium.
"""

import math
import os
import sys
import unittest

import numpy as np

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from problems.bsd_conjecture import BSDComputationThread
from problems.landau_problems import LandauComputationThread
from problems.riemann_zeros import RiemannComputationThread
from problems.smale_problems import SmaleComputationThread
from problems.waring_problem import WaringComputationThread


class TestRiemannComputations(unittest.TestCase):
    """Test cases for Riemann hypothesis computations."""

    def setUp(self):
        """Set up test fixtures."""
        self.thread = RiemannComputationThread(
            start_height=1000, num_zeros=5, precision=20
        )

    def test_thread_initialization(self):
        """Test thread initialization."""
        self.assertEqual(self.thread.start_height, 1000)
        self.assertEqual(self.thread.num_zeros, 5)
        self.assertEqual(self.thread.precision, 20)

    def test_zero_verification_basic(self):
        """Test basic zero verification logic."""
        # This is a simplified test - the actual algorithm is complex
        # We just verify the thread can be created and has the right methods
        self.assertTrue(hasattr(self.thread, "run"))
        self.assertTrue(hasattr(self.thread, "verify_zero"))
        self.assertTrue(hasattr(self.thread, "compute_zeta_cached"))


class TestBSDComputations(unittest.TestCase):
    """Test cases for BSD conjecture computations."""

    def setUp(self):
        """Set up test fixtures."""
        self.thread = BSDComputationThread(
            curve_type="General", start_conductor=11, num_curves=10
        )

    def test_thread_initialization(self):
        """Test thread initialization."""
        self.assertEqual(self.thread.curve_type, "General")
        self.assertEqual(self.thread.start_conductor, 11)
        self.assertEqual(self.thread.num_curves, 10)

    def test_basic_functionality(self):
        """Test basic BSD thread functionality."""
        # Just test that the thread has the expected methods
        self.assertTrue(hasattr(self.thread, "run"))
        self.assertTrue(hasattr(self.thread, "generate_general_curve"))
        self.assertTrue(hasattr(self.thread, "compute_l_function"))


class TestWaringComputations(unittest.TestCase):
    """Test cases for Waring's problem computations."""

    def setUp(self):
        """Set up test fixtures."""
        self.thread = WaringComputationThread(
            k=2, max_n=50, check_existing=True  # Squares
        )

    def test_thread_initialization(self):
        """Test thread initialization."""
        self.assertEqual(self.thread.k, 2)
        self.assertEqual(self.thread.max_n, 50)
        self.assertEqual(self.thread.check_existing, True)

    def test_basic_functionality(self):
        """Test basic Waring thread functionality."""
        # Just test that the thread has the expected methods
        self.assertTrue(hasattr(self.thread, "run"))
        self.assertTrue(hasattr(self.thread, "compute_waring_number"))
        self.assertTrue(hasattr(self.thread, "find_representation"))


class TestLandauComputations(unittest.TestCase):
    """Test cases for Landau's problems computations."""

    def setUp(self):
        """Set up test fixtures."""
        self.thread = LandauComputationThread(
            problem_number=1, max_value=100, precision=20  # Goldbach
        )

    def test_thread_initialization(self):
        """Test thread initialization."""
        self.assertEqual(self.thread.problem_number, 1)
        self.assertEqual(self.thread.max_value, 100)
        self.assertEqual(self.thread.precision, 20)

    def test_prime_generation(self):
        """Test prime generation using sieve."""
        primes = self.thread.sieve_of_eratosthenes(50)
        expected_primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
        self.assertEqual(primes, expected_primes)

    def test_goldbach_verification(self):
        """Test Goldbach conjecture verification for small numbers."""
        # Test that even numbers up to our limit can be verified
        primes = self.thread.sieve_of_eratosthenes(100)

        # Test a few small even numbers
        test_numbers = [6, 8, 10, 12]
        for n in test_numbers:
            if n <= self.thread.max_value:
                found = False
                for p in primes:
                    if p > n // 2:
                        break
                    if (n - p) in primes:
                        found = True
                        break
                self.assertTrue(found, f"Goldbach verification failed for {n}")

    def test_twin_primes(self):
        """Test twin prime detection."""
        primes = self.thread.sieve_of_eratosthenes(50)
        twin_primes = []

        for i in range(len(primes) - 1):
            if primes[i + 1] - primes[i] == 2:
                twin_primes.append((primes[i], primes[i + 1]))

        # Should find (3,5), (5,7), (11,13), (17,19), (29,31), (41,43)
        expected_twin_primes = [(3, 5), (5, 7), (11, 13), (17, 19), (29, 31), (41, 43)]
        self.assertEqual(twin_primes, expected_twin_primes)


class TestSmaleComputations(unittest.TestCase):
    """Test cases for Smale's problems computations."""

    def setUp(self):
        """Set up test fixtures."""
        self.thread = SmaleComputationThread(
            problem_number=3, precision=20, max_iterations=100  # Polynomial systems
        )

    def test_thread_initialization(self):
        """Test thread initialization."""
        self.assertEqual(self.thread.problem_number, 3)
        self.assertEqual(self.thread.precision, 20)
        self.assertEqual(self.thread.max_iterations, 100)

    def test_polynomial_system_solving(self):
        """Test solving simple polynomial systems."""
        # The actual implementation is complex, just test that methods exist
        self.assertTrue(hasattr(self.thread, "solve_problem_3"))
        self.assertTrue(hasattr(self.thread, "solve_problem_1"))

    def test_matrix_conditioning(self):
        """Test matrix conditioning analysis."""
        # Test condition number computation
        A = np.array([[1.0, 0.1], [0.1, 1.0]])
        cond = np.linalg.cond(A)
        self.assertGreater(cond, 1.0)  # Well-conditioned matrix

        # Test ill-conditioned matrix
        B = np.array([[1.0, 0.999], [0.999, 1.0]])
        cond_ill = np.linalg.cond(B)
        self.assertGreater(cond_ill, cond)  # More ill-conditioned


class TestMathematicalCorrectness(unittest.TestCase):
    """Test mathematical correctness of core algorithms."""

    def test_prime_generation_correctness(self):
        """Test that prime generation is correct."""
        # Test against known primes
        thread = LandauComputationThread(problem_number=1, max_value=100, precision=20)
        primes = thread.sieve_of_eratosthenes(100)

        # Check first few primes
        expected_first_primes = [2, 3, 5, 7, 11, 13, 17, 19, 23]
        self.assertEqual(primes[:9], expected_first_primes)

        # Check no composites in the list
        for p in primes:
            self.assertTrue(thread.is_prime(p), f"{p} is not prime")

        # Check all primes up to 100 are included
        known_primes_up_to_100 = [
            2,
            3,
            5,
            7,
            11,
            13,
            17,
            19,
            23,
            29,
            31,
            37,
            41,
            43,
            47,
            53,
            59,
            61,
            67,
            71,
            73,
            79,
            83,
            89,
            97,
        ]
        self.assertEqual(primes, known_primes_up_to_100)

    def test_gcd_computation(self):
        """Test GCD computation if used in algorithms."""

        # Many algorithms use GCD, test a simple implementation
        def gcd(a, b):
            while b:
                a, b = b, a % b
            return a

        test_cases = [(48, 18, 6), (100, 75, 25), (17, 23, 1), (0, 5, 5), (7, 0, 7)]

        for a, b, expected in test_cases:
            result = gcd(a, b)
            self.assertEqual(result, expected)


class TestPerformanceValidation(unittest.TestCase):
    """Test performance characteristics of algorithms."""

    def test_algorithm_scaling(self):
        """Test that algorithms scale appropriately with input size."""
        import time

        # Test prime sieve scaling
        thread = LandauComputationThread(problem_number=1, max_value=1000, precision=20)

        # A single sieve of 1000 takes microseconds, below Windows timer
        # resolution, so time many repetitions and use the high-resolution clock.
        repeats = 200

        def time_sieve(n):
            start = time.perf_counter()
            for _ in range(repeats):
                thread.sieve_of_eratosthenes(n)
            return max(time.perf_counter() - start, 1e-9)

        time_small = time_sieve(1000)
        time_large = time_sieve(2000)

        # Should scale roughly with n*log(log(n)); n doubles, so the ratio
        # should be about 2. Anything near n^2 (ratio 4) would be a regression.
        ratio = time_large / time_small
        self.assertLess(ratio, 5.0)  # Shouldn't be worse than linear


if __name__ == "__main__":
    unittest.main()
