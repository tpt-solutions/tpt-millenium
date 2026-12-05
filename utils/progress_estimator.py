#!/usr/bin/env python3
"""
Progress estimation utilities for TPT Millennium.
Provides tools for estimating computation time and progress for various algorithms.
"""

import math
import time
from dataclasses import dataclass
from typing import Callable, Dict, List, Optional, Tuple


@dataclass
class ProgressEstimate:
    """Data class for progress estimation results."""

    estimated_total_time: float
    estimated_remaining_time: float
    current_progress: float
    estimated_completion_time: float
    confidence_level: float  # 0.0 to 1.0


class ProgressEstimator:
    """
    Utility class for estimating computation progress and time.

    This class provides methods to estimate how long computations
    will take based on algorithm characteristics and historical data.
    """

    def __init__(self):
        self.algorithm_profiles = self._load_algorithm_profiles()

    def _load_algorithm_profiles(self) -> Dict[str, Dict]:
        """
        Load performance profiles for different algorithms.

        Returns:
            Dict containing performance characteristics for various algorithms
        """
        return {
            "prime_sieve": {
                "complexity": "n_log_log_n",
                "base_time_per_operation": 1e-6,  # seconds
                "scaling_factor": 1.0,
            },
            "matrix_multiplication": {
                "complexity": "n_3",
                "base_time_per_operation": 1e-9,
                "scaling_factor": 1.0,
            },
            "fft": {
                "complexity": "n_log_n",
                "base_time_per_operation": 1e-7,
                "scaling_factor": 1.0,
            },
            "optimization_gradient": {
                "complexity": "iterations",
                "base_time_per_operation": 0.01,
                "scaling_factor": 1.0,
            },
            "symbolic_computation": {
                "complexity": "exponential",
                "base_time_per_operation": 0.1,
                "scaling_factor": 2.0,
            },
            "numerical_integration": {
                "complexity": "n_2",
                "base_time_per_operation": 1e-5,
                "scaling_factor": 1.0,
            },
        }

    def estimate_progress(
        self,
        algorithm_type: str,
        current_step: int,
        total_steps: int,
        elapsed_time: float,
        problem_size: Optional[int] = None,
    ) -> ProgressEstimate:
        """
        Estimate computation progress and remaining time.

        Args:
            algorithm_type: Type of algorithm ('prime_sieve', 'matrix_multiplication', etc.)
            current_step: Current iteration/step number
            total_steps: Total number of steps
            elapsed_time: Time elapsed so far (seconds)
            problem_size: Size parameter for the problem (n)

        Returns:
            ProgressEstimate object with time and progress estimates
        """
        if total_steps <= 0 or current_step < 0:
            return ProgressEstimate(0, 0, 0, 0, 0)

        current_progress = min(current_step / total_steps, 1.0)

        # Estimate total time using different methods
        estimates = []

        # Method 1: Linear extrapolation
        if current_step > 0:
            time_per_step = elapsed_time / current_step
            estimated_total = time_per_step * total_steps
            estimates.append(estimated_total)

        # Method 2: Algorithm-specific complexity
        if algorithm_type in self.algorithm_profiles and problem_size:
            profile = self.algorithm_profiles[algorithm_type]
            complexity_estimate = self._estimate_by_complexity(
                profile, problem_size, total_steps
            )
            if complexity_estimate > 0:
                estimates.append(complexity_estimate)

        # Method 3: Historical data (if available)
        historical_estimate = self._estimate_from_history(algorithm_type, problem_size)
        if historical_estimate > 0:
            estimates.append(historical_estimate)

        # Combine estimates
        if estimates:
            estimated_total = sum(estimates) / len(estimates)
            confidence = min(
                len(estimates) / 3.0, 1.0
            )  # Higher confidence with more methods
        else:
            # Fallback: assume linear progress
            estimated_total = (
                elapsed_time / current_progress if current_progress > 0 else 0
            )
            confidence = 0.3

        estimated_remaining = max(estimated_total - elapsed_time, 0)
        estimated_completion = time.time() + estimated_remaining

        return ProgressEstimate(
            estimated_total_time=estimated_total,
            estimated_remaining_time=estimated_remaining,
            current_progress=current_progress * 100,
            estimated_completion_time=estimated_completion,
            confidence_level=confidence,
        )

    def _estimate_by_complexity(
        self, profile: Dict, problem_size: int, total_steps: int
    ) -> float:
        """
        Estimate time based on algorithmic complexity.

        Args:
            profile: Algorithm profile dictionary
            problem_size: Size parameter n
            total_steps: Number of steps

        Returns:
            Estimated total time in seconds
        """
        complexity = profile["complexity"]
        base_time = profile["base_time_per_operation"]
        scaling = profile["scaling_factor"]

        if complexity == "n_log_log_n":
            operations = problem_size * math.log(math.log(problem_size + 2))
        elif complexity == "n_log_n":
            operations = problem_size * math.log(problem_size + 1)
        elif complexity == "n_2":
            operations = problem_size**2
        elif complexity == "n_3":
            operations = problem_size**3
        elif complexity == "exponential":
            operations = 2 ** min(problem_size, 20)  # Cap exponential growth
        elif complexity == "iterations":
            operations = total_steps
        else:
            operations = problem_size

        return operations * base_time * scaling

    def _estimate_from_history(self, algorithm_type: str, problem_size: int) -> float:
        """
        Estimate based on historical performance data.

        Args:
            algorithm_type: Type of algorithm
            problem_size: Size parameter

        Returns:
            Estimated time based on history, or 0 if no data
        """
        # This would typically load from a performance database
        # For now, return 0 (no historical data)
        return 0

    def format_time_estimate(self, estimate: ProgressEstimate) -> str:
        """
        Format a progress estimate into a human-readable string.

        Args:
            estimate: ProgressEstimate object

        Returns:
            Formatted string with time estimates
        """

        def format_time(seconds: float) -> str:
            if seconds < 60:
                return f"{seconds:.1f}s"
            elif seconds < 3600:
                return f"{seconds/60:.1f}m"
            else:
                return f"{seconds/3600:.1f}h"

        remaining = format_time(estimate.estimated_remaining_time)
        total = format_time(estimate.estimated_total_time)
        progress = f"{estimate.current_progress:.1f}%"
        confidence = f"{estimate.confidence_level:.1f}"

        return f"{progress} complete, {remaining} remaining (est. total: {total}, confidence: {confidence})"

    def get_optimal_chunk_size(self, algorithm_type: str, total_size: int) -> int:
        """
        Calculate optimal chunk size for progress reporting.

        Args:
            algorithm_type: Type of algorithm
            total_size: Total problem size

        Returns:
            Recommended chunk size for progress updates
        """
        if algorithm_type in ["prime_sieve", "matrix_multiplication"]:
            # For computationally intensive algorithms, update less frequently
            return max(1, total_size // 100)
        elif algorithm_type in ["symbolic_computation"]:
            # For variable-time algorithms, update more frequently
            return max(1, total_size // 1000)
        else:
            # Default chunk size
            return max(1, total_size // 200)

    def should_update_progress(
        self,
        current_step: int,
        total_steps: int,
        last_update_step: int,
        chunk_size: int,
    ) -> bool:
        """
        Determine if progress should be updated at current step.

        Args:
            current_step: Current step number
            total_steps: Total steps
            last_update_step: Last step where progress was updated
            chunk_size: Minimum steps between updates

        Returns:
            True if progress should be updated
        """
        # Always update at the beginning and end
        if current_step == 0 or current_step == total_steps - 1:
            return True

        # Update based on chunk size
        if current_step - last_update_step >= chunk_size:
            return True

        # Update at certain percentage milestones
        progress = current_step / total_steps
        milestones = [0.1, 0.25, 0.5, 0.75, 0.9]
        for milestone in milestones:
            if abs(progress - milestone) < 0.01:  # Within 1% of milestone
                return True

        return False


class AdaptiveProgressEstimator(ProgressEstimator):
    """
    Adaptive progress estimator that learns from past computations.

    This class extends the base estimator with learning capabilities
    to improve accuracy over time.
    """

    def __init__(self):
        super().__init__()
        self.performance_history = {}  # Store historical performance data

    def record_performance(
        self,
        algorithm_type: str,
        problem_size: int,
        actual_time: float,
        success: bool = True,
    ):
        """
        Record actual performance for learning.

        Args:
            algorithm_type: Type of algorithm
            problem_size: Size parameter
            actual_time: Actual computation time
            success: Whether computation was successful
        """
        key = f"{algorithm_type}_{problem_size}"

        if key not in self.performance_history:
            self.performance_history[key] = []

        self.performance_history[key].append(
            {"time": actual_time, "success": success, "timestamp": time.time()}
        )

        # Keep only recent history (last 10 entries)
        if len(self.performance_history[key]) > 10:
            self.performance_history[key] = self.performance_history[key][-10:]

    def _estimate_from_history(self, algorithm_type: str, problem_size: int) -> float:
        """
        Estimate time based on historical performance data.

        Args:
            algorithm_type: Type of algorithm
            problem_size: Size parameter

        Returns:
            Estimated time based on history
        """
        key = f"{algorithm_type}_{problem_size}"

        if key in self.performance_history:
            history = self.performance_history[key]
            successful_runs = [entry["time"] for entry in history if entry["success"]]

            if successful_runs:
                # Use weighted average of recent runs
                weights = [0.1 * (1.1**i) for i in range(len(successful_runs))]
                weights = [w / sum(weights) for w in weights]

                estimated_time = sum(t * w for t, w in zip(successful_runs, weights))
                return estimated_time

        return 0


# Global estimator instance
_progress_estimator = None


def get_progress_estimator() -> ProgressEstimator:
    """Get the global progress estimator instance."""
    global _progress_estimator
    if _progress_estimator is None:
        _progress_estimator = AdaptiveProgressEstimator()
    return _progress_estimator


# Convenience functions
def estimate_computation_time(algorithm_type: str, problem_size: int) -> float:
    """
    Convenience function to estimate computation time.

    Args:
        algorithm_type: Type of algorithm
        problem_size: Size parameter

    Returns:
        Estimated time in seconds
    """
    estimator = get_progress_estimator()
    profile = estimator.algorithm_profiles.get(algorithm_type, {})
    if profile:
        return estimator._estimate_by_complexity(profile, problem_size, 1)
    return 0


def format_progress_message(current: int, total: int, elapsed: float) -> str:
    """
    Convenience function to format a progress message.

    Args:
        current: Current step
        total: Total steps
        elapsed: Elapsed time

    Returns:
        Formatted progress message
    """
    estimator = get_progress_estimator()
    estimate = estimator.estimate_progress("generic", current, total, elapsed)
    return estimator.format_time_estimate(estimate)


# Example usage
if __name__ == "__main__":
    # Test the progress estimator
    estimator = get_progress_estimator()

    # Test different algorithm types
    test_cases = [
        ("prime_sieve", 100000),
        ("matrix_multiplication", 100),
        ("fft", 1024),
        ("optimization_gradient", 1000),
    ]

    print("Progress Estimator Test")
    print("=" * 40)

    for algorithm, size in test_cases:
        estimated_time = estimate_computation_time(algorithm, size)
        print("12")

    print("\nTesting progress estimation during computation...")
    total_steps = 100
    start_time = time.time()

    for step in range(total_steps):
        elapsed = time.time() - start_time

        # Simulate computation
        import time as time_module

        time_module.sleep(0.01)

        # Estimate progress
        estimate = estimator.estimate_progress(
            "generic", step + 1, total_steps, elapsed
        )
        progress_msg = estimator.format_time_estimate(estimate)

        if step % 20 == 0:  # Print every 20 steps
            print("3")

    print("\nTest completed!")
