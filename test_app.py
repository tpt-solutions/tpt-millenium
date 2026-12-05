#!/usr/bin/env python3
"""
Test script for TPT Millennium application.
Tests imports and basic functionality without running the GUI.
"""

import os
import sys

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def test_imports():
    """Test that all modules can be imported."""
    print("Testing imports...")

    try:
        from gui.main_window import MainWindow

        print("✓ Main window import successful")
    except ImportError as e:
        print(f"✗ Main window import failed: {e}")
        return False

    # Test Millennium Prize Problems
    try:
        from problems.riemann_zeros import RiemannZerosWidget

        print("✓ Riemann zeros widget import successful")
    except ImportError as e:
        print(f"✗ Riemann zeros widget import failed: {e}")
        return False

    try:
        from problems.bsd_conjecture import BSDConjectureWidget

        print("✓ BSD conjecture widget import successful")
    except ImportError as e:
        print(f"✗ BSD conjecture widget import failed: {e}")
        return False

    try:
        from problems.waring_problem import WaringProblemWidget

        print("✓ Waring problem widget import successful")
    except ImportError as e:
        print(f"✗ Waring problem widget import failed: {e}")
        return False

    try:
        from problems.p_vs_np import PvsNPWidget

        print("✓ P vs NP widget import successful")
    except ImportError as e:
        print(f"✗ P vs NP widget import failed: {e}")
        return False

    try:
        from problems.yang_mills import YangMillsWidget

        print("✓ Yang-Mills widget import successful")
    except ImportError as e:
        print(f"✗ Yang-Mills widget import failed: {e}")
        return False

    try:
        from problems.navier_stokes import NavierStokesWidget

        print("✓ Navier-Stokes widget import successful")
    except ImportError as e:
        print(f"✗ Navier-Stokes widget import failed: {e}")
        return False

    try:
        from problems.hodge_conjecture import HodgeConjectureWidget

        print("✓ Hodge conjecture widget import successful")
    except ImportError as e:
        print(f"✗ Hodge conjecture widget import failed: {e}")
        return False

    try:
        from problems.hilbert_16th import Hilbert16thWidget

        print("✓ Hilbert's 16th problem widget import successful")
    except ImportError as e:
        print(f"✗ Hilbert's 16th problem widget import failed: {e}")
        return False

    # Test Additional Problems
    try:
        from problems.smale_problems import SmaleProblemsWidget

        print("✓ Smale's problems widget import successful")
    except ImportError as e:
        print(f"✗ Smale's problems widget import failed: {e}")
        return False

    try:
        from problems.landau_problems import LandauProblemsWidget

        print("✓ Landau's problems widget import successful")
    except ImportError as e:
        print(f"✗ Landau's problems widget import failed: {e}")
        return False

    try:
        from problems.karamata_problems import KaramataProblemsWidget

        print("✓ Karamata's problems widget import successful")
    except ImportError as e:
        print(f"✗ Karamata's problems widget import failed: {e}")
        return False

    # Test utilities
    try:
        from utils.result_exporter import ResultExporter

        print("✓ Result exporter import successful")
    except ImportError as e:
        print(f"✗ Result exporter import failed: {e}")
        return False

    return True


def test_result_exporter():
    """Test the result exporter functionality."""
    print("\nTesting result exporter...")

    try:
        from utils.result_exporter import ResultExporter

        exporter = ResultExporter()

        # Test data
        test_data = {
            "problem": "Test Problem",
            "parameter1": "value1",
            "parameter2": 42,
            "results_text": "Test results\nLine 2",
            "timestamp": "2025-01-01 12:00:00",
        }

        # Test export (this will create files)
        success = exporter.export_results(test_data, "TestProblem")
        if success:
            print("✓ Result export successful")
            return True
        else:
            print("✗ Result export failed")
            return False

    except Exception as e:
        print(f"✗ Result exporter test failed: {e}")
        return False


def test_widget_creation():
    """Test that widgets can be created (without GUI)."""
    print("\nTesting widget creation...")

    try:
        # We can't actually create Qt widgets without a QApplication,
        # but we can test that the classes exist and have the right methods
        from problems.riemann_zeros import RiemannZerosWidget

        # Check that the class has required methods
        required_methods = ["start_computation", "stop_computation", "get_results"]
        for method in required_methods:
            if hasattr(RiemannZerosWidget, method):
                print(f"✓ RiemannZerosWidget has {method} method")
            else:
                print(f"✗ RiemannZerosWidget missing {method} method")
                return False

        return True

    except Exception as e:
        print(f"✗ Widget creation test failed: {e}")
        return False


def main():
    """Run all tests."""
    print("TPT Millennium Test Suite")
    print("=" * 40)

    all_passed = True

    # Test imports
    if not test_imports():
        all_passed = False

    # Test result exporter
    if not test_result_exporter():
        all_passed = False

    # Test widget creation
    if not test_widget_creation():
        all_passed = False

    print("\n" + "=" * 40)
    if all_passed:
        print("✓ All tests passed! The application is ready to run.")
        print("\nTo start the GUI application, run:")
        print("python main.py")
    else:
        print("✗ Some tests failed. Please check the errors above.")

    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(main())
