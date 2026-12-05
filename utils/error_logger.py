#!/usr/bin/env python3
"""
Error Logging System for TPT Millennium
Provides centralized logging for errors, warnings, and application events.
"""

import logging
import logging.handlers
import os
import sys
from datetime import datetime
from pathlib import Path


class ErrorLogger:
    """Centralized error logging system for TPT Millennium."""

    def __init__(self, log_dir="logs", max_bytes=1048576, backup_count=5):
        """
        Initialize the error logger.

        Args:
            log_dir (str): Directory to store log files
            max_bytes (int): Maximum size of each log file in bytes
            backup_count (int): Number of backup log files to keep
        """
        self.log_dir = Path(log_dir)
        self.log_dir.mkdir(exist_ok=True)

        # Create logger
        self.logger = logging.getLogger("tpt_millennium")
        self.logger.setLevel(logging.DEBUG)

        # Remove any existing handlers
        self.logger.handlers.clear()

        # Create formatters
        detailed_formatter = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - %(funcName)s:%(lineno)d - %(message)s"
        )
        simple_formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(message)s"
        )

        # Console handler (for development)
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.INFO)
        console_handler.setFormatter(simple_formatter)
        self.logger.addHandler(console_handler)

        # File handler for all logs
        all_log_file = self.log_dir / "tpt_millennium.log"
        file_handler = logging.handlers.RotatingFileHandler(
            all_log_file, maxBytes=max_bytes, backupCount=backup_count
        )
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(detailed_formatter)
        self.logger.addHandler(file_handler)

        # File handler for errors only
        error_log_file = self.log_dir / "errors.log"
        error_handler = logging.handlers.RotatingFileHandler(
            error_log_file, maxBytes=max_bytes, backupCount=backup_count
        )
        error_handler.setLevel(logging.ERROR)
        error_handler.setFormatter(detailed_formatter)
        self.logger.addHandler(error_handler)

        # Log initialization
        self.logger.info("TPT Millennium Error Logger initialized")
        self.logger.info(f"Log directory: {self.log_dir.absolute()}")

    def log_computation_start(self, problem_name, parameters):
        """Log the start of a computation."""
        self.logger.info(f"Starting computation: {problem_name}")
        self.logger.debug(f"Parameters: {parameters}")

    def log_computation_end(self, problem_name, duration, success=True):
        """Log the end of a computation."""
        status = "completed successfully" if success else "failed"
        self.logger.info(
            f"Computation {status}: {problem_name} (duration: {duration:.2f}s)"
        )

    def log_computation_error(self, problem_name, error, parameters=None):
        """Log a computation error."""
        self.logger.error(f"Computation error in {problem_name}: {str(error)}")
        if parameters:
            self.logger.debug(f"Error parameters: {parameters}")

    def log_export(self, export_type, filename, success=True):
        """Log an export operation."""
        status = "successful" if success else "failed"
        self.logger.info(f"Export {status}: {export_type} -> {filename}")

    def log_user_action(self, action, details=None):
        """Log a user action."""
        message = f"User action: {action}"
        if details:
            message += f" ({details})"
        self.logger.info(message)

    def log_system_info(self):
        """Log system information."""
        import platform
        import sys

        system_info = {
            "platform": platform.platform(),
            "python_version": sys.version,
            "architecture": platform.architecture(),
            "processor": platform.processor(),
        }

        self.logger.info("System Information:")
        for key, value in system_info.items():
            self.logger.info(f"  {key}: {value}")

    def get_recent_errors(self, limit=10):
        """Get the most recent error messages."""
        error_log_file = self.log_dir / "errors.log"
        if not error_log_file.exists():
            return []

        try:
            with open(error_log_file, "r") as f:
                lines = f.readlines()
                return [line.strip() for line in lines[-limit:]]
        except Exception as e:
            self.logger.error(f"Failed to read error log: {e}")
            return []

    def cleanup_old_logs(self, days_to_keep=30):
        """Clean up log files older than specified days."""
        import time

        current_time = time.time()
        max_age = days_to_keep * 24 * 60 * 60  # Convert to seconds

        for log_file in self.log_dir.glob("*.log*"):
            if log_file.stat().st_mtime < (current_time - max_age):
                try:
                    log_file.unlink()
                    self.logger.info(f"Cleaned up old log file: {log_file.name}")
                except Exception as e:
                    self.logger.error(
                        f"Failed to clean up log file {log_file.name}: {e}"
                    )


# Global logger instance
_logger_instance = None


def get_logger():
    """Get the global logger instance."""
    global _logger_instance
    if _logger_instance is None:
        _logger_instance = ErrorLogger()
    return _logger_instance


def log_error(message, exc_info=None):
    """Log an error message."""
    logger = get_logger()
    logger.logger.error(message, exc_info=exc_info)


def log_warning(message):
    """Log a warning message."""
    logger = get_logger()
    logger.logger.warning(message)


def log_info(message):
    """Log an info message."""
    logger = get_logger()
    logger.logger.info(message)


def log_debug(message):
    """Log a debug message."""
    logger = get_logger()
    logger.logger.debug(message)


# Convenience functions for common logging scenarios
def log_computation_start(problem_name, parameters):
    """Log computation start."""
    logger = get_logger()
    logger.log_computation_start(problem_name, parameters)


def log_computation_end(problem_name, duration, success=True):
    """Log computation end."""
    logger = get_logger()
    logger.log_computation_end(problem_name, duration, success)


def log_computation_error(problem_name, error, parameters=None):
    """Log computation error."""
    logger = get_logger()
    logger.log_computation_error(problem_name, error, parameters)


def log_export(export_type, filename, success=True):
    """Log export operation."""
    logger = get_logger()
    logger.log_export(export_type, filename, success)


def log_user_action(action, details=None):
    """Log a user action."""
    logger = get_logger()
    logger.log_user_action(action, details)


if __name__ == "__main__":
    # Test the logger
    logger = get_logger()

    # Log system info
    logger.log_system_info()

    # Test different log levels
    log_info("Testing info logging")
    log_warning("Testing warning logging")
    log_error("Testing error logging")
    log_debug("Testing debug logging")

    # Test computation logging
    log_computation_start("Riemann Hypothesis", {"height": 1000000, "zeros": 10})
    log_computation_end("Riemann Hypothesis", 2.5, success=True)

    # Test export logging
    log_export("PDF", "results.pdf", success=True)

    print("Error logging test completed. Check logs directory for output files.")
