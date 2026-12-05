"""
Main window for TPT Millennium application.
"""

import time

from PyQt6.QtCore import Qt, QThread, pyqtSignal
from PyQt6.QtGui import QAction, QFont
from PyQt6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QMenu,
    QMenuBar,
    QMessageBox,
    QProgressBar,
    QPushButton,
    QSplitter,
    QStatusBar,
    QTabWidget,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

from problems.registry import get_problem_specs
from utils.computation_history import (
    add_computation_entry,
    get_computation_history,
    get_computation_recovery,
    list_recoverable_computations,
)
from utils.error_logger import (
    get_logger,
    log_computation_end,
    log_computation_error,
    log_computation_start,
    log_error,
    log_export,
    log_user_action,
)
from utils.result_exporter import ResultExporter
from utils.session_manager import (
    get_session_manager,
    list_sessions,
    load_session,
    save_session,
)
from utils.theme_manager import apply_theme_to_widget, get_theme_manager
from version import __version__


class MainWindow(QMainWindow):
    """Main application window."""

    def __init__(self):
        super().__init__()
        # Initialize logger
        self.logger = get_logger()
        self.logger.log_system_info()
        log_user_action("Application started", f"TPT Millennium v{__version__}")

        self.result_exporter = ResultExporter()
        self.init_ui()
        self.init_menu()
        self.setWindowTitle("TPT Millennium - Theoretical Problems Toolkit")
        self.resize(1200, 800)

    def init_ui(self):
        """Initialize the user interface."""
        # Create central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Main layout
        layout = QVBoxLayout(central_widget)

        # Create splitter for resizable panels
        splitter = QSplitter(Qt.Orientation.Horizontal)

        # Left panel - Problem tabs
        self.problem_tabs = QTabWidget()
        self.problem_tabs.setMinimumWidth(400)

        # Add problem widgets from the registry (built-in and entry-point problems)
        self.problem_widgets = []
        self.problem_titles = []
        for spec in get_problem_specs():
            try:
                widget = spec.load_widget_class()()
            except Exception as exc:
                log_error(f"Could not load problem '{spec.key}': {exc}", exc_info=True)
                continue
            self.problem_widgets.append(widget)
            self.problem_titles.append(spec.title)
            self.problem_tabs.addTab(widget, f"{spec.title}  [{spec.status}]")

        # Right panel - Results and log
        results_widget = QWidget()
        results_layout = QVBoxLayout(results_widget)

        # Results display
        results_label = QLabel("Computational Results")
        results_label.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        results_layout.addWidget(results_label)

        self.results_display = QTextEdit()
        self.results_display.setReadOnly(True)
        self.results_display.setFont(QFont("Consolas", 10))

        # Add helpful interpretation guide at the top
        interpretation_guide = """
🔍 HOW TO INTERPRET YOUR RESULTS:

🎯 RIEMANN HYPOTHESIS:
• Finding zeros NOT on the critical line (Re(s) ≠ 1/2) would DISPROVE the hypothesis!
• Verifying many zeros ARE on the critical line supports the hypothesis
• Any counterexample = MAJOR breakthrough

🧮 P vs NP:
• Finding an efficient algorithm for NP-complete problems would prove P=NP
• Proving certain problems are fundamentally hard supports P≠NP
• New complexity results = valuable contribution

🔢 BSD CONJECTURE:
• Curves where L(E,1) = 0 but rank > 0 (or vice versa) disprove BSD
• Verifying BSD holds for new curves supports the conjecture
• Counterexamples = breakthrough in number theory

📐 WARING'S PROBLEM:
• Finding a smaller g(k) than currently known = improvement
• Computing g(k) for larger k values = contribution
• Better bounds = useful for additive number theory

⚛️ YANG-MILLS:
• Evidence of mass gap (positive particle masses) supports conjecture
• Finding massless particles could disprove it
• New mass spectrum data = valuable

🌊 NAVIER-STOKES:
• Smooth solutions for all time = supports conjecture
• Finding singularities/discontinuities = breakthrough
• Turbulence patterns = useful for fluid dynamics

🎭 HODGE CONJECTURE:
• Cohomology classes not coming from algebraic cycles = counterexample
• Verifying algebraic nature = supports conjecture
• New algebraic cycles = contribution

💡 GENERAL GUIDELINES:
• Export results if you find anything unusual or unexpected
• Compare with known mathematical results
• Document your parameters and methodology
• Share if you discover new patterns or anomalies

"""
        self.results_display.setPlainText(interpretation_guide)
        results_layout.addWidget(self.results_display)

        # Progress bar
        progress_layout = QHBoxLayout()
        progress_layout.addWidget(QLabel("Progress:"))
        self.progress_bar = QProgressBar()
        self.progress_bar.setRange(0, 100)
        progress_layout.addWidget(self.progress_bar)
        results_layout.addLayout(progress_layout)

        # Control buttons
        button_layout = QHBoxLayout()

        self.start_button = QPushButton("Start Computation")
        self.start_button.clicked.connect(self.start_computation)
        button_layout.addWidget(self.start_button)

        self.stop_button = QPushButton("Stop")
        self.stop_button.clicked.connect(self.stop_computation)
        self.stop_button.setEnabled(False)
        button_layout.addWidget(self.stop_button)

        self.export_button = QPushButton("Export Results")
        self.export_button.clicked.connect(self.export_results)
        button_layout.addWidget(self.export_button)

        results_layout.addLayout(button_layout)

        # Add panels to splitter
        splitter.addWidget(self.problem_tabs)
        splitter.addWidget(results_widget)
        splitter.setSizes([400, 800])

        layout.addWidget(splitter)

        # Connect problem widget signals to main window
        self.connect_problem_signals()

        # Status bar
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_bar.showMessage("Ready")

    def connect_problem_signals(self):
        """Connect signals from problem widgets to main window slots."""
        # Connect each problem widget's signals to main window
        for widget in self.problem_widgets:
            # Connect results signal to main results display
            if hasattr(widget, "computation_thread") and hasattr(
                widget.computation_thread, "result_ready"
            ):
                widget.computation_thread.result_ready.connect(self.update_results)

            # Connect progress signal to main progress bar
            if hasattr(widget, "computation_thread") and hasattr(
                widget.computation_thread, "progress_updated"
            ):
                widget.computation_thread.progress_updated.connect(self.update_progress)

            # Connect completion signal to main window
            if hasattr(widget, "computation_thread") and hasattr(
                widget.computation_thread, "finished_signal"
            ):
                widget.computation_thread.finished_signal.connect(
                    self.computation_finished
                )

    def init_menu(self):
        """Initialize the menu bar."""
        menubar = self.menuBar()

        # File menu
        file_menu = menubar.addMenu("File")

        export_action = QAction("Export Results...", self)
        export_action.triggered.connect(self.export_results)
        file_menu.addAction(export_action)

        file_menu.addSeparator()

        exit_action = QAction("Exit", self)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)

        # Session menu
        session_menu = menubar.addMenu("Session")

        save_session_action = QAction("Save Session...", self)
        save_session_action.triggered.connect(self.save_session)
        save_session_action.setShortcut("Ctrl+S")
        session_menu.addAction(save_session_action)

        load_session_action = QAction("Load Session...", self)
        load_session_action.triggered.connect(self.load_session)
        load_session_action.setShortcut("Ctrl+L")
        session_menu.addAction(load_session_action)

        session_menu.addSeparator()

        manage_sessions_action = QAction("Manage Sessions...", self)
        manage_sessions_action.triggered.connect(self.manage_sessions)
        session_menu.addAction(manage_sessions_action)

        # History menu
        history_menu = menubar.addMenu("History")

        view_history_action = QAction("View History...", self)
        view_history_action.triggered.connect(self.view_history)
        view_history_action.setShortcut("Ctrl+H")
        history_menu.addAction(view_history_action)

        history_menu.addSeparator()

        export_history_action = QAction("Export History...", self)
        export_history_action.triggered.connect(self.export_history)
        history_menu.addAction(export_history_action)

        clear_history_action = QAction("Clear History", self)
        clear_history_action.triggered.connect(self.clear_history)
        history_menu.addAction(clear_history_action)

        # Recovery menu
        recovery_menu = menubar.addMenu("Recovery")

        recover_computation_action = QAction("Recover Computation...", self)
        recover_computation_action.triggered.connect(self.recover_computation)
        recovery_menu.addAction(recover_computation_action)

        recovery_menu.addSeparator()

        cleanup_recovery_action = QAction("Cleanup Old Recovery Files", self)
        cleanup_recovery_action.triggered.connect(self.cleanup_recovery_files)
        recovery_menu.addAction(cleanup_recovery_action)

        # View menu
        view_menu = menubar.addMenu("View")

        # Theme submenu
        theme_menu = view_menu.addMenu("Theme")

        # Get available themes
        theme_manager = get_theme_manager()
        available_themes = theme_manager.get_available_themes()

        # Add theme actions
        self.theme_actions = {}
        for theme_key, theme_name in available_themes.items():
            theme_action = QAction(theme_name, self)
            theme_action.setCheckable(True)
            theme_action.setChecked(theme_key == theme_manager.get_current_theme())
            theme_action.triggered.connect(
                lambda checked, key=theme_key: self.change_theme(key)
            )
            theme_menu.addAction(theme_action)
            self.theme_actions[theme_key] = theme_action

        theme_menu.addSeparator()

        toggle_theme_action = QAction("Toggle Light/Dark", self)
        toggle_theme_action.triggered.connect(self.toggle_theme)
        toggle_theme_action.setShortcut("Ctrl+D")
        theme_menu.addAction(toggle_theme_action)

        # Help menu
        help_menu = menubar.addMenu("Help")

        about_action = QAction("About", self)
        about_action.triggered.connect(self.show_about)
        about_action.setShortcut("F1")
        help_menu.addAction(about_action)

        # Add keyboard shortcuts
        self.add_keyboard_shortcuts()

    def start_computation(self):
        """Start the current computation."""
        try:
            current_tab = self.problem_tabs.currentWidget()
            if not hasattr(current_tab, "start_computation"):
                raise AttributeError("Selected problem does not support computation")

            # Check if already computing
            if not self.start_button.isEnabled():
                raise RuntimeError("Computation already in progress")

            self.start_button.setEnabled(False)
            self.stop_button.setEnabled(True)
            self.status_bar.showMessage("Computing...")
            current_tab.start_computation()

        except Exception as e:
            self.status_bar.showMessage(f"Error starting computation: {str(e)}")
            QMessageBox.warning(
                self, "Computation Error", f"Failed to start computation:\n{str(e)}"
            )

    def stop_computation(self):
        """Stop the current computation."""
        current_tab = self.problem_tabs.currentWidget()
        if hasattr(current_tab, "stop_computation"):
            current_tab.stop_computation()
        self.start_button.setEnabled(True)
        self.stop_button.setEnabled(False)
        self.status_bar.showMessage("Stopped")

    def export_results(self):
        """Export current results."""
        current_tab = self.problem_tabs.currentWidget()
        if hasattr(current_tab, "get_results"):
            results = current_tab.get_results()
            if results:
                self.result_exporter.export_results(
                    results, current_tab.__class__.__name__
                )
                QMessageBox.information(
                    self, "Export Complete", "Results have been exported successfully!"
                )
            else:
                QMessageBox.warning(
                    self, "No Results", "No results available to export."
                )

    def show_about(self):
        """Show about dialog."""
        QMessageBox.about(
            self,
            "About TPT Millennium",
            "Theoretical Problems Toolkit for Millennium Prize Problems\n\n"
            "A desktop application for computational exploration of major "
            "mathematical conjectures.\n\n"
            f"Version {__version__}",
        )

    def update_results(self, text):
        """Update the results display with automatic highlighting of interesting results."""
        # Check for interesting patterns and highlight them
        highlighted_text = self.highlight_interesting_results(text)

        # Get current content
        current_content = self.results_display.toPlainText()

        # If this is the first result update, replace the interpretation guide
        if (
            "HOW TO INTERPRET YOUR RESULTS" in current_content
            and "🎯" not in current_content
        ):
            # Keep the interpretation guide but add results after it
            new_content = (
                current_content
                + "\n\n"
                + "=" * 60
                + "\n🎯 COMPUTATION RESULTS:\n"
                + "=" * 60
                + "\n\n"
            )
        else:
            # Append to existing results
            new_content = current_content + "\n"

        # If we found something interesting, add a prominent alert
        if (
            "🚨" in highlighted_text
            or "🎉" in highlighted_text
            or "⭐" in highlighted_text
        ):
            new_content += (
                "\n"
                + "=" * 60
                + "\n🎯 POTENTIAL DISCOVERY DETECTED!\n"
                + "=" * 60
                + "\n\n"
            )

        # Add the highlighted results
        new_content += highlighted_text

        # Update the display
        self.results_display.setPlainText(new_content)

        # Ensure the text is visible (scroll to bottom)
        cursor = self.results_display.textCursor()
        cursor.movePosition(cursor.MoveOperation.End)
        self.results_display.setTextCursor(cursor)

    def highlight_interesting_results(self, text):
        """Automatically detect and highlight interesting results."""
        lines = text.split("\n")
        highlighted_lines = []

        for line in lines:
            original_line = line

            # Riemann Hypothesis - highlight zeros NOT on critical line
            if "Zero" in line and "NOT on critical line" in line:
                line = f"🚨 BREAKTHROUGH! {line} 🚨"
            elif "Zero" in line and "on critical line" in line:
                line = f"✅ {line}"

            # BSD Conjecture - highlight counterexamples
            elif "BSD:" in line and "✗" in line:
                line = f"🚨 POTENTIAL COUNTEREXAMPLE! {line} 🚨"
            elif "BSD:" in line and "✓" in line:
                line = f"✅ {line}"

            # Very small values (potential zeros or special values)
            elif "|" in line and ("e-" in line or "E-" in line):
                # Extract the exponent
                import re

                exp_match = re.search(r"[eE]-(\d+)", line)
                if exp_match:
                    exponent = int(exp_match.group(1))
                    if exponent >= 6:  # Very small values
                        line = f"⭐ INTERESTING SMALL VALUE: {line}"

            # P vs NP - highlight efficient algorithms
            elif "∈ P" in line and "efficient" in text:
                line = f"🎉 EFFICIENT ALGORITHM FOUND! {line} 🎉"

            # Waring's Problem - highlight better bounds
            elif "g(" in line and "≤" in line:
                line = f"📊 BOUND COMPUTED: {line}"

            # Yang-Mills - highlight mass gap evidence
            elif "mass gap" in line.lower():
                line = f"⚛️ MASS SPECTRUM: {line}"

            # Navier-Stokes - highlight singularities
            elif "singularit" in line.lower() or "discontinuit" in line.lower():
                line = f"🌊 FLOW ANOMALY: {line}"

            # Hodge Conjecture - highlight non-algebraic classes
            elif "non-algebraic" in line.lower():
                line = f"🎭 NON-ALGEBRAIC CLASS: {line}"

            # Highlight computation summaries
            elif "Verified zeros:" in line:
                verified_match = re.search(r"Verified zeros: (\d+)/(\d+)", line)
                if verified_match:
                    found = int(verified_match.group(1))
                    total = int(verified_match.group(2))
                    if found > 0:
                        line = f"🎯 ZEROS FOUND: {line} 🎯"
                    elif found == 0:
                        line = f"🤔 NO ZEROS: {line}"

            # Highlight completion messages
            elif "complete" in line.lower() and "computation" in text.lower():
                line = f"🏁 {line} 🏁"

            highlighted_lines.append(line)

        return "\n".join(highlighted_lines)

    def update_progress(self, value):
        """Update the progress bar."""
        self.progress_bar.setValue(value)

    def computation_finished(self):
        """Handle computation completion."""
        self.start_button.setEnabled(True)
        self.stop_button.setEnabled(False)
        self.status_bar.showMessage("Computation completed")

        # Add to computation history
        try:
            current_tab = self.problem_tabs.currentWidget()
            if hasattr(current_tab, "get_results") and hasattr(
                current_tab, "computation_thread"
            ):
                results = current_tab.get_results()
                if results:
                    # Get computation time from the thread if available
                    computation_time = 0.0
                    if (
                        hasattr(current_tab.computation_thread, "start_time")
                        and current_tab.computation_thread.start_time
                    ):
                        computation_time = (
                            time.time() - current_tab.computation_thread.start_time
                        )

                    # Get problem name
                    tab_names = self.problem_titles
                    problem_name = tab_names[self.problem_tabs.currentIndex()]

                    # Get parameters
                    parameters = {}
                    if hasattr(current_tab, "get_parameters"):
                        parameters = current_tab.get_parameters()
                    else:
                        # Fallback: extract from widget attributes
                        if hasattr(current_tab, "start_height_input"):
                            parameters["height"] = current_tab.start_height_input.text()
                        if hasattr(current_tab, "num_zeros_input"):
                            parameters["zeros"] = current_tab.num_zeros_input.value()
                        if hasattr(current_tab, "precision_input"):
                            parameters["precision"] = (
                                current_tab.precision_input.value()
                            )

                    # Add to history
                    add_computation_entry(
                        problem_name=problem_name,
                        parameters=parameters,
                        results=results,
                        computation_time=computation_time,
                        status="completed",
                    )

        except Exception as e:
            print(f"Error adding to computation history: {e}")

    def add_keyboard_shortcuts(self):
        """Add keyboard shortcuts for common actions."""
        # Ctrl+R - Start computation
        start_shortcut = QAction("Start Computation", self)
        start_shortcut.setShortcut("Ctrl+R")
        start_shortcut.triggered.connect(self.start_computation)
        self.addAction(start_shortcut)

        # Ctrl+T - Stop computation
        stop_shortcut = QAction("Stop Computation", self)
        stop_shortcut.setShortcut("Ctrl+T")
        stop_shortcut.triggered.connect(self.stop_computation)
        self.addAction(stop_shortcut)

        # Ctrl+E - Export results
        export_shortcut = QAction("Export Results", self)
        export_shortcut.setShortcut("Ctrl+E")
        export_shortcut.triggered.connect(self.export_results)
        self.addAction(export_shortcut)

        # Ctrl+1-9 - Switch to problem tabs
        for i in range(11):
            tab_shortcut = QAction(f"Switch to Tab {i+1}", self)
            tab_shortcut.setShortcut(f"Ctrl+{i+1}")
            tab_shortcut.triggered.connect(
                lambda checked, tab=i: self.problem_tabs.setCurrentIndex(tab)
            )
            self.addAction(tab_shortcut)

        # Ctrl+Q - Quit application
        quit_shortcut = QAction("Quit Application", self)
        quit_shortcut.setShortcut("Ctrl+Q")
        quit_shortcut.triggered.connect(self.close)
        self.addAction(quit_shortcut)

        # Ctrl+S - Save session
        save_shortcut = QAction("Save Session", self)
        save_shortcut.setShortcut("Ctrl+S")
        save_shortcut.triggered.connect(self.save_session)
        self.addAction(save_shortcut)

        # Ctrl+L - Load session
        load_shortcut = QAction("Load Session", self)
        load_shortcut.setShortcut("Ctrl+L")
        load_shortcut.triggered.connect(self.load_session)
        self.addAction(load_shortcut)

        # Ctrl+H - View history
        history_shortcut = QAction("View History", self)
        history_shortcut.setShortcut("Ctrl+H")
        history_shortcut.triggered.connect(self.view_history)
        self.addAction(history_shortcut)

    def save_session(self):
        """Save current session."""
        try:
            from PyQt6.QtWidgets import QInputDialog

            # Get current problem and parameters
            current_tab = self.problem_tabs.currentWidget()
            current_index = self.problem_tabs.currentIndex()
            tab_names = self.problem_titles
            problem_name = tab_names[current_index]

            # Get parameters from current tab
            parameters = {}
            if hasattr(current_tab, "get_parameters"):
                parameters = current_tab.get_parameters()
            else:
                # Fallback: try to extract from widget attributes
                if hasattr(current_tab, "start_height_input"):
                    parameters["height"] = current_tab.start_height_input.text()
                if hasattr(current_tab, "num_zeros_input"):
                    parameters["zeros"] = current_tab.num_zeros_input.value()
                if hasattr(current_tab, "precision_input"):
                    parameters["precision"] = current_tab.precision_input.value()

            # Get results if available
            results = None
            if hasattr(current_tab, "get_results"):
                results = current_tab.get_results()

            # Create session data
            session_manager = get_session_manager()
            session_data = session_manager.create_session_data(
                problem_name=problem_name, parameters=parameters, results=results
            )

            # Ask for session name
            session_name, ok = QInputDialog.getText(
                self,
                "Save Session",
                "Enter session name:",
                text=f"{problem_name.lower().replace(' ', '_')}_session",
            )

            if ok and session_name:
                session_file = session_manager.save_session(session_data, session_name)
                QMessageBox.information(
                    self,
                    "Session Saved",
                    f"Session saved successfully:\n{session_file}",
                )
                log_user_action("Session saved", f"Name: {session_name}")

        except Exception as e:
            QMessageBox.warning(
                self, "Save Error", f"Failed to save session:\n{str(e)}"
            )

    def load_session(self):
        """Load a session."""
        try:
            from PyQt6.QtWidgets import (
                QDialog,
                QHBoxLayout,
                QInputDialog,
                QListWidget,
                QPushButton,
                QVBoxLayout,
            )

            # Get available sessions
            sessions = list_sessions()

            if not sessions:
                QMessageBox.information(self, "No Sessions", "No saved sessions found.")
                return

            # Create session selection dialog
            dialog = QDialog(self)
            dialog.setWindowTitle("Load Session")
            dialog.resize(400, 300)

            layout = QVBoxLayout(dialog)

            # Session list
            from PyQt6.QtWidgets import QListWidgetItem

            session_list = QListWidget()
            for session in sessions:
                item_text = f"{session['name']} - {session['saved_at'][:19]}"
                item = QListWidgetItem(item_text)
                item.setData(1, session["filepath"])  # Store filepath
                session_list.addItem(item)

            layout.addWidget(session_list)

            # Buttons
            button_layout = QHBoxLayout()
            load_button = QPushButton("Load")
            load_button.clicked.connect(dialog.accept)
            cancel_button = QPushButton("Cancel")
            cancel_button.clicked.connect(dialog.reject)

            button_layout.addWidget(load_button)
            button_layout.addWidget(cancel_button)
            layout.addLayout(button_layout)

            if (
                dialog.exec() == QDialog.DialogCode.Accepted
                and session_list.currentItem()
            ):
                selected_item = session_list.currentItem()
                session_file = selected_item.data(1)

                # Load the session
                session_data = load_session(session_file)

                # Apply session data to UI
                self.apply_session_data(session_data)

                QMessageBox.information(
                    self, "Session Loaded", "Session loaded successfully!"
                )
                log_user_action("Session loaded", f"File: {session_file}")

        except Exception as e:
            QMessageBox.warning(
                self, "Load Error", f"Failed to load session:\n{str(e)}"
            )

    def manage_sessions(self):
        """Manage saved sessions."""
        try:
            from PyQt6.QtWidgets import (
                QDialog,
                QHBoxLayout,
                QListWidget,
                QMessageBox,
                QPushButton,
                QVBoxLayout,
            )

            dialog = QDialog(self)
            dialog.setWindowTitle("Manage Sessions")
            dialog.resize(500, 400)

            layout = QVBoxLayout(dialog)

            # Session list with details
            from PyQt6.QtWidgets import QListWidgetItem

            session_list = QListWidget()

            sessions = list_sessions()
            for session in sessions:
                item_text = f"{session['name']}\n  Saved: {session['saved_at'][:19]}\n  Size: {session['size']} bytes"
                item = QListWidgetItem(item_text)
                item.setData(1, session["filepath"])
                session_list.addItem(item)

            layout.addWidget(session_list)

            # Buttons
            button_layout = QHBoxLayout()

            load_button = QPushButton("Load")
            load_button.clicked.connect(
                lambda: self.load_selected_session(session_list, dialog)
            )

            delete_button = QPushButton("Delete")
            delete_button.clicked.connect(
                lambda: self.delete_selected_session(session_list)
            )

            refresh_button = QPushButton("Refresh")
            refresh_button.clicked.connect(
                lambda: self.refresh_session_list(session_list)
            )

            close_button = QPushButton("Close")
            close_button.clicked.connect(dialog.reject)

            button_layout.addWidget(load_button)
            button_layout.addWidget(delete_button)
            button_layout.addWidget(refresh_button)
            button_layout.addWidget(close_button)

            layout.addLayout(button_layout)

            dialog.exec()

        except Exception as e:
            QMessageBox.warning(
                self, "Manage Sessions Error", f"Failed to manage sessions:\n{str(e)}"
            )

    def apply_session_data(self, session_data):
        """Apply loaded session data to the UI."""
        try:
            problem = session_data.get("problem", "")
            parameters = session_data.get("parameters", {})

            # Switch to appropriate tab
            tab_names = self.problem_titles
            if problem in tab_names:
                tab_index = tab_names.index(problem)
                self.problem_tabs.setCurrentIndex(tab_index)

                # Apply parameters to the widget
                current_tab = self.problem_tabs.currentWidget()
                if hasattr(current_tab, "set_parameters"):
                    current_tab.set_parameters(parameters)
                else:
                    # Fallback: manually set parameters
                    if "height" in parameters and hasattr(
                        current_tab, "start_height_input"
                    ):
                        current_tab.start_height_input.setText(
                            str(parameters["height"])
                        )
                    if "zeros" in parameters and hasattr(
                        current_tab, "num_zeros_input"
                    ):
                        current_tab.num_zeros_input.setValue(int(parameters["zeros"]))
                    if "precision" in parameters and hasattr(
                        current_tab, "precision_input"
                    ):
                        current_tab.precision_input.setValue(
                            int(parameters["precision"])
                        )

            # Display results if available
            results = session_data.get("results")
            if results:
                self.results_display.clear()
                self.results_display.append("Loaded session results:")
                self.results_display.append(str(results))

        except Exception as e:
            print(f"Error applying session data: {e}")

    def load_selected_session(self, session_list, dialog):
        """Load the selected session from manage dialog."""
        try:
            if session_list.currentItem():
                session_file = session_list.currentItem().data(1)
                session_data = load_session(session_file)
                self.apply_session_data(session_data)
                dialog.accept()
                QMessageBox.information(
                    self, "Session Loaded", "Session loaded successfully!"
                )
        except Exception as e:
            QMessageBox.warning(
                self, "Load Error", f"Failed to load session:\n{str(e)}"
            )

    def delete_selected_session(self, session_list):
        """Delete the selected session."""
        try:
            if session_list.currentItem():
                session_file = session_list.currentItem().data(1)
                reply = QMessageBox.question(
                    self,
                    "Delete Session",
                    f"Are you sure you want to delete this session?\n{session_file}",
                    QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
                )

                if reply == QMessageBox.StandardButton.Yes:
                    session_manager = get_session_manager()
                    if session_manager.delete_session(session_file):
                        QMessageBox.information(
                            self, "Deleted", "Session deleted successfully!"
                        )
                        # Remove from list
                        row = session_list.currentRow()
                        session_list.takeItem(row)
                    else:
                        QMessageBox.warning(
                            self, "Delete Failed", "Failed to delete session."
                        )
        except Exception as e:
            QMessageBox.warning(
                self, "Delete Error", f"Failed to delete session:\n{str(e)}"
            )

    def refresh_session_list(self, session_list):
        """Refresh the session list in manage dialog."""
        session_list.clear()

        sessions = list_sessions()
        from PyQt6.QtWidgets import QListWidgetItem

        for session in sessions:
            item_text = f"{session['name']}\n  Saved: {session['saved_at'][:19]}\n  Size: {session['size']} bytes"
            item = QListWidgetItem(item_text)
            item.setData(1, session["filepath"])
            session_list.addItem(item)

    def view_history(self):
        """View computation history."""
        try:
            from PyQt6.QtWidgets import (
                QDialog,
                QHBoxLayout,
                QLabel,
                QListWidget,
                QPushButton,
                QSplitter,
                QTextEdit,
                QVBoxLayout,
            )

            history_manager = get_computation_history()
            history_entries = history_manager.get_recent_entries(
                50
            )  # Show last 50 entries

            if not history_entries:
                QMessageBox.information(
                    self, "No History", "No computation history found."
                )
                return

            dialog = QDialog(self)
            dialog.setWindowTitle("Computation History")
            dialog.resize(800, 600)

            layout = QVBoxLayout(dialog)

            # Statistics label
            stats = history_manager.get_statistics()
            stats_label = QLabel(
                f"Total Computations: {stats['total_computations']} | "
                f"Completed: {stats['completed_computations']} | "
                f"Average Time: {stats['avg_computation_time']:.2f}s"
            )
            stats_label.setStyleSheet("font-weight: bold; padding: 5px;")
            layout.addWidget(stats_label)

            # Splitter for list and details
            splitter = QSplitter(Qt.Orientation.Horizontal)

            # History list
            history_list = QListWidget()
            for entry in history_entries:
                timestamp = entry["timestamp"][:19]  # Show date and time
                item_text = f"{timestamp} - {entry['problem']} ({entry['status']}) - {entry['computation_time']:.2f}s"
                from PyQt6.QtWidgets import QListWidgetItem

                item = QListWidgetItem(item_text)
                item.setData(1, entry)  # Store full entry data
                history_list.addItem(item)

            splitter.addWidget(history_list)

            # Details panel
            details_widget = QWidget()
            details_layout = QVBoxLayout(details_widget)

            details_label = QLabel("Computation Details")
            details_label.setFont(QFont("Arial", 12, QFont.Weight.Bold))
            details_layout.addWidget(details_label)

            self.history_details = QTextEdit()
            self.history_details.setReadOnly(True)
            self.history_details.setFont(QFont("Consolas", 9))
            details_layout.addWidget(self.history_details)

            splitter.addWidget(details_widget)
            splitter.setSizes([400, 400])

            layout.addWidget(splitter)

            # Buttons
            button_layout = QHBoxLayout()

            view_results_button = QPushButton("View Results")
            view_results_button.clicked.connect(
                lambda: self.view_history_results(history_list)
            )

            export_button = QPushButton("Export History")
            export_button.clicked.connect(self.export_history)

            close_button = QPushButton("Close")
            close_button.clicked.connect(dialog.reject)

            button_layout.addWidget(view_results_button)
            button_layout.addWidget(export_button)
            button_layout.addWidget(close_button)
            layout.addLayout(button_layout)

            # Connect selection change to update details
            history_list.itemSelectionChanged.connect(
                lambda: self.update_history_details(history_list)
            )

            # Select first item to show details
            if history_list.count() > 0:
                history_list.setCurrentRow(0)

            dialog.exec()

        except Exception as e:
            QMessageBox.warning(
                self, "History Error", f"Failed to view history:\n{str(e)}"
            )

    def update_history_details(self, history_list):
        """Update the details panel with selected history entry."""
        try:
            current_item = history_list.currentItem()
            if current_item:
                entry = current_item.data(1)
                details_text = f"Problem: {entry['problem']}\n"
                details_text += f"Timestamp: {entry['timestamp']}\n"
                details_text += f"Status: {entry['status']}\n"
                details_text += (
                    f"Computation Time: {entry['computation_time']:.2f} seconds\n\n"
                )
                details_text += "Parameters:\n"
                for key, value in entry["parameters"].items():
                    details_text += f"  {key}: {value}\n"
                details_text += "\nResults Summary:\n"
                results = entry.get("results", {})
                if isinstance(results, dict):
                    for key, value in results.items():
                        if isinstance(value, (int, float)):
                            details_text += f"  {key}: {value}\n"
                        else:
                            details_text += f"  {key}: {str(value)[:100]}...\n"
                else:
                    details_text += f"  {str(results)[:200]}...\n"

                self.history_details.setText(details_text)
        except Exception as e:
            self.history_details.setText(f"Error loading details: {str(e)}")

    def view_history_results(self, history_list):
        """View the full results of a selected history entry."""
        try:
            current_item = history_list.currentItem()
            if current_item:
                entry = current_item.data(1)
                results = entry.get("results", {})

                # Create a dialog to show full results
                from PyQt6.QtWidgets import (
                    QDialog,
                    QHBoxLayout,
                    QPushButton,
                    QTextEdit,
                    QVBoxLayout,
                )

                dialog = QDialog(self)
                dialog.setWindowTitle(
                    f"Results - {entry['problem']} ({entry['timestamp'][:19]})"
                )
                dialog.resize(600, 400)

                layout = QVBoxLayout(dialog)

                results_display = QTextEdit()
                results_display.setReadOnly(True)
                results_display.setFont(QFont("Consolas", 9))
                results_display.setText(str(results))
                layout.addWidget(results_display)

                # Buttons
                button_layout = QHBoxLayout()
                close_button = QPushButton("Close")
                close_button.clicked.connect(dialog.reject)
                button_layout.addWidget(close_button)
                layout.addLayout(button_layout)

                dialog.exec()

        except Exception as e:
            QMessageBox.warning(
                self, "Results Error", f"Failed to view results:\n{str(e)}"
            )

    def export_history(self):
        """Export computation history."""
        try:
            from PyQt6.QtWidgets import QFileDialog

            filename, _ = QFileDialog.getSaveFileName(
                self,
                "Export History",
                "computation_history.json",
                "JSON files (*.json);;CSV files (*.csv);;All files (*)",
            )

            if filename:
                history_manager = get_computation_history()
                if filename.endswith(".csv"):
                    history_manager.export_history(filename, format="csv")
                else:
                    history_manager.export_history(filename, format="json")

                QMessageBox.information(
                    self,
                    "Export Complete",
                    f"History exported successfully:\n{filename}",
                )

        except Exception as e:
            QMessageBox.warning(
                self, "Export Error", f"Failed to export history:\n{str(e)}"
            )

    def clear_history(self):
        """Clear computation history."""
        try:
            reply = QMessageBox.question(
                self,
                "Clear History",
                "Are you sure you want to clear all computation history?\nThis action cannot be undone.",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            )

            if reply == QMessageBox.StandardButton.Yes:
                history_manager = get_computation_history()
                history_manager.clear_history()
                QMessageBox.information(
                    self, "History Cleared", "Computation history has been cleared."
                )

        except Exception as e:
            QMessageBox.warning(
                self, "Clear Error", f"Failed to clear history:\n{str(e)}"
            )

    def change_theme(self, theme_key: str):
        """Change the application theme."""
        try:
            theme_manager = get_theme_manager()
            if theme_manager.set_theme(theme_key):
                # Apply theme to main window
                apply_theme_to_widget(self)

                # Update menu checkmarks
                for key, action in self.theme_actions.items():
                    action.setChecked(key == theme_key)

                QMessageBox.information(
                    self,
                    "Theme Changed",
                    f"Theme changed to {theme_manager.get_available_themes()[theme_key]}",
                )
            else:
                QMessageBox.warning(
                    self, "Theme Error", f"Failed to change theme to {theme_key}"
                )

        except Exception as e:
            QMessageBox.warning(
                self, "Theme Error", f"Failed to change theme:\n{str(e)}"
            )

    def toggle_theme(self):
        """Toggle between light and dark themes."""
        try:
            theme_manager = get_theme_manager()
            new_theme = theme_manager.toggle_theme()

            # Apply new theme
            apply_theme_to_widget(self)

            # Update menu checkmarks
            for key, action in self.theme_actions.items():
                action.setChecked(key == new_theme)

        except Exception as e:
            QMessageBox.warning(
                self, "Theme Error", f"Failed to toggle theme:\n{str(e)}"
            )

    def recover_computation(self):
        """Recover an interrupted computation."""
        try:
            recoverable_computations = list_recoverable_computations()

            if not recoverable_computations:
                QMessageBox.information(
                    self,
                    "No Recoverable Computations",
                    "No interrupted computations found for recovery.",
                )
                return

            # Create recovery selection dialog
            from PyQt6.QtWidgets import (
                QDialog,
                QHBoxLayout,
                QListWidget,
                QMessageBox,
                QPushButton,
                QVBoxLayout,
            )

            dialog = QDialog(self)
            dialog.setWindowTitle("Recover Computation")
            dialog.resize(500, 400)

            layout = QVBoxLayout(dialog)

            # Recovery list
            recovery_list = QListWidget()
            for comp in recoverable_computations:
                item_text = f"{comp['problem']} - {comp['timestamp'][:19]}"
                from PyQt6.QtWidgets import QListWidgetItem

                item = QListWidgetItem(item_text)
                item.setData(1, comp)  # Store computation data
                recovery_list.addItem(item)

            layout.addWidget(recovery_list)

            # Buttons
            button_layout = QHBoxLayout()

            recover_button = QPushButton("Recover")
            recover_button.clicked.connect(
                lambda: self.perform_recovery(recovery_list, dialog)
            )

            delete_button = QPushButton("Delete")
            delete_button.clicked.connect(
                lambda: self.delete_recovery_file(recovery_list)
            )

            close_button = QPushButton("Close")
            close_button.clicked.connect(dialog.reject)

            button_layout.addWidget(recover_button)
            button_layout.addWidget(delete_button)
            button_layout.addWidget(close_button)
            layout.addLayout(button_layout)

            dialog.exec()

        except Exception as e:
            QMessageBox.warning(
                self, "Recovery Error", f"Failed to recover computation:\n{str(e)}"
            )

    def perform_recovery(self, recovery_list, dialog):
        """Perform the actual recovery of a computation."""
        try:
            current_item = recovery_list.currentItem()
            if not current_item:
                QMessageBox.warning(
                    self, "No Selection", "Please select a computation to recover."
                )
                return

            comp_data = current_item.data(1)
            recovery_manager = get_computation_recovery()
            recovery_state = recovery_manager.load_computation_state(
                comp_data["computation_id"]
            )

            if not recovery_state:
                QMessageBox.warning(
                    self, "Recovery Failed", "Failed to load recovery state."
                )
                return

            # Apply recovery state to UI
            problem = recovery_state.get("problem", "")
            parameters = recovery_state.get("parameters", {})

            # Switch to appropriate tab
            tab_names = self.problem_titles
            if problem in tab_names:
                tab_index = tab_names.index(problem)
                self.problem_tabs.setCurrentIndex(tab_index)

                # Apply parameters to the widget
                current_tab = self.problem_tabs.currentWidget()
                if hasattr(current_tab, "set_parameters"):
                    current_tab.set_parameters(parameters)
                else:
                    # Fallback: manually set parameters
                    if "height" in parameters and hasattr(
                        current_tab, "start_height_input"
                    ):
                        current_tab.start_height_input.setText(
                            str(parameters["height"])
                        )
                    if "zeros" in parameters and hasattr(
                        current_tab, "num_zeros_input"
                    ):
                        current_tab.num_zeros_input.setValue(int(parameters["zeros"]))
                    if "precision" in parameters and hasattr(
                        current_tab, "precision_input"
                    ):
                        current_tab.precision_input.setValue(
                            int(parameters["precision"])
                        )

                # Display recovery information
                self.results_display.clear()
                self.results_display.append("Computation recovered from interruption:")
                self.results_display.append(f"Problem: {problem}")
                self.results_display.append(f"Parameters: {parameters}")
                self.results_display.append(
                    "Click 'Start Computation' to resume from where it left off."
                )

                dialog.accept()
                QMessageBox.information(
                    self,
                    "Recovery Complete",
                    "Computation state has been recovered.\nClick 'Start Computation' to resume.",
                )

            else:
                QMessageBox.warning(
                    self, "Recovery Failed", f"Unsupported problem type: {problem}"
                )

        except Exception as e:
            QMessageBox.warning(
                self, "Recovery Error", f"Failed to perform recovery:\n{str(e)}"
            )

    def delete_recovery_file(self, recovery_list):
        """Delete a selected recovery file."""
        try:
            current_item = recovery_list.currentItem()
            if not current_item:
                QMessageBox.warning(
                    self, "No Selection", "Please select a recovery file to delete."
                )
                return

            comp_data = current_item.data(1)
            reply = QMessageBox.question(
                self,
                "Delete Recovery File",
                f"Are you sure you want to delete the recovery file for {comp_data['problem']}?\n"
                "This computation cannot be recovered once deleted.",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            )

            if reply == QMessageBox.StandardButton.Yes:
                recovery_manager = get_computation_recovery()
                recovery_manager.delete_recovery_state(comp_data["computation_id"])
                QMessageBox.information(
                    self, "Deleted", "Recovery file deleted successfully!"
                )
                # Remove from list
                row = recovery_list.currentRow()
                recovery_list.takeItem(row)

        except Exception as e:
            QMessageBox.warning(
                self, "Delete Error", f"Failed to delete recovery file:\n{str(e)}"
            )

    def cleanup_recovery_files(self):
        """Clean up old recovery files."""
        try:
            recovery_manager = get_computation_recovery()
            recovery_manager.cleanup_old_recovery_files()
            QMessageBox.information(
                self, "Cleanup Complete", "Old recovery files have been cleaned up."
            )

        except Exception as e:
            QMessageBox.warning(
                self, "Cleanup Error", f"Failed to cleanup recovery files:\n{str(e)}"
            )
