#!/usr/bin/env python3
"""
Test runner for TPT Millennium application.
Runs all unit tests and generates a comprehensive test report.
"""

import json
import os
import sys
import time
import unittest
from datetime import datetime

# Report output contains emoji; avoid UnicodeEncodeError on legacy Windows consoles.
for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        _stream.reconfigure(errors="replace")

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def run_all_tests():
    """Run all unit tests and return results."""
    # Discover all tests
    loader = unittest.TestLoader()
    start_dir = os.path.join(os.path.dirname(__file__), "tests")
    suite = loader.discover(start_dir, pattern="test_*.py")

    # Run tests with verbose output
    runner = unittest.TextTestRunner(verbosity=2, stream=sys.stdout)
    result = runner.run(suite)

    return result


def generate_test_report(result, execution_time):
    """Generate a comprehensive test report."""
    report = {
        "timestamp": datetime.now().isoformat(),
        "execution_time_seconds": execution_time,
        "summary": {
            "tests_run": result.testsRun,
            "failures": len(result.failures),
            "errors": len(result.errors),
            "skipped": len(result.skipped),
            "successful": len(result.failures) == 0 and len(result.errors) == 0,
        },
        "failures": [],
        "errors": [],
        "skipped": [],
    }

    # Add failure details
    for test, traceback in result.failures:
        report["failures"].append({"test": str(test), "traceback": traceback})

    # Add error details
    for test, traceback in result.errors:
        report["errors"].append({"test": str(test), "traceback": traceback})

    # Add skipped test details
    for test, reason in result.skipped:
        report["skipped"].append({"test": str(test), "reason": reason})

    return report


def save_report(report, filename=None):
    """Save test report to file."""
    if filename is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"test_report_{timestamp}.json"

    # Create reports directory if it doesn't exist
    reports_dir = "test_reports"
    os.makedirs(reports_dir, exist_ok=True)

    filepath = os.path.join(reports_dir, filename)

    with open(filepath, "w") as f:
        json.dump(report, f, indent=2)

    return filepath


def print_summary(report):
    """Print a human-readable test summary."""
    print("\n" + "=" * 60)
    print("TEST SUMMARY REPORT")
    print("=" * 60)

    summary = report["summary"]
    execution_time = report["execution_time_seconds"]

    print(f"Execution Time: {execution_time:.2f} seconds")
    print(f"Tests Run: {summary['tests_run']}")
    print(f"Failures: {summary['failures']}")
    print(f"Errors: {summary['errors']}")
    print(f"Skipped: {summary['skipped']}")

    if summary["successful"]:
        print("✅ ALL TESTS PASSED!")
        print("🎉 The application is ready for production use.")
    else:
        print("❌ SOME TESTS FAILED!")
        print("Please review the failures and errors above.")

    print(f"\nDetailed report saved to: {report.get('filepath', 'N/A')}")

    # Print failure details if any
    if summary["failures"] > 0:
        print(f"\nFAILURES ({summary['failures']}):")
        for i, failure in enumerate(report["failures"][:5], 1):  # Show first 5
            print(f"  {i}. {failure['test']}")

    if summary["errors"] > 0:
        print(f"\nERRORS ({summary['errors']}):")
        for i, error in enumerate(report["errors"][:5], 1):  # Show first 5
            print(f"  {i}. {error['test']}")


def main():
    """Main test runner function."""
    print("TPT Millennium - Comprehensive Test Suite")
    print("=" * 50)
    print(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()

    start_time = time.time()

    try:
        # Run all tests
        result = run_all_tests()

        execution_time = time.time() - start_time

        # Generate report
        report = generate_test_report(result, execution_time)

        # Save report
        report_file = save_report(report)
        report["filepath"] = report_file

        # Print summary
        print_summary(report)

        # Return appropriate exit code
        return 0 if report["summary"]["successful"] else 1

    except Exception as e:
        print(f"Test execution failed: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
