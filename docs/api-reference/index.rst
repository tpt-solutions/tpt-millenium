.. TPT Millennium documentation master file, created by
   sphinx-quickstart on Sun Sep 21 08:05:11 2025.
   You can adapt this file completely to your liking, but it should at least
   contain the root `toctree` directive.

🎯 TPT Millennium - Research-Grade Mathematical Computing
==========================================================

**TPT Millennium** is a comprehensive desktop application for computational exploration of major mathematical problems, designed to enable desktop computers to contribute to solving Millennium Prize Problems and other significant mathematical conjectures.

.. math::
   \zeta(s) = \sum_{n=1}^{\infty} \frac{1}{n^s} \quad \text{(Riemann Zeta Function)}

.. math::
   \frac{\partial \mathbf{u}}{\partial t} + (\mathbf{u} \cdot \nabla) \mathbf{u} = -\nabla p + \nu \Delta \mathbf{u} \quad \text{(Navier-Stokes Equations)}

Overview
--------

This documentation provides comprehensive API reference and usage guides for TPT Millennium's mathematical computing framework.

Key Features
~~~~~~~~~~~~

- **11 Major Problems**: Complete implementations of Millennium Prize Problems and related conjectures
- **Research-Grade Algorithms**: Rigorous mathematical methods with proper error analysis
- **High-Precision Computing**: Arbitrary precision arithmetic for critical calculations
- **GPU Acceleration**: CUDA/OpenCL support for performance-intensive computations
- **Interactive Visualization**: Real-time plotting and data analysis
- **Academic Export**: Multiple formats for research publications (LaTeX, PDF, JSON)

Quick Start
-----------

.. code-block:: python

   from problems.navier_stokes import NavierStokesComputationThread

   # Create Navier-Stokes simulation
   ns_solver = NavierStokesComputationThread(
       grid_size=64,
       reynolds_number=1000,
       time_steps=500,
       viscosity=0.01,
       inlet_velocity=1.0
   )

   # Run simulation with singularity detection
   ns_solver.run()

Mathematical Problems
---------------------

Millennium Prize Problems
~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Core Millennium Prize Problems
   :header-rows: 1
   :widths: 20 30 20 15

   * - Problem
     - Mathematical Statement
     - Status
     - Prize Value
   * - **Navier-Stokes**
     - :math:`\partial_t u + (u\cdot\nabla)u = -\nabla p + \nu\Delta u`
     - Open
     - $1M
   * - **Hodge Conjecture**
     - Rational cohomology classes are algebraic
     - Open
     - $1M
   * - **Riemann Hypothesis**
     - :math:`\zeta(1/2 + it) = 0 \implies \Re(s) = 1/2`
     - Open
     - $1M
   * - **P vs NP**
     - P = NP or P ≠ NP
     - Open
     - $1M
   * - **Yang-Mills Mass Gap**
     - Quantum YM theory has mass gap
     - Open
     - $1M

Additional Problems
~~~~~~~~~~~~~~~~~~~

.. list-table:: Major Mathematical Problems
   :header-rows: 1

   * - Problem
     - Description
     - Complexity
   * - **Hilbert's 16th**
     - Limit cycle bounds for polynomial vector fields
     - Open
   * - **Smale's 18 Problems**
     - Computational mathematics challenges
     - Mixed
   * - **Landau's 4 Problems**
     - Prime number theory conjectures
     - Open
   * - **Karamata's Problems**
     - Analytic number theory
     - Research
   * - **Waring's Problem**
     - Additive number theory
     - Solved
   * - **BSD Conjecture**
     - Elliptic curves and L-functions
     - Open

API Reference
-------------

Core Modules
~~~~~~~~~~~~

.. autosummary::
   :toctree: _autosummary

   main
   gui.main_window
   problems.navier_stokes
   problems.riemann_zeros
   problems.hodge_conjecture
   problems.p_vs_np
   problems.yang_mills
   utils.result_exporter
   utils.gpu_accelerator
   utils.memory_optimizer

Problem Implementations
~~~~~~~~~~~~~~~~~~~~~~~

.. toctree::
   :maxdepth: 2
   :caption: Problem APIs:

   api/problems
   api/algorithms
   api/visualization

Utility Modules
~~~~~~~~~~~~~~~

.. toctree::
   :maxdepth: 2
   :caption: Utilities:

   api/utils
   api/export
   api/optimization

Mathematical Background
-----------------------

For detailed mathematical explanations of each problem, see the `Mathematical Background Documentation <../math-background/README.html>`_.

Interactive Tutorials
---------------------

Learn through hands-on examples:

.. toctree::
   :maxdepth: 1
   :caption: Tutorials:

   ../tutorials/navier-stokes-tutorial

Installation & Setup
--------------------

.. code-block:: bash

   # Clone repository
   git clone https://github.com/tpt-solutions/tpt-millenium.git
   cd tpt-millenium

   # Install dependencies
   pip install -r requirements.txt

   # Run application
   python main.py

Requirements
~~~~~~~~~~~~

- **Python**: 3.8+
- **PyQt6**: GUI framework
- **NumPy**: Numerical computing
- **SymPy**: Symbolic mathematics
- **mpmath**: High-precision arithmetic
- **matplotlib**: Plotting and visualization

Performance Features
-------------------

GPU Acceleration
~~~~~~~~~~~~~~~~

.. code-block:: python

   # Enable GPU acceleration
   solver = NavierStokesComputationThread(
       grid_size=128,
       use_gpu=True,      # Enable CUDA/OpenCL
       use_memory_opt=True # Memory optimization
   )

High-Precision Computing
~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   # Riemann zeta zero verification
   from problems.riemann_zeros import RiemannComputationThread

   riemann_solver = RiemannComputationThread(
       start_height=1000000,
       num_zeros=50,
       precision=100  # 100 decimal digits
   )

Research Applications
--------------------

Computational Insights
~~~~~~~~~~~~~~~~~~~~~~

TPT Millennium enables researchers to:

- **Test Conjectures**: Large-scale computations to gather evidence
- **Discover Patterns**: Analyze computational data for new insights
- **Validate Theories**: Compare results with theoretical predictions
- **Explore Boundaries**: Push computational limits for counterexamples

Example Research Workflow
~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   # 1. Set up high-precision computation
   from problems.riemann_zeros import RiemannComputationThread

   # 2. Configure for research-grade verification
   solver = RiemannComputationThread(
       start_height=10**12,  # Very high starting point
       num_zeros=100,        # Many zeros to verify
       precision=200         # High precision
   )

   # 3. Run computation with progress monitoring
   solver.progress_updated.connect(lambda p: print(f"Progress: {p}%"))
   solver.run()

   # 4. Export results for publication
   from utils.result_exporter import ResultExporter
   exporter = ResultExporter()
   exporter.export_results(results_data, "Navier-Stokes Equations")

Citation & References
--------------------

If you use TPT Millennium in your research, please cite:

.. code-block:: bibtex

   @software{tpt_millennium,
     title={TPT Millennium: Research-Grade Mathematical Computing},
     author={Research Team},
     year={2025},
     url={https://github.com/tpt-solutions/tpt-millenium}
   }

Key References
~~~~~~~~~~~~~~

- **Navier-Stokes**: Leray (1934), Ladyzhenskaya (1959), Caffarelli-Kohn-Nirenberg (1982)
- **Riemann Hypothesis**: Riemann (1859), Hardy-Littlewood (1921), Selberg (1942)
- **Hodge Conjecture**: Hodge (1950), Atiyah (1979)
- **P vs NP**: Cook (1971), Levin (1973), Karp (1972)
- **Yang-Mills**: Yang-Mills (1954), 't Hooft (1970s)

Indices and Tables
------------------

* :ref:`genindex`
* :ref:`modindex`
* :ref:`search`
