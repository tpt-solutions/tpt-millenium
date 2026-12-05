# 🎯 TPT Millennium - Research-Grade Mathematical Computing

**A comprehensive desktop application for computational exploration of major mathematical problems, designed to enable desktop computers to contribute to solving Millennium Prize Problems and other significant mathematical conjectures.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![PyQt6](https://img.shields.io/badge/PyQt-6.0+-green.svg)](https://pypi.org/project/PyQt6/)

## 🌟 Overview

TPT Millennium provides an accessible GUI for running computational experiments on **11 major unsolved problems** in mathematics, including all six open Millennium Prize Problems and other prestigious mathematical challenges. The application combines research-grade algorithms with an intuitive interface, making advanced mathematical research accessible to students, researchers, and enthusiasts.

## ✨ Key Features

- **🎯 11 Major Problems**: Complete implementations of Millennium Prize Problems and related conjectures
- **🔬 Numerical Methods with Status Labels**: Each problem tab is badged `verified`, `heuristic` or `illustrative`
- **⚡ Optional GPU Acceleration**: CuPy, PyOpenCL or Numba when installed, with a CPU fallback; memory optimization for large runs
- **🖥️ Headless Mode**: A command-line interface for running, sweeping and replaying computations (`python -m tpt_millennium`)
- **📊 Interactive Visualization**: Real-time plotting and data analysis with mathematical notation
- **📄 Academic Export**: Multiple publication-ready formats (LaTeX, PDF, JSON, CSV)
- **🎓 Educational Resources**: Comprehensive documentation, tutorials, and mathematical background
- **🔧 Extensible Problem Registry**: Add a problem as a module or as an installable package with an entry point
- **🌐 Cross-Platform**: Windows, macOS, and Linux support with Docker containers

## 🧮 Supported Problems

### 🎯 Millennium Prize Problems ($1M each)
- **Riemann Hypothesis**: Zero verification on the critical line :math:`\zeta(1/2 + it) = 0`
- **Navier-Stokes Equations**: Smooth solution existence :math:`\partial_t u + (u\cdot\nabla)u = -\nabla p + \nu\Delta u`
- **Hodge Conjecture**: Algebraic cohomology classes :math:`H^{p,q}(X) \cong F^p H^n(X, \mathbb{C}) / F^{p+1}`
- **P vs NP**: Computational complexity :math:`P = NP \implies \text{all problems solvable efficiently}`
- **Yang-Mills Mass Gap**: Quantum field theory mass spectrum
- **Birch-Swinnerton-Dyer**: Elliptic curve L-functions :math:`L(E, 1) = 0 \iff \text{rank}(E) > 0`

### 🏆 Other Major Problems
- **Hilbert's 16th Problem**: Limit cycle bounds for polynomial vector fields
- **Smale's 18 Problems**: Computational mathematics challenges
- **Landau's 4 Problems**: Prime number theory conjectures
- **Karamata's Problems**: Analytic number theory
- **Waring's Problem**: Additive number theory :math:`\forall n \geq n_0, n = x_1^k + \cdots + x_s^k`

## 🖼️ Screenshot

![TPT Millennium main window](docs/images/gui-overview.png)

Each problem tab carries a status badge:

- **verified**: checked against known results by tests (Waring, Goldbach)
- **heuristic**: a numerical search or estimate, not a proof
- **illustrative**: a simplified model or demonstration only

## 🚀 Quick Start

### Prerequisites
- **Python**: 3.8 to 3.12 (CI tests every version in this range; the Docker image uses 3.11)
- **pip**: Python package manager
- **Optional**: CUDA-compatible GPU for acceleration

### Installation
```bash
# Clone the repository
git clone https://github.com/tpt-solutions/tpt-millenium.git
cd tpt-millenium

# Install dependencies
pip install -r requirements.txt

# Run the application
python main.py
```

### Docker (Alternative)
```bash
# Build and run with Docker
docker-compose up --build
```

## 📖 Documentation

### 📚 Mathematical Background
Comprehensive explanations of each problem with historical context and current research status:
- [Navier-Stokes Equations](docs/math-background/navier-stokes.md)
- [Riemann Hypothesis](docs/math-background/riemann-hypothesis.md)
- [Complete Problem Documentation](docs/math-background/README.md)

### 🎓 Interactive Tutorials
Learn through hands-on examples:
- [Navier-Stokes Singularity Detection Tutorial](docs/tutorials/navier-stokes-tutorial.ipynb)

### 🔧 API Reference
Complete API documentation with mathematical notation:
- [Problems API](docs/api-reference/api/problems.rst)
- [Algorithms API](docs/api-reference/api/algorithms.rst)
- [Visualization API](docs/api-reference/api/visualization.rst)
- [Full API Reference](docs/api-reference/index.rst) (build with `make html` in `docs/api-reference/`)

## 🧪 Usage Examples

### Basic Computation
```python
from problems.navier_stokes import NavierStokesComputationThread

solver = NavierStokesComputationThread(
    grid_size=8,
    reynolds_number=100.0,
    time_steps=2,
    viscosity=0.01,
    inlet_velocity=1.0,
)
results = []
solver.result_ready.connect(results.append)
solver.run()  # runs in this thread; in the GUI, call start() instead
print(results[-1])
```

Headless examples for every problem are in [`examples/`](examples/), with recorded output in [`examples/sample_outputs/`](examples/sample_outputs/).

### Command Line
```bash
python -m tpt_millennium list -v                              # problems and parameters
python -m tpt_millennium run riemann --param num_zeros=3      # print results
python -m tpt_millennium run waring --param k=2 --format json
python -m tpt_millennium sweep waring --param max_n --values 50,100,200 --set k=2
python -m tpt_millennium bundle waring --param k=2 --output run.bundle.json
python -m tpt_millennium replay run.bundle.json               # exit code 1 if results changed
```

Larger parameter values take longer. Start small and increase them.

## 📊 Export & Publishing

### Supported Formats
- **📄 LaTeX**: Article with the parameters and results
- **📕 PDF**: Report with the parameters and results (no plots yet)
- **💾 JSON**: Structured data for programmatic analysis
- **📊 CSV**: Spreadsheet-compatible tabular data
- **📓 Jupyter notebook**: `python -m tpt_millennium run <problem> --format ipynb --output run.ipynb`
- **🔁 Reproducibility bundle**: one JSON file with inputs, package versions and a results hash (`bundle` and `replay` commands)

### Academic Integration
```python
from utils.result_exporter import ResultExporter

# results_data holds: problem, parameters, results_text and (optionally) timestamp
exporter = ResultExporter()
exporter.export_results(results_data, "Riemann Hypothesis")  # writes JSON, CSV, PDF and LaTeX to exports/

# Every format records the same run information:
# - input parameters
# - timestamp
# - software version
# - precision setting
```

## 🏗️ Architecture

```
tpt-millennium/
├── main.py                    # Application entry point
├── gui/                       # User interface (PyQt6)
│   ├── main_window.py         # Main application window
│   └── __init__.py
├── problems/                  # Problem implementations
│   ├── navier_stokes.py       # CFD simulations
│   ├── riemann_zeros.py       # Zero verification
│   ├── hodge_conjecture.py    # Algebraic cycles
│   ├── p_vs_np.py            # Complexity theory
│   ├── yang_mills.py         # Lattice gauge theory
│   ├── bsd_conjecture.py     # Elliptic curves
│   ├── hilbert_16th.py       # Limit cycles
│   ├── smale_problems.py     # Computational problems
│   ├── landau_problems.py    # Prime theory
│   ├── karamata_problems.py  # Analytic number theory
│   ├── waring_problem.py     # Additive number theory
│   ├── registry.py            # Problem list, status badges, entry points
│   ├── computation_thread_template.py  # Template: background computation
│   ├── widget_template.py     # Template: problem GUI
│   └── problem_template.py    # Worked example built from the templates
├── utils/                     # Utility modules
│   ├── result_exporter.py     # Multi-format export
│   ├── gpu_accelerator.py     # CUDA/OpenCL acceleration
│   ├── memory_optimizer.py    # Memory management
│   ├── error_logger.py        # Comprehensive logging
│   ├── session_manager.py     # Session persistence
│   └── theme_manager.py       # UI theming
├── docs/                      # Documentation
│   ├── math-background/       # Mathematical explanations
│   ├── tutorials/            # Interactive tutorials
│   ├── api-reference/        # Sphinx-generated API docs
│   └── getting-started/      # Installation guides
├── tpt_millennium/            # Command-line interface (python -m tpt_millennium)
├── examples/                  # Headless example per problem, plus sample outputs
├── scripts/                   # Helper scripts (new_problem.py)
├── version.py                 # Single source of the version string
├── tests/                     # Test suite (run_tests.py, pytest)
├── exports/                   # Generated results
├── themes/                    # UI themes
├── logs/                      # Application logs
└── requirements.txt           # Python dependencies
```

## ⚡ Performance Features

### High-Performance Computing
- **GPU Acceleration (optional)**: CuPy, PyOpenCL or Numba when installed. Without them the CPU path runs, and CI tests that path.
- **Memory Optimization**: Helpers in `utils/memory_optimizer.py`
- **Background Computation**: Each run uses its own worker thread, so the window stays responsive. Stop takes effect at the next check inside the computation.
- **Precision Setting**: Each run records its precision in every export and saved session

### Research-Grade Capabilities
- **Arbitrary Precision**: mpmath-based high-precision arithmetic
- **Numerical Checks**: Zeros and bounds are reported with the tolerance used. No certified error bounds are produced.
- **Validation**: Known-answer tests for the `verified` problems, golden-output tests for quick runs, and a headless smoke test for every problem
- **Benchmarking**: `benchmark.py` times each problem on your machine

## 🤝 Contributing to Mathematics

### Current Research Impact
- **Riemann Hypothesis**: Contribute to zero verification (published record: 10^13 zeros, an external figure)
- **Navier-Stokes**: Test for potential singularities in fluid flow
- **BSD Conjecture**: Verify predictions for elliptic curves
- **P vs NP**: Explore computational complexity boundaries
- **Hodge Conjecture**: Compute algebraic cycles and cohomology

### Research Applications
- **Computational Verification**: Test conjectures with numerical evidence
- **Pattern Discovery**: Analyze computational data for new insights
- **Boundary Exploration**: Push computational limits for counterexamples
- **Educational Research**: Study mathematical problem-solving approaches

## 🔧 Development

### Adding New Problems
```bash
python scripts/new_problem.py "Collatz Conjecture"
```
This creates `problems/collatz_conjecture.py` (a thread and a widget built from the templates), a test stub in `tests/`, and a registry entry with status `illustrative`. Implement `compute()` on the thread and add the parameters to the widget.

Packages can also add problems through the `tpt_millennium.problems` entry point group. See `problems/registry.py`.

### Testing
```bash
# Run all tests
python -m pytest tests/ -v

# Run the Riemann tests only
python -m pytest tests/test_mathematical.py -k Riemann -v

# Generate coverage report
python -m pytest tests/ --cov=problems --cov=utils --cov=gui --cov-report=html

# test_app.py and gui_test.py are manual check scripts, not part of the test suite:
python test_app.py
python gui_test.py
```

### Documentation
```bash
# Build API documentation
cd docs/api-reference
make html

# View documentation
open _build/html/index.html
```

## 📈 Benchmarks & Performance

This repository does not claim speedups, memory limits or maximum problem sizes. They depend on hardware and parameters. Run `python benchmark.py` to measure timings on your machine. Sample outputs from quick runs are in [`examples/sample_outputs/`](examples/sample_outputs/).

## 🎓 Educational Value

### Learning Objectives
- **Mathematical Research**: Experience with real mathematical problems
- **Computational Methods**: Learn advanced algorithms and techniques
- **Scientific Computing**: Master high-performance computing practices
- **Research Workflow**: Understand academic publication processes

### Teaching Applications
- **Undergraduate Research**: Introduce students to mathematical research
- **Graduate Seminars**: Advanced computational mathematics topics
- **Interdisciplinary**: Connect mathematics with computer science
- **Project-Based Learning**: Hands-on mathematical problem-solving

## 📚 Citation & Academic Use

### BibTeX Citation
```bibtex
@software{tpt_millennium,
  title={TPT Millennium: Research-Grade Mathematical Computing},
  author={Research Team},
  year={2025},
  url={https://github.com/tpt-solutions/tpt-millenium},
  version={1.0.0}
}
```

### Research Paper Integration
Results exported in publication-ready formats include:
- Complete methodological documentation
- Input parameters, timestamp, software version and precision setting
- Computational environment specifications
- Reproducibility information

## 📄 License

**MIT License** - Open source and free for academic, research, and commercial use.

```
Copyright (c) 2025 TPT Millennium Research Team

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## 🤝 Contributing

### Ways to Contribute
- **Problem Implementations**: Add new mathematical problems
- **Algorithm Improvements**: Enhance computational methods
- **Documentation**: Improve tutorials and guides
- **Testing**: Add comprehensive test cases
- **Performance**: Optimize for speed and memory usage
- **UI/UX**: Enhance user interface and experience

### Development Guidelines
1. **Code Quality**: Follow PEP 8, add type hints, comprehensive docstrings
2. **Testing**: Add tests for new features and keep `make test` passing
3. **Documentation**: Update docs for all changes
4. **Performance**: Profile and optimize new code
5. **Compatibility**: Ensure cross-platform compatibility

### Getting Started
```bash
# Fork and clone
git clone https://github.com/tpt-solutions/tpt-millenium.git
cd tpt-millenium

# Set up development environment (runtime and development tools)
pip install -e ".[dev]"

# Run tests
python -m pytest tests/

# Start developing!
```

## 🌟 Community & Support

### Resources
- **📖 Documentation**: Comprehensive guides and tutorials
- **🎓 Tutorials**: Interactive Jupyter notebooks
- **🔧 API Reference**: Complete technical documentation
- **📚 Research Papers**: Academic publications using TPT Millennium

### Getting Help
- **Documentation**: Check the extensive docs first
- **Issues**: Report bugs and request features on GitHub
- **Discussions**: Join community discussions
- **Research**: Collaborate on mathematical research

### Research Collaboration
TPT Millennium welcomes collaboration with:
- **Mathematicians**: For problem validation and new implementations
- **Computer Scientists**: For algorithm optimization and performance work
- **Educators**: For curriculum development and teaching materials
- **Students**: For learning advanced mathematical computing

---

**🎯 TPT Millennium: Making Mathematical Research Accessible Through Computation**

*Transforming desktop computers into mathematical research instruments.*
