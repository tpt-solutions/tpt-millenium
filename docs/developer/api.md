# API Documentation

## Overview

This page provides links to the complete API documentation for TPT Millennium.

## 📚 Complete API Reference

For the comprehensive API documentation, see: [API_DOCUMENTATION.md](../API_DOCUMENTATION.md)

## 🔍 Quick Reference

### Core Classes

#### `MainWindow`
Main application window and GUI orchestration.

```python
from gui.main_window import MainWindow

window = MainWindow()
window.show()
```

#### `ResultExporter`
Handles exporting computational results in multiple formats.

```python
from utils.result_exporter import ResultExporter

exporter = ResultExporter()
exporter.export_results(results_data, "ProblemName")
```

#### `ProgressEstimator`
Estimates computation progress and time remaining.

```python
from utils.progress_estimator import get_progress_estimator

estimator = get_progress_estimator()
estimate = estimator.estimate_progress("algorithm_type", current_step, total_steps, elapsed_time)
```

### Problem Classes

#### Riemann Hypothesis
```python
from problems.riemann_zeros import RiemannComputationThread, RiemannZerosWidget

thread = RiemannComputationThread(start_height=1000, num_zeros=100, precision=50)
widget = RiemannZerosWidget()
```

#### BSD Conjecture
```python
from problems.bsd_conjecture import BSDComputationThread, BSDConjectureWidget

thread = BSDComputationThread("General", 11, 50)
widget = BSDConjectureWidget()
```

#### Waring's Problem
```python
from problems.waring_problem import WaringComputationThread, WaringProblemWidget

thread = WaringComputationThread(k=2, max_n=100, check_existing=True)
widget = WaringProblemWidget()
```

## 📖 Documentation Links

- [Main API Documentation](../API_DOCUMENTATION.md) - Complete reference
- [Contributing Guide](contributing.md) - How to contribute
- [Architecture](architecture.md) - System design
- [Getting Started](../../getting-started/installation.md) - Installation guide

## 🆘 Need Help?

- [GitHub Issues](https://github.com/tpt-millennium/tpt-millennium/issues) - Report bugs
- [Discussions](https://github.com/tpt-millennium/tpt-millennium/discussions) - Ask questions
- [User Manual](../../USER_MANUAL.md) - Detailed usage instructions
