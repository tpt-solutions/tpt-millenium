#!/usr/bin/env python3
"""
Computation History System for TPT Millennium
Tracks and manages history of computational results and sessions.
"""

import json
import os
from collections import deque
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

from version import __version__


class ComputationHistory:
    """Manages computation history with automatic cleanup and search capabilities."""

    def __init__(self, history_dir="history", max_entries=100):
        """
        Initialize the computation history manager.

        Args:
            history_dir (str): Directory to store history files
            max_entries (int): Maximum number of history entries to keep
        """
        self.history_dir = Path(history_dir)
        self.history_dir.mkdir(exist_ok=True)
        self.max_entries = max_entries
        self.history_file = self.history_dir / "computation_history.json"
        self.history = self._load_history()

    def _load_history(self) -> List[Dict[str, Any]]:
        """Load history from disk."""
        if not self.history_file.exists():
            return []

        try:
            with open(self.history_file, "r") as f:
                data = json.load(f)
                return data.get("history", [])
        except Exception as e:
            print(f"Warning: Could not load history file: {e}")
            return []

    def _save_history(self):
        """Save history to disk."""
        try:
            data = {
                "history": self.history,
                "metadata": {
                    "last_updated": datetime.now().isoformat(),
                    "max_entries": self.max_entries,
                    "total_entries": len(self.history),
                },
            }
            with open(self.history_file, "w") as f:
                json.dump(data, f, indent=2, default=str)
        except Exception as e:
            print(f"Error saving history: {e}")

    def add_entry(
        self,
        problem_name: str,
        parameters: Dict[str, Any],
        results: Dict[str, Any],
        computation_time: float,
        status: str = "completed",
    ):
        """
        Add a new computation entry to history.

        Args:
            problem_name (str): Name of the mathematical problem
            parameters (dict): Computation parameters
            results (dict): Computation results
            computation_time (float): Time taken for computation
            status (str): Computation status (completed, failed, interrupted)
        """
        entry = {
            "id": f"{datetime.now().strftime('%Y%m%d_%H%M%S')}_{problem_name.lower().replace(' ', '_')}",
            "timestamp": datetime.now().isoformat(),
            "problem": problem_name,
            "parameters": parameters,
            "results": results,
            "computation_time": computation_time,
            "status": status,
        }

        self.history.append(entry)

        # Maintain maximum entries limit (keep newest)
        if len(self.history) > self.max_entries:
            self.history = self.history[-self.max_entries :]

        self._save_history()

    def get_recent_entries(self, limit: int = 10) -> List[Dict[str, Any]]:
        """
        Get recent computation entries.

        Args:
            limit (int): Maximum number of entries to return

        Returns:
            list: Recent computation entries
        """
        return self.history[-limit:][::-1]  # Return in reverse chronological order

    def search_entries(
        self,
        problem: Optional[str] = None,
        status: Optional[str] = None,
        date_from: Optional[str] = None,
        date_to: Optional[str] = None,
    ) -> List[Dict[str, Any]]:
        """
        Search computation history with filters.

        Args:
            problem (str, optional): Filter by problem name
            status (str, optional): Filter by status
            date_from (str, optional): Filter from date (ISO format)
            date_to (str, optional): Filter to date (ISO format)

        Returns:
            list: Filtered computation entries
        """
        filtered = self.history.copy()

        if problem:
            filtered = [e for e in filtered if problem.lower() in e["problem"].lower()]

        if status:
            filtered = [e for e in filtered if e["status"] == status]

        if date_from:
            from_dt = datetime.fromisoformat(date_from)
            filtered = [
                e for e in filtered if datetime.fromisoformat(e["timestamp"]) >= from_dt
            ]

        if date_to:
            to_dt = datetime.fromisoformat(date_to)
            filtered = [
                e for e in filtered if datetime.fromisoformat(e["timestamp"]) <= to_dt
            ]

        return filtered[::-1]  # Return in reverse chronological order

    def get_entry_by_id(self, entry_id: str) -> Optional[Dict[str, Any]]:
        """
        Get a specific entry by ID.

        Args:
            entry_id (str): Entry ID

        Returns:
            dict or None: Entry data if found
        """
        for entry in self.history:
            if entry["id"] == entry_id:
                return entry
        return None

    def clear_history(self):
        """Clear all history entries."""
        self.history = []
        self._save_history()

    def get_statistics(self) -> Dict[str, Any]:
        """
        Get statistics about computation history.

        Returns:
            dict: History statistics
        """
        if not self.history:
            return {"total_computations": 0, "problems": {}, "avg_time": 0}

        problems = {}
        total_time = 0
        completed_count = 0

        for entry in self.history:
            problem = entry["problem"]
            problems[problem] = problems.get(problem, 0) + 1

            if entry["status"] == "completed":
                total_time += entry["computation_time"]
                completed_count += 1

        return {
            "total_computations": len(self.history),
            "completed_computations": completed_count,
            "problems": problems,
            "avg_computation_time": (
                total_time / completed_count if completed_count > 0 else 0
            ),
            "date_range": {
                "oldest": (
                    min(e["timestamp"] for e in self.history) if self.history else None
                ),
                "newest": (
                    max(e["timestamp"] for e in self.history) if self.history else None
                ),
            },
        }

    def export_history(self, output_file: str, format: str = "json"):
        """
        Export computation history to file.

        Args:
            output_file (str): Output file path
            format (str): Export format (json or csv)
        """
        try:
            if format.lower() == "json":
                with open(output_file, "w") as f:
                    json.dump(
                        {
                            "history": self.history,
                            "statistics": self.get_statistics(),
                            "exported_at": datetime.now().isoformat(),
                        },
                        f,
                        indent=2,
                        default=str,
                    )

            elif format.lower() == "csv":
                import csv

                with open(output_file, "w", newline="") as f:
                    if self.history:
                        fieldnames = [
                            "id",
                            "timestamp",
                            "problem",
                            "status",
                            "computation_time",
                        ]
                        # Add parameter keys
                        param_keys = set()
                        for entry in self.history:
                            param_keys.update(entry["parameters"].keys())
                        fieldnames.extend(sorted(param_keys))

                        writer = csv.DictWriter(f, fieldnames=fieldnames)
                        writer.writeheader()

                        for entry in self.history:
                            row = {
                                "id": entry["id"],
                                "timestamp": entry["timestamp"],
                                "problem": entry["problem"],
                                "status": entry["status"],
                                "computation_time": entry["computation_time"],
                            }
                            row.update(entry["parameters"])
                            writer.writerow(row)

            print(f"History exported to: {output_file}")

        except Exception as e:
            print(f"Error exporting history: {e}")
            raise


# Computation Recovery System
class ComputationRecovery:
    """Manages recovery from interrupted computations."""

    def __init__(self, recovery_dir="recovery"):
        """
        Initialize the computation recovery manager.

        Args:
            recovery_dir (str): Directory to store recovery files
        """
        self.recovery_dir = Path(recovery_dir)
        self.recovery_dir.mkdir(exist_ok=True)

    def save_computation_state(
        self,
        computation_id: str,
        problem_name: str,
        parameters: Dict[str, Any],
        current_state: Dict[str, Any],
    ):
        """
        Save the current state of a computation for recovery.

        Args:
            computation_id (str): Unique ID for the computation
            problem_name (str): Name of the mathematical problem
            parameters (dict): Computation parameters
            current_state (dict): Current computation state
        """
        recovery_data = {
            "computation_id": computation_id,
            "problem": problem_name,
            "parameters": parameters,
            "current_state": current_state,
            "timestamp": datetime.now().isoformat(),
            "version": __version__,
        }

        recovery_file = self.recovery_dir / f"{computation_id}_recovery.json"
        try:
            with open(recovery_file, "w") as f:
                json.dump(recovery_data, f, indent=2, default=str)
        except Exception as e:
            print(f"Error saving recovery state: {e}")

    def load_computation_state(self, computation_id: str) -> Optional[Dict[str, Any]]:
        """
        Load a saved computation state for recovery.

        Args:
            computation_id (str): Unique ID for the computation

        Returns:
            dict or None: Recovery data if available
        """
        recovery_file = self.recovery_dir / f"{computation_id}_recovery.json"
        if not recovery_file.exists():
            return None

        try:
            with open(recovery_file, "r") as f:
                return json.load(f)
        except Exception as e:
            print(f"Error loading recovery state: {e}")
            return None

    def list_recoverable_computations(self) -> List[Dict[str, Any]]:
        """
        List all recoverable computations.

        Returns:
            list: List of recoverable computation info
        """
        recoverable = []
        for recovery_file in self.recovery_dir.glob("*_recovery.json"):
            try:
                with open(recovery_file, "r") as f:
                    data = json.load(f)
                    recoverable.append(
                        {
                            "computation_id": data["computation_id"],
                            "problem": data["problem"],
                            "timestamp": data["timestamp"],
                            "file": str(recovery_file),
                        }
                    )
            except Exception as e:
                print(f"Error reading recovery file {recovery_file}: {e}")
                continue

        # Sort by timestamp (newest first)
        recoverable.sort(key=lambda x: x["timestamp"], reverse=True)
        return recoverable

    def delete_recovery_state(self, computation_id: str):
        """
        Delete a recovery state file.

        Args:
            computation_id (str): Unique ID for the computation
        """
        recovery_file = self.recovery_dir / f"{computation_id}_recovery.json"
        try:
            if recovery_file.exists():
                recovery_file.unlink()
        except Exception as e:
            print(f"Error deleting recovery state: {e}")

    def cleanup_old_recovery_files(self, max_age_days: int = 7):
        """
        Clean up old recovery files.

        Args:
            max_age_days (int): Maximum age in days for recovery files
        """
        from datetime import timedelta

        cutoff_time = datetime.now() - timedelta(days=max_age_days)

        for recovery_file in self.recovery_dir.glob("*_recovery.json"):
            try:
                file_time = datetime.fromtimestamp(recovery_file.stat().st_mtime)
                if file_time < cutoff_time:
                    recovery_file.unlink()
                    print(f"Cleaned up old recovery file: {recovery_file}")
            except Exception as e:
                print(f"Error checking recovery file age: {e}")


# Global computation recovery instance
_computation_recovery = None


def get_computation_recovery():
    """Get the global computation recovery instance."""
    global _computation_recovery
    if _computation_recovery is None:
        _computation_recovery = ComputationRecovery()
    return _computation_recovery


def save_computation_state(
    computation_id: str,
    problem_name: str,
    parameters: Dict[str, Any],
    current_state: Dict[str, Any],
):
    """Convenience function to save computation state."""
    recovery = get_computation_recovery()
    recovery.save_computation_state(
        computation_id, problem_name, parameters, current_state
    )


def load_computation_state(computation_id: str) -> Optional[Dict[str, Any]]:
    """Convenience function to load computation state."""
    recovery = get_computation_recovery()
    return recovery.load_computation_state(computation_id)


def list_recoverable_computations() -> List[Dict[str, Any]]:
    """Convenience function to list recoverable computations."""
    recovery = get_computation_recovery()
    return recovery.list_recoverable_computations()


# Global computation history instance
_computation_history = None


def get_computation_history():
    """Get the global computation history instance."""
    global _computation_history
    if _computation_history is None:
        _computation_history = ComputationHistory()
    return _computation_history


def add_computation_entry(
    problem_name: str,
    parameters: Dict[str, Any],
    results: Dict[str, Any],
    computation_time: float,
    status: str = "completed",
):
    """Convenience function to add a computation entry."""
    history = get_computation_history()
    history.add_entry(problem_name, parameters, results, computation_time, status)


def get_recent_computations(limit: int = 10) -> List[Dict[str, Any]]:
    """Convenience function to get recent computations."""
    history = get_computation_history()
    return history.get_recent_entries(limit)


if __name__ == "__main__":
    # Test the computation history
    history = get_computation_history()

    # Add test entries
    history.add_entry(
        problem_name="Riemann Hypothesis",
        parameters={"height": 1000000, "zeros": 10, "precision": 30},
        results={"verified_zeros": 8, "computation_time": 2.5},
        computation_time=2.5,
        status="completed",
    )

    history.add_entry(
        problem_name="Waring's Problem",
        parameters={"k": 3, "max_n": 100},
        results={"g_3": 9, "computation_time": 1.2},
        computation_time=1.2,
        status="completed",
    )

    # Get recent entries
    recent = history.get_recent_entries(5)
    print(f"Recent computations: {len(recent)}")

    # Get statistics
    stats = history.get_statistics()
    print(f"Total computations: {stats['total_computations']}")
    print(f"Problems: {stats['problems']}")

    # Export history
    history.export_history("computation_history_export.json")
    history.export_history("computation_history_export.csv", format="csv")

    print("Computation history test completed successfully!")
