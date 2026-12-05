#!/usr/bin/env python3
"""
GUI Testing Script for TPT Millennium
Tests all GUI components and functionality without displaying windows.
"""

import os
import sys
from pathlib import Path

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def test_gui_imports():
    """Test all GUI-related imports."""
    print("🔍 Testing GUI imports...")

    try:
        from PyQt6.QtCore import Qt
        from PyQt6.QtWidgets import (
            QApplication,
            QMainWindow,
            QTabWidget,
            QVBoxLayout,
            QWidget,
        )

        print("  ✅ PyQt6 imports successful")

        from gui.main_window import MainWindow

        print("  ✅ Main window import successful")

        from problems.bsd_conjecture import BSDConjectureWidget
        from problems.p_vs_np import PvsNPWidget
        from problems.riemann_zeros import RiemannZerosWidget
        from problems.waring_problem import WaringProblemWidget

        print("  ✅ Problem widget imports successful")

        from utils.error_logger import get_logger
        from utils.result_exporter import ResultExporter

        print("  ✅ Utility imports successful")

        return True
    except ImportError as e:
        print(f"  ❌ Import failed: {e}")
        return False


def test_widget_creation():
    """Test creation of all GUI widgets."""
    print("🔍 Testing widget creation...")

    try:
        # Create QApplication (required for widget creation)
        from PyQt6.QtWidgets import QApplication

        app = QApplication.instance()
        if app is None:
            app = QApplication([])

        # Test main window creation
        from gui.main_window import MainWindow

        main_window = MainWindow()
        print("  ✅ Main window created successfully")

        # Test problem widget creation
        from problems.riemann_zeros import RiemannZerosWidget

        riemann_widget = RiemannZerosWidget()
        print("  ✅ Riemann zeros widget created")

        from problems.bsd_conjecture import BSDConjectureWidget

        bsd_widget = BSDConjectureWidget()
        print("  ✅ BSD conjecture widget created")

        from problems.waring_problem import WaringProblemWidget

        waring_widget = WaringProblemWidget()
        print("  ✅ Waring problem widget created")

        from problems.p_vs_np import PvsNPWidget

        pvsnp_widget = PvsNPWidget()
        print("  ✅ P vs NP widget created")

        # Test widget methods
        widgets = [riemann_widget, bsd_widget, waring_widget, pvsnp_widget]
        for widget in widgets:
            assert hasattr(
                widget, "start_computation"
            ), f"Widget missing start_computation method"
            assert hasattr(
                widget, "stop_computation"
            ), f"Widget missing stop_computation method"
            assert hasattr(widget, "get_results"), f"Widget missing get_results method"
            assert callable(
                getattr(widget, "start_computation")
            ), f"start_computation not callable"
            assert callable(
                getattr(widget, "stop_computation")
            ), f"stop_computation not callable"
            assert callable(getattr(widget, "get_results")), f"get_results not callable"

        print("  ✅ All widget methods validated")

        # Clean up
        del main_window, riemann_widget, bsd_widget, waring_widget, pvsnp_widget

        return True
    except Exception as e:
        print(f"  ❌ Widget creation failed: {e}")
        return False


def test_main_window_components():
    """Test main window component creation."""
    print("🔍 Testing main window components...")

    try:
        from PyQt6.QtWidgets import QApplication, QTabWidget

        app = QApplication.instance()
        if app is None:
            app = QApplication([])

        from gui.main_window import MainWindow

        main_window = MainWindow()

        # Test tab widget
        assert hasattr(main_window, "problem_tabs"), "Missing problem_tabs"
        assert isinstance(
            main_window.problem_tabs, QTabWidget
        ), "problem_tabs not QTabWidget"
        assert (
            main_window.problem_tabs.count() == 4
        ), f"Expected 4 tabs, got {main_window.problem_tabs.count()}"
        print("  ✅ Tab widget validated")

        # Test individual tabs
        tab_names = [
            "Riemann Hypothesis",
            "Birch-Swinnerton-Dyer",
            "Waring's Problem",
            "P vs NP",
        ]
        for i, expected_name in enumerate(tab_names):
            actual_name = main_window.problem_tabs.tabText(i)
            assert (
                actual_name == expected_name
            ), f"Tab {i}: expected '{expected_name}', got '{actual_name}'"
        print("  ✅ Tab names validated")

        # Test result display
        assert hasattr(main_window, "results_display"), "Missing results_display"
        assert (
            main_window.results_display.isReadOnly()
        ), "Results display should be read-only"
        print("  ✅ Results display validated")

        # Test progress bar
        assert hasattr(main_window, "progress_bar"), "Missing progress_bar"
        assert main_window.progress_bar.minimum() == 0, "Progress bar min should be 0"
        assert (
            main_window.progress_bar.maximum() == 100
        ), "Progress bar max should be 100"
        print("  ✅ Progress bar validated")

        # Test control buttons
        assert hasattr(main_window, "start_button"), "Missing start_button"
        assert hasattr(main_window, "stop_button"), "Missing stop_button"
        assert hasattr(main_window, "export_button"), "Missing export_button"
        print("  ✅ Control buttons validated")

        # Test status bar
        assert hasattr(main_window, "status_bar"), "Missing status_bar"
        print("  ✅ Status bar validated")

        # Test menu bar
        menubar = main_window.menuBar()
        assert menubar is not None, "Missing menu bar"
        menu_names = [action.text() for action in menubar.actions()]
        assert "File" in menu_names, "Missing File menu"
        assert "Help" in menu_names, "Missing Help menu"
        print("  ✅ Menu bar validated")

        # Clean up
        del main_window

        return True
    except Exception as e:
        print(f"  ❌ Main window component test failed: {e}")
        return False


def test_keyboard_shortcuts():
    """Test keyboard shortcuts functionality."""
    print("🔍 Testing keyboard shortcuts...")

    try:
        from PyQt6.QtWidgets import QApplication

        app = QApplication.instance()
        if app is None:
            app = QApplication([])

        from gui.main_window import MainWindow

        main_window = MainWindow()

        # Check that shortcuts were added
        actions = main_window.actions()
        shortcut_texts = [
            action.shortcut().toString() for action in actions if action.shortcut()
        ]

        print(f"  Found shortcuts: {shortcut_texts}")

        expected_shortcuts = [
            "Ctrl+R",
            "Ctrl+T",
            "Ctrl+E",
            "Ctrl+1",
            "Ctrl+2",
            "Ctrl+3",
            "Ctrl+4",
            "Ctrl+Q",
        ]
        for shortcut in expected_shortcuts:
            assert shortcut in shortcut_texts, f"Missing keyboard shortcut: {shortcut}"

        # Check F1 separately (it's on the menu action)
        menubar = main_window.menuBar()
        help_menu = None
        for action in menubar.actions():
            if action.text() == "Help":
                help_menu = action.menu()
                break

        if help_menu:
            for action in help_menu.actions():
                if action.shortcut().toString() == "F1":
                    print("  ✅ F1 shortcut found on Help menu")
                    break
            else:
                print("  ❌ F1 shortcut not found on Help menu")
                return False

        print("  ✅ All keyboard shortcuts validated")

        # Clean up
        del main_window

        return True
    except Exception as e:
        print(f"  ❌ Keyboard shortcuts test failed: {e}")
        return False


def test_error_logger_integration():
    """Test error logger integration with GUI."""
    print("🔍 Testing error logger integration...")

    try:
        from utils.error_logger import get_logger, log_user_action

        # Test logger creation
        logger = get_logger()
        assert logger is not None, "Logger creation failed"
        print("  ✅ Logger instance created")

        # Test logging directory creation
        from pathlib import Path

        logs_dir = Path("logs")
        assert logs_dir.exists(), "Logs directory not created"
        print("  ✅ Logs directory created")

        # Test user action logging
        log_user_action("GUI test", "Testing logger integration")
        print("  ✅ User action logging works")

        # Test system info logging (should have been called during main window init)
        # This is tested indirectly through the main window test

        return True
    except Exception as e:
        print(f"  ❌ Error logger integration test failed: {e}")
        return False


def test_export_integration():
    """Test export system integration."""
    print("🔍 Testing export system integration...")

    try:
        from utils.result_exporter import ResultExporter

        # Test exporter creation
        exporter = ResultExporter()
        assert exporter is not None, "ResultExporter creation failed"
        print("  ✅ ResultExporter created")

        # Test export directory creation
        from pathlib import Path

        exports_dir = Path("exports")
        assert exports_dir.exists(), "Exports directory not created"
        print("  ✅ Exports directory created")

        # Test export method existence
        assert hasattr(exporter, "export_results"), "Missing export_results method"
        assert callable(
            getattr(exporter, "export_results")
        ), "export_results not callable"
        print("  ✅ Export methods validated")

        return True
    except Exception as e:
        print(f"  ❌ Export integration test failed: {e}")
        return False


def test_problem_widget_parameters():
    """Test problem widget parameter validation."""
    print("🔍 Testing problem widget parameters...")

    try:
        from PyQt6.QtWidgets import QApplication

        app = QApplication.instance()
        if app is None:
            app = QApplication([])

        # Test Riemann widget parameters
        from problems.riemann_zeros import RiemannZerosWidget

        riemann = RiemannZerosWidget()

        # Check parameter inputs exist
        assert hasattr(riemann, "start_height_input"), "Missing start height input"
        assert hasattr(riemann, "num_zeros_input"), "Missing num zeros input"
        assert hasattr(riemann, "precision_input"), "Missing precision input"
        print("  ✅ Riemann widget parameters validated")

        # Test BSD widget parameters
        from problems.bsd_conjecture import BSDConjectureWidget

        bsd = BSDConjectureWidget()

        assert hasattr(bsd, "curve_type_combo"), "Missing curve type combo"
        assert hasattr(bsd, "start_conductor_input"), "Missing conductor input"
        assert hasattr(bsd, "num_curves_input"), "Missing num curves input"
        print("  ✅ BSD widget parameters validated")

        # Test Waring widget parameters
        from problems.waring_problem import WaringProblemWidget

        waring = WaringProblemWidget()

        assert hasattr(waring, "k_input"), "Missing k input"
        assert hasattr(waring, "max_n_input"), "Missing max n input"
        assert hasattr(waring, "check_bounds_checkbox"), "Missing bounds checkbox"
        print("  ✅ Waring widget parameters validated")

        # Test P vs NP widget parameters
        from problems.p_vs_np import PvsNPWidget

        pvsnp = PvsNPWidget()

        assert hasattr(pvsnp, "reduction_radio"), "Missing reduction radio"
        assert hasattr(pvsnp, "separation_radio"), "Missing separation radio"
        assert hasattr(pvsnp, "randomized_radio"), "Missing randomized radio"
        assert hasattr(pvsnp, "size_input"), "Missing size input"
        print("  ✅ P vs NP widget parameters validated")

        # Clean up
        del riemann, bsd, waring, pvsnp

        return True
    except Exception as e:
        print(f"  ❌ Problem widget parameters test failed: {e}")
        return False


def run_gui_tests():
    """Run all GUI tests."""
    print("🖥️ TPT Millennium GUI Testing Suite")
    print("=" * 50)
    print("Testing all GUI components and functionality...")
    print("Note: Tests run without displaying windows for CI/CD compatibility")
    print()

    tests = [
        ("GUI Imports", test_gui_imports),
        ("Widget Creation", test_widget_creation),
        ("Main Window Components", test_main_window_components),
        ("Keyboard Shortcuts", test_keyboard_shortcuts),
        ("Error Logger Integration", test_error_logger_integration),
        ("Export Integration", test_export_integration),
        ("Problem Widget Parameters", test_problem_widget_parameters),
    ]

    passed = 0
    total = len(tests)

    for test_name, test_func in tests:
        try:
            if test_func():
                print(f"✅ {test_name}: PASSED")
                passed += 1
            else:
                print(f"❌ {test_name}: FAILED")
        except Exception as e:
            print(f"❌ {test_name}: ERROR - {e}")
        print()

    print("=" * 50)
    print("🎯 GUI TESTING SUMMARY")
    print("=" * 50)
    print(f"Tests Passed: {passed}/{total}")
    print(".1f")

    if passed == total:
        print("✅ All GUI tests passed! The application is ready for manual testing.")
        return True
    else:
        print("❌ Some GUI tests failed. Please check the errors above.")
        return False


if __name__ == "__main__":
    print("Starting TPT Millennium GUI Testing...")

    success = run_gui_tests()

    if success:
        print("\n🎉 GUI testing completed successfully!")
        print("All components validated and ready for use.")
    else:
        print("\n💥 GUI testing found issues.")
        print("Please fix the reported problems before release.")
        sys.exit(1)
