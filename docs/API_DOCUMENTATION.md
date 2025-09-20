# TPT Millennium - API Documentation

## Overview

TPT Millennium is a comprehensive Python application for computational exploration of major mathematical problems. This API documentation provides detailed information about the application's architecture, classes, and methods.

## Table of Contents

1. [Core Application](#core-application)
2. [GUI Framework](#gui-framework)
3. [Problem Implementations](#problem-implementations)
4. [Utility Modules](#utility-modules)
5. [Export System](#export-system)
6. [Testing Framework](#testing-framework)

---

## Core Application

### `main.py`

The main entry point for the TPT Millennium application.

#### Functions

##### `main()`
```python
def main() -> None
```
Main application entry point. Initializes the GUI application and starts the event loop.

- **Returns**: None
- **Side Effects**: Creates and displays the main application window

##### `setup_logging()`
```python
def setup_logging() -> None
```
Configures application-wide logging settings.

- **Returns**: None
- **Side Effects**: Sets up logging handlers and formatters

---

## GUI Framework

### `gui/main_window.py`

Main application window and GUI orchestration.

#### Class: `MainWindow`

```python
class MainWindow(QMainWindow):
    def __init__(self)
```

Main application window that manages the overall GUI layout and problem tabs.

##### Methods

###### `__init__()`
```python
def __init__(self) -> None
```
Initialize the main window with menu bar, toolbar, and tabbed interface.

###### `init_ui()`
```python
def init_ui() -> None
```
Set up the user interface components including menus, tabs, and layout.

###### `create_menu_bar()`
```python
def create_menu_bar() -> None
```
Create the application menu bar with File, View, and Help menus.

###### `create_problem_tabs()`
```python
def create_problem_tabs() -> None
```
Create and configure the tab widget containing all mathematical problem interfaces.

###### `export_results()`
```python
def export_results() -> None
```
Handle export of computation results through the result exporter.

###### `show_about()`
```python
def show_about() -> None
```
Display the about dialog with application information.

---

## Problem Implementations

### Base Classes

#### `problems/base_widget.py`

Base class for all mathematical problem widgets.

##### Class: `BaseProblemWidget`

```python
class BaseProblemWidget(QWidget):
    def __init__(self, problem_name: str)
```

Abstract base class providing common functionality for all problem widgets.

##### Methods

###### `__init__(problem_name: str)`
```python
def __init__(self, problem_name: str) -> None
```
Initialize the base problem widget.

- **Parameters**:
  - `problem_name` (str): Name of the mathematical problem

###### `get_results() -> Optional[Dict[str, Any]]`
```python
def get_results() -> Optional[Dict[str, Any]]
```
Get the current computation results for export.

- **Returns**: Dictionary containing results data or None if no results available

###### `start_computation() -> None`
```python
def start_computation() -> None
```
Abstract method to start the computation process.

- **Raises**: NotImplementedError

###### `stop_computation() -> None`
```python
def stop_computation() -> None
```
Abstract method to stop the current computation.

- **Raises**: NotImplementedError

---

### Riemann Hypothesis (`problems/riemann_zeros.py`)

#### Class: `RiemannComputationThread`

```python
class RiemannComputationThread(QThread):
    def __init__(self, start_height: float, num_zeros: int, precision: int)
```

Thread for computing Riemann zeta function zeros.

##### Methods

###### `__init__(start_height: float, num_zeros: int, precision: int)`
```python
def __init__(self, start_height: float, num_zeros: int, precision: int) -> None
```
Initialize the Riemann computation thread.

- **Parameters**:
  - `start_height` (float): Starting height for zero search
  - `num_zeros` (int): Number of zeros to verify
  - `precision` (int): Decimal precision for calculations

###### `run() -> None`
```python
def run() -> None
```
Execute the Riemann zero verification algorithm.

###### `verify_zero(t: float, epsilon: float = 1e-12) -> bool`
```python
def verify_zero(t: float, epsilon: float = 1e-12) -> bool
```
Verify that a given t value corresponds to a Riemann zero.

- **Parameters**:
  - `t` (float): Imaginary part to test
  - `epsilon` (float): Tolerance for zero verification
- **Returns**: True if t corresponds to a zero

---

### BSD Conjecture (`problems/bsd_conjecture.py`)

#### Class: `BSDComputationThread`

```python
class BSDComputationThread(QThread):
    def __init__(self, curve_type: str, start_conductor: int, num_curves: int)
```

Thread for BSD conjecture verification.

##### Methods

###### `__init__(curve_type: str, start_conductor: int, num_curves: int)`
```python
def __init__(self, curve_type: str, start_conductor: int, num_curves: int) -> None
```
Initialize the BSD computation thread.

- **Parameters**:
  - `curve_type` (str): Type of elliptic curves to analyze
  - `start_conductor` (int): Starting conductor value
  - `num_curves` (int): Number of curves to analyze

###### `compute_l_function(curve: Dict[str, Any]) -> float`
```python
def compute_l_function(curve: Dict[str, Any]) -> float
```
Compute the L-function value at s=1 for an elliptic curve.

- **Parameters**:
  - `curve` (Dict[str, Any]): Curve parameters
- **Returns**: L-function value

---

### Waring's Problem (`problems/waring_problem.py`)

#### Class: `WaringComputationThread`

```python
class WaringComputationThread(QThread):
    def __init__(self, k: int, max_n: int, check_existing: bool)
```

Thread for Waring's problem computations.

##### Methods

###### `__init__(k: int, max_n: int, check_existing: bool)`
```python
def __init__(self, k: int, max_n: int, check_existing: bool) -> None
```
Initialize the Waring computation thread.

- **Parameters**:
  - `k` (int): Power exponent
  - `max_n` (int): Maximum number to test
  - `check_existing` (bool): Whether to show known bounds

###### `compute_waring_number(k: int, max_n: int) -> int`
```python
def compute_waring_number(k: int, max_n: int) -> int
```
Compute an upper bound for g(k).

- **Parameters**:
  - `k` (int): Power exponent
  - `max_n` (int): Maximum number to test
- **Returns**: Upper bound for g(k)

---

## Utility Modules

### Result Exporter (`utils/result_exporter.py`)

#### Class: `ResultExporter`

```python
class ResultExporter:
    def __init__(self)
```

Handles exporting computational results in multiple formats.

##### Methods

###### `export_results(results_data: Dict[str, Any], problem_name: str) -> bool`
```python
def export_results(results_data: Dict[str, Any], problem_name: str) -> bool
```
Export results in multiple formats.

- **Parameters**:
  - `results_data` (Dict[str, Any]): Results to export
  - `problem_name` (str): Name of the problem
- **Returns**: True if export successful

###### `_export_json(data: Dict[str, Any], base_name: str) -> None`
```python
def _export_json(data: Dict[str, Any], base_name: str) -> None
```
Export results as JSON.

###### `_export_csv(data: Dict[str, Any], base_name: str) -> None`
```python
def _export_csv(data: Dict[str, Any], base_name: str) -> None
```
Export results as CSV.

###### `_export_pdf(data: Dict[str, Any], base_name: str, problem_name: str) -> None`
```python
def _export_pdf(data: Dict[str, Any], base_name: str, problem_name: str) -> None
```
Export results as PDF report.

###### `_export_latex(data: Dict[str, Any], base_name: str, problem_name: str) -> None`
```python
def _export_latex(data: Dict[str, Any], base_name: str, problem_name: str) -> None
```
Export results as LaTeX document.

---

### Progress Estimator (`utils/progress_estimator.py`)

#### Class: `ProgressEstimator`

```python
class ProgressEstimator:
    def __init__(self)
```

Estimates computation progress and time remaining.

##### Methods

###### `estimate_progress(algorithm_type: str, current_step: int, total_steps: int, elapsed_time: float) -> ProgressEstimate`
```python
def estimate_progress(algorithm_type: str, current_step: int, total_steps: int, elapsed_time: float) -> ProgressEstimate
```
Estimate current progress and time remaining.

- **Parameters**:
  - `algorithm_type` (str): Type of algorithm
  - `current_step` (int): Current step number
  - `total_steps` (int): Total number of steps
  - `elapsed_time` (float): Time elapsed so far
- **Returns**: ProgressEstimate object

---

### Error Logger (`utils/error_logger.py`)

#### Class: `ErrorLogger`

```python
class ErrorLogger:
    def __init__(self, log_dir: str = "logs", max_bytes: int = 1048576, backup_count: int = 5)
```

Centralized error logging system.

##### Methods

###### `log_computation_start(problem_name: str, parameters: Dict[str, Any]) -> None`
```python
def log_computation_start(problem_name: str, parameters: Dict[str, Any]) -> None
```
Log the start of a computation.

###### `log_computation_end(problem_name: str, duration: float, success: bool = True) -> None`
```python
def log_computation_end(problem_name: str, duration: float, success: bool = True) -> None
```
Log the end of a computation.

###### `log_computation_error(problem_name: str, error: str, parameters: Optional[Dict[str, Any]] = None) -> None`
```python
def log_computation_error(problem_name: str, error: str, parameters: Optional[Dict[str, Any]] = None) -> None
```
Log a computation error.

---

## Export System

### Supported Export Formats

1. **JSON**: Structured data with metadata
2. **CSV**: Tabular data format
3. **PDF**: Professional reports with tables and formatting
4. **LaTeX**: Academic paper format
5. **Problem-Specific**: Specialized formats for each mathematical domain

### Export Directory Structure

```
exports/
├── ProblemName_Timestamp.json
├── ProblemName_Timestamp.csv
├── ProblemName_Timestamp.pdf
├── ProblemName_Timestamp.tex
└── ProblemName_Timestamp_specialized.dat
```

---

## Testing Framework

### `run_tests.py`

Main test runner script.

#### Functions

##### `run_all_tests() -> Tuple[int, int, int, int]`
```python
def run_all_tests() -> Tuple[int, int, int, int]
```
Run all test suites and return results.

- **Returns**: Tuple of (tests_run, failures, errors, skipped)

##### `generate_test_report(results: Tuple[int, int, int, int], execution_time: float) -> None`
```python
def generate_test_report(results: Tuple[int, int, int, int], execution_time: float) -> None
```
Generate a detailed test report.

---

## Dependencies

### Core Dependencies

- **PyQt6**: GUI framework
- **numpy**: Numerical computations
- **scipy**: Scientific computing
- **matplotlib**: Plotting and visualization
- **sympy**: Symbolic mathematics
- **mpmath**: Arbitrary precision arithmetic
- **pandas**: Data manipulation
- **reportlab**: PDF generation

### Development Dependencies

- **pytest**: Testing framework
- **pytest-cov**: Coverage reporting
- **sphinx**: Documentation generation

---

## Configuration

### Application Settings

Default settings are configured in the main application files. Key configuration options:

- **Log Directory**: `logs/` (configurable)
- **Export Directory**: `exports/` (configurable)
- **Default Precision**: 50 decimal digits (configurable)
- **Timeout Settings**: 300-600 seconds per problem (configurable)

### Environment Variables

- `TPT_MILLENNIUM_LOG_LEVEL`: Set logging level (DEBUG, INFO, WARNING, ERROR)
- `TPT_MILLENNIUM_TIMEOUT`: Global timeout setting
- `TPT_MILLENNIUM_PRECISION`: Default precision setting

---

## Error Handling

The application implements comprehensive error handling:

1. **Input Validation**: All user inputs are validated
2. **Timeout Protection**: Computations are limited by time
3. **Graceful Degradation**: Errors don't crash the application
4. **Logging**: All errors are logged with context
5. **Recovery**: Application can recover from interrupted computations

---

## Performance Considerations

### Optimization Features

1. **Caching**: Repeated computations are cached
2. **Precision Management**: Precision adjusted based on requirements
3. **Memory Management**: Large computations monitored
4. **GPU Acceleration**: CUDA/OpenCL support available
5. **Threading**: Computations run in background threads

### Benchmarking

The application includes comprehensive benchmarking:

- **Algorithm Scaling**: Performance vs input size
- **Memory Usage**: Memory consumption monitoring
- **Precision Impact**: Performance vs accuracy trade-offs

---

## Extensibility

### Adding New Problems

To add a new mathematical problem:

1. Create a new widget class inheriting from `BaseProblemWidget`
2. Implement the computation thread
3. Add problem-specific export format (optional)
4. Update the main window to include the new tab
5. Add tests for the new functionality

### Template Classes

- `problems/problem_template.py`: Template for new problem widgets
- `problems/computation_thread_template.py`: Template for computation threads
- `problems/widget_template.py`: GUI widget template

---

## Security Considerations

1. **Input Sanitization**: All inputs are validated and sanitized
2. **Resource Limits**: CPU and memory usage is monitored
3. **Timeout Protection**: Prevents runaway computations
4. **Safe File Operations**: Export operations are safe
5. **No Network Access**: Application is offline-only

---

## Support and Maintenance

### Logging

All application events are logged to:
- `logs/tpt_millennium.log`: General application logs
- `logs/errors.log`: Error-specific logs

### Monitoring

The application provides:
- Real-time progress updates
- Performance metrics
- Error reporting
- Computation history

---

## Version History

### Version 1.0.0
- Initial release with 7 major mathematical problems
- Complete GUI framework
- Comprehensive export system
- Full testing suite
- Documentation and deployment packages

---

*This documentation is automatically generated and kept in sync with the codebase.*
