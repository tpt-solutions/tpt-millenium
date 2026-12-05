#!/usr/bin/env python3
"""
Theme Management System for TPT Millennium
Provides light and dark theme support for the GUI.
"""

import json
from pathlib import Path
from typing import Any, Dict


class ThemeManager:
    """Manages application themes (light/dark mode)."""

    def __init__(self, themes_dir="themes"):
        """
        Initialize the theme manager.

        Args:
            themes_dir (str): Directory containing theme files
        """
        self.themes_dir = Path(themes_dir)
        self.themes_dir.mkdir(exist_ok=True)
        self.current_theme = "light"
        self.themes = self._load_themes()

    def _load_themes(self) -> Dict[str, Dict[str, Any]]:
        """Load available themes."""
        themes = {}

        # Default light theme
        themes["light"] = {
            "name": "Light",
            "stylesheet": """
                QMainWindow, QWidget {
                    background-color: #f8f9fa;
                    color: #212529;
                }

                QTabWidget::pane {
                    border: 1px solid #dee2e6;
                    background-color: #ffffff;
                }

                QTabBar::tab {
                    background-color: #e9ecef;
                    border: 1px solid #dee2e6;
                    padding: 8px 16px;
                    margin-right: 2px;
                    color: #495057;
                }

                QTabBar::tab:selected {
                    background-color: #ffffff;
                    border-bottom: 2px solid #007bff;
                    color: #007bff;
                }

                QTabBar::tab:hover {
                    background-color: #f8f9fa;
                }

                QPushButton {
                    background-color: #007bff;
                    color: white;
                    border: none;
                    padding: 8px 16px;
                    border-radius: 4px;
                }

                QPushButton:hover {
                    background-color: #0056b3;
                }

                QPushButton:pressed {
                    background-color: #004085;
                }

                QPushButton:disabled {
                    background-color: #6c757d;
                }

                QLineEdit, QSpinBox, QTextEdit {
                    border: 1px solid #ced4da;
                    border-radius: 4px;
                    padding: 6px 12px;
                    background-color: white;
                    color: #495057;
                }

                QLineEdit:focus, QSpinBox:focus, QTextEdit:focus {
                    border-color: #007bff;
                    outline: none;
                }

                QProgressBar {
                    border: 1px solid #ced4da;
                    border-radius: 4px;
                    text-align: center;
                }

                QProgressBar::chunk {
                    background-color: #007bff;
                    border-radius: 3px;
                }

                QGroupBox {
                    font-weight: bold;
                    border: 1px solid #dee2e6;
                    border-radius: 4px;
                    margin-top: 1ex;
                    padding-top: 10px;
                }

                QGroupBox::title {
                    subcontrol-origin: margin;
                    left: 10px;
                    padding: 0 5px 0 5px;
                }

                QLabel {
                    color: #495057;
                }

                QStatusBar {
                    background-color: #e9ecef;
                    border-top: 1px solid #dee2e6;
                    color: #495057;
                }

                QMenuBar {
                    background-color: #ffffff;
                    border-bottom: 1px solid #dee2e6;
                }

                QMenuBar::item {
                    background-color: transparent;
                    padding: 4px 8px;
                }

                QMenuBar::item:selected {
                    background-color: #007bff;
                    color: white;
                }

                QMenu {
                    background-color: #ffffff;
                    border: 1px solid #dee2e6;
                }

                QMenu::item {
                    padding: 4px 20px;
                }

                QMenu::item:selected {
                    background-color: #007bff;
                    color: white;
                }

                /* Problem description boxes (12.10): colours follow the theme. */
                QLabel#problemDescription {
                    border: 1px solid #dee2e6;
                    padding: 10px;
                }
                QLabel#problemGuidance {
                    background-color: #e8f4f8;
                    border: 1px solid #4a90e2;
                    border-radius: 3px;
                    padding: 8px;
                }
                QLabel#problemDescription[tint="riemann"] {
                    background-color: #f0f8ff;
                }
                QLabel#problemDescription[tint="bsd"] {
                    background-color: #f0fff0;
                }
                QLabel#problemDescription[tint="hodge"] {
                    background-color: #f5f5dc;
                }
                QLabel#problemDescription[tint="navier_stokes"] {
                    background-color: #e0ffff;
                }
                QLabel#problemDescription[tint="p_vs_np"] {
                    background-color: #fff0f5;
                }
                QLabel#problemDescription[tint="waring"] {
                    background-color: #fffacd;
                }
                QLabel#problemDescription[tint="yang_mills"] {
                    background-color: #e6e6fa;
                }
            """,
        }

        # Default dark theme
        themes["dark"] = {
            "name": "Dark",
            "stylesheet": """
                QMainWindow, QWidget {
                    background-color: #212529;
                    color: #f8f9fa;
                }

                QTabWidget::pane {
                    border: 1px solid #495057;
                    background-color: #343a40;
                }

                QTabBar::tab {
                    background-color: #495057;
                    border: 1px solid #6c757d;
                    padding: 8px 16px;
                    margin-right: 2px;
                    color: #f8f9fa;
                }

                QTabBar::tab:selected {
                    background-color: #343a40;
                    border-bottom: 2px solid #007bff;
                    color: #007bff;
                }

                QTabBar::tab:hover {
                    background-color: #6c757d;
                }

                QPushButton {
                    background-color: #007bff;
                    color: white;
                    border: none;
                    padding: 8px 16px;
                    border-radius: 4px;
                }

                QPushButton:hover {
                    background-color: #0056b3;
                }

                QPushButton:pressed {
                    background-color: #004085;
                }

                QPushButton:disabled {
                    background-color: #6c757d;
                }

                QLineEdit, QSpinBox, QTextEdit {
                    border: 1px solid #6c757d;
                    border-radius: 4px;
                    padding: 6px 12px;
                    background-color: #495057;
                    color: #f8f9fa;
                }

                QLineEdit:focus, QSpinBox:focus, QTextEdit:focus {
                    border-color: #007bff;
                    outline: none;
                }

                QProgressBar {
                    border: 1px solid #6c757d;
                    border-radius: 4px;
                    text-align: center;
                    background-color: #495057;
                    color: #f8f9fa;
                }

                QProgressBar::chunk {
                    background-color: #007bff;
                    border-radius: 3px;
                }

                QGroupBox {
                    font-weight: bold;
                    border: 1px solid #6c757d;
                    border-radius: 4px;
                    margin-top: 1ex;
                    padding-top: 10px;
                    color: #f8f9fa;
                }

                QGroupBox::title {
                    subcontrol-origin: margin;
                    left: 10px;
                    padding: 0 5px 0 5px;
                }

                QLabel {
                    color: #f8f9fa;
                }

                QStatusBar {
                    background-color: #343a40;
                    border-top: 1px solid #6c757d;
                    color: #f8f9fa;
                }

                QMenuBar {
                    background-color: #343a40;
                    border-bottom: 1px solid #6c757d;
                }

                QMenuBar::item {
                    background-color: transparent;
                    padding: 4px 8px;
                    color: #f8f9fa;
                }

                QMenuBar::item:selected {
                    background-color: #007bff;
                    color: white;
                }

                QMenu {
                    background-color: #343a40;
                    border: 1px solid #6c757d;
                }

                QMenu::item {
                    padding: 4px 20px;
                    color: #f8f9fa;
                }

                QMenu::item:selected {
                    background-color: #007bff;
                    color: white;
                }

                /* Problem description boxes (12.10): colours follow the theme. */
                QLabel#problemDescription {
                    border: 1px solid #495057;
                    padding: 10px;
                }
                QLabel#problemGuidance {
                    background-color: #1c3340;
                    border: 1px solid #4a90e2;
                    border-radius: 3px;
                    padding: 8px;
                }
                QLabel#problemDescription[tint="riemann"] {
                    background-color: #1c2a38;
                }
                QLabel#problemDescription[tint="bsd"] {
                    background-color: #1c3020;
                }
                QLabel#problemDescription[tint="hodge"] {
                    background-color: #34321f;
                }
                QLabel#problemDescription[tint="navier_stokes"] {
                    background-color: #1b3536;
                }
                QLabel#problemDescription[tint="p_vs_np"] {
                    background-color: #3a2430;
                }
                QLabel#problemDescription[tint="waring"] {
                    background-color: #363419;
                }
                QLabel#problemDescription[tint="yang_mills"] {
                    background-color: #2a2740;
                }
            """,
        }

        # Try to load custom themes from files
        for theme_file in self.themes_dir.glob("*.json"):
            try:
                with open(theme_file, "r") as f:
                    theme_data = json.load(f)
                    theme_name = theme_data.get("name", theme_file.stem)
                    themes[theme_name.lower()] = theme_data
            except Exception as e:
                print(f"Warning: Could not load theme {theme_file}: {e}")

        return themes

    def get_available_themes(self) -> Dict[str, str]:
        """
        Get list of available themes.

        Returns:
            dict: Theme key -> theme name mapping
        """
        return {key: theme["name"] for key, theme in self.themes.items()}

    def set_theme(self, theme_key: str) -> bool:
        """
        Set the current theme.

        Args:
            theme_key (str): Theme key to set

        Returns:
            bool: True if theme was set successfully
        """
        if theme_key in self.themes:
            self.current_theme = theme_key
            return True
        return False

    def get_current_theme(self) -> str:
        """
        Get the current theme key.

        Returns:
            str: Current theme key
        """
        return self.current_theme

    def get_theme_stylesheet(self, theme_key: str = None) -> str:
        """
        Get the stylesheet for a theme.

        Args:
            theme_key (str, optional): Theme key, uses current theme if None

        Returns:
            str: CSS stylesheet for the theme
        """
        if theme_key is None:
            theme_key = self.current_theme

        theme = self.themes.get(theme_key)
        if theme:
            return theme.get("stylesheet", "")
        return ""

    def save_theme(self, theme_key: str, theme_data: Dict[str, Any]):
        """
        Save a custom theme to disk.

        Args:
            theme_key (str): Theme key
            theme_data (dict): Theme data
        """
        theme_file = self.themes_dir / f"{theme_key}.json"
        try:
            with open(theme_file, "w") as f:
                json.dump(theme_data, f, indent=2)
            # Reload themes
            self.themes = self._load_themes()
        except Exception as e:
            print(f"Error saving theme: {e}")
            raise

    def toggle_theme(self) -> str:
        """
        Toggle between light and dark themes.

        Returns:
            str: New theme key
        """
        if self.current_theme == "light":
            self.set_theme("dark")
            return "dark"
        else:
            self.set_theme("light")
            return "light"


# Global theme manager instance
_theme_manager = None


def get_theme_manager():
    """Get the global theme manager instance."""
    global _theme_manager
    if _theme_manager is None:
        _theme_manager = ThemeManager()
    return _theme_manager


def apply_theme_to_widget(widget, theme_key: str = None):
    """
    Apply a theme to a Qt widget.

    Args:
        widget: Qt widget to apply theme to
        theme_key (str, optional): Theme key, uses current theme if None
    """
    manager = get_theme_manager()
    stylesheet = manager.get_theme_stylesheet(theme_key)
    widget.setStyleSheet(stylesheet)


if __name__ == "__main__":
    # Test the theme manager
    manager = get_theme_manager()

    print("Available themes:")
    for key, name in manager.get_available_themes().items():
        print(f"  {key}: {name}")

    print(f"\nCurrent theme: {manager.get_current_theme()}")

    # Toggle theme
    new_theme = manager.toggle_theme()
    print(f"Toggled to theme: {new_theme}")

    # Get stylesheet
    stylesheet = manager.get_theme_stylesheet()
    print(f"Stylesheet length: {len(stylesheet)} characters")

    print("Theme manager test completed successfully!")
