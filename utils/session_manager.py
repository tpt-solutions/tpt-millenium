#!/usr/bin/env python3
"""
Session Management System for TPT Millennium
Provides save/load functionality for computation sessions and results.
"""

import json
import os
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

from version import __version__


class SessionManager:
    """Manages saving and loading of computation sessions and results."""

    def __init__(self, sessions_dir="sessions"):
        """
        Initialize the session manager.

        Args:
            sessions_dir (str): Directory to store session files
        """
        self.sessions_dir = Path(sessions_dir)
        self.sessions_dir.mkdir(exist_ok=True)

    def save_session(
        self, session_data: Dict[str, Any], session_name: Optional[str] = None
    ) -> str:
        """
        Save a computation session to disk.

        Args:
            session_data (dict): Session data to save
            session_name (str, optional): Custom session name

        Returns:
            str: Path to the saved session file
        """
        if session_name is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            session_name = f"session_{timestamp}"

        # Every session carries the same run fields, even if the caller
        # built the dict by hand (12.15).
        parameters = session_data.get("parameters") or {}
        session_data.setdefault("problem", "Unknown")
        session_data.setdefault("parameters", parameters)
        session_data.setdefault("timestamp", datetime.now().isoformat())
        session_data.setdefault("software_version", __version__)
        session_data.setdefault(
            "precision", parameters.get("precision", "not specified")
        )

        # Add metadata
        session_data["_metadata"] = {
            "saved_at": datetime.now().isoformat(),
            "session_name": session_name,
            "version": __version__,
        }

        session_file = self.sessions_dir / f"{session_name}.json"

        try:
            with open(session_file, "w") as f:
                json.dump(session_data, f, indent=2, default=str)

            print(f"Session saved: {session_file}")
            return str(session_file)

        except Exception as e:
            print(f"Failed to save session: {e}")
            raise

    def load_session(self, session_file: str) -> Dict[str, Any]:
        """
        Load a computation session from disk.

        Args:
            session_file (str): Path to the session file

        Returns:
            dict: Loaded session data
        """
        session_path = Path(session_file)

        if not session_path.exists():
            raise FileNotFoundError(f"Session file not found: {session_file}")

        try:
            with open(session_path, "r") as f:
                session_data = json.load(f)

            print(f"Session loaded: {session_file}")
            return session_data

        except Exception as e:
            print(f"Failed to load session: {e}")
            raise

    def list_sessions(self) -> List[Dict[str, Any]]:
        """
        List all available sessions with metadata.

        Returns:
            list: List of session information dictionaries
        """
        sessions = []

        for session_file in self.sessions_dir.glob("*.json"):
            try:
                with open(session_file, "r") as f:
                    data = json.load(f)

                metadata = data.get("_metadata", {})
                sessions.append(
                    {
                        "filename": session_file.name,
                        "filepath": str(session_file),
                        "name": metadata.get("session_name", session_file.stem),
                        "saved_at": metadata.get("saved_at", "Unknown"),
                        "version": metadata.get("version", "Unknown"),
                        "size": session_file.stat().st_size,
                    }
                )

            except Exception as e:
                # Skip corrupted session files
                print(f"Warning: Could not read session file {session_file}: {e}")
                continue

        # Sort by modification time (newest first)
        sessions.sort(key=lambda x: x.get("saved_at", ""), reverse=True)
        return sessions

    def delete_session(self, session_file: str) -> bool:
        """
        Delete a session file.

        Args:
            session_file (str): Path to the session file

        Returns:
            bool: True if deleted successfully
        """
        session_path = Path(session_file)

        try:
            if session_path.exists():
                session_path.unlink()
                print(f"Session deleted: {session_file}")
                return True
            else:
                print(f"Session file not found: {session_file}")
                return False

        except Exception as e:
            print(f"Failed to delete session: {e}")
            return False

    def create_session_data(
        self,
        problem_name: str,
        parameters: Dict[str, Any],
        results: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """
        Create a standardized session data structure.

        Args:
            problem_name (str): Name of the mathematical problem
            parameters (dict): Computation parameters
            results (dict, optional): Computation results

        Returns:
            dict: Standardized session data
        """
        session_data = {
            "problem": problem_name,
            "parameters": parameters,
            "timestamp": datetime.now().isoformat(),
            "software_version": __version__,
            "precision": parameters.get("precision", "not specified"),
        }

        if results:
            session_data["results"] = results

        return session_data

    def export_session_summary(self, session_data: Dict[str, Any], output_file: str):
        """
        Export a human-readable summary of a session.

        Args:
            session_data (dict): Session data
            output_file (str): Output file path
        """
        try:
            with open(output_file, "w") as f:
                f.write("TPT Millennium Session Summary\n")
                f.write("=" * 40 + "\n\n")

                metadata = session_data.get("_metadata", {})
                f.write(f"Session Name: {metadata.get('session_name', 'Unknown')}\n")
                f.write(f"Saved At: {metadata.get('saved_at', 'Unknown')}\n")
                f.write(f"Version: {metadata.get('version', 'Unknown')}\n\n")

                f.write(f"Problem: {session_data.get('problem', 'Unknown')}\n")
                f.write(f"Timestamp: {session_data.get('timestamp', 'Unknown')}\n\n")

                f.write("Parameters:\n")
                parameters = session_data.get("parameters", {})
                for key, value in parameters.items():
                    f.write(f"  {key}: {value}\n")

                results = session_data.get("results")
                if results:
                    f.write("\nResults Summary:\n")
                    # Add basic result summary logic here
                    f.write(f"  Results available: {len(results)} items\n")

            print(f"Session summary exported: {output_file}")

        except Exception as e:
            print(f"Failed to export session summary: {e}")
            raise


# Global session manager instance
_session_manager = None


def get_session_manager():
    """Get the global session manager instance."""
    global _session_manager
    if _session_manager is None:
        _session_manager = SessionManager()
    return _session_manager


def save_session(
    session_data: Dict[str, Any], session_name: Optional[str] = None
) -> str:
    """Convenience function to save a session."""
    manager = get_session_manager()
    return manager.save_session(session_data, session_name)


def load_session(session_file: str) -> Dict[str, Any]:
    """Convenience function to load a session."""
    manager = get_session_manager()
    return manager.load_session(session_file)


def list_sessions() -> List[Dict[str, Any]]:
    """Convenience function to list sessions."""
    manager = get_session_manager()
    return manager.list_sessions()


if __name__ == "__main__":
    # Test the session manager
    manager = get_session_manager()

    # Create test session data
    test_session = manager.create_session_data(
        problem_name="Riemann Hypothesis",
        parameters={"height": 1000000, "zeros": 10, "precision": 30},
        results={"verified_zeros": 8, "computation_time": 2.5},
    )

    # Save session
    session_file = manager.save_session(test_session, "test_session")
    print(f"Saved test session: {session_file}")

    # Load session
    loaded_session = manager.load_session(session_file)
    print(f"Loaded session problem: {loaded_session.get('problem')}")

    # List sessions
    sessions = manager.list_sessions()
    print(f"Available sessions: {len(sessions)}")

    # Export summary
    summary_file = "test_session_summary.txt"
    manager.export_session_summary(loaded_session, summary_file)
    print(f"Exported summary: {summary_file}")

    print("Session manager test completed successfully!")
