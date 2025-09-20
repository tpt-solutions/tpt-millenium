Utilities API
==============

This section documents the utility modules and helper functions that support TPT Millennium's core functionality.

.. currentmodule:: utils

Result Exporter
---------------

.. automodule:: utils.result_exporter
   :members:
   :undoc-members:
   :show-inheritance:

**Key Classes:**

.. autoclass:: ResultExporter
   :members:
   :undoc-members:
   :show-inheritance:

**Usage Examples:**

.. code-block:: python

   from utils.result_exporter import ResultExporter

   # Create exporter instance
   exporter = ResultExporter()

   # Export to multiple formats
   results = {"computation": "data", "metadata": {"precision": 100}}

   # JSON export
   exporter.export_to_json(results, "results.json")

   # CSV export
   exporter.export_to_csv(results, "results.csv")

   # LaTeX export for academic papers
   exporter.export_to_latex(results, "results.tex")

   # PDF export
   exporter.export_to_pdf(results, "results.pdf")

**Supported Export Formats:**

.. list-table:: Export Format Capabilities
   :header-rows: 1

   * - Format
     - Use Case
     - Features
     - File Size
   * - JSON
     - Data interchange
     - Structured, hierarchical
     - Compact
   * - CSV
     - Spreadsheet analysis
     - Tabular, simple
     - Small
   * - LaTeX
     - Academic publishing
     - Typeset mathematics
     - Medium
   * - PDF
     - Archival, sharing
     - Self-contained
     - Large

Error Logger
------------

.. automodule:: utils.error_logger
   :members:
   :undoc-members:
   :show-inheritance:

**Logging Configuration:**

.. code-block:: python

   from utils.error_logger import ErrorLogger

   # Configure logging
   logger = ErrorLogger()
   logger.set_log_level('DEBUG')
   logger.set_log_file('tpt_millennium.log')

   # Log different types of events
   logger.log_info("Computation started")
   logger.log_warning("High memory usage detected")
   logger.log_error("Numerical instability encountered")
   logger.log_debug("Precision set to 100 digits")

**Log Levels:**

- **DEBUG**: Detailed diagnostic information
- **INFO**: General information about program execution
- **WARNING**: Potential issues that don't stop execution
- **ERROR**: Serious problems that may affect results
- **CRITICAL**: Critical errors that require immediate attention

**Log Analysis:**

.. code-block:: python

   # Analyze log files
   log_analyzer = LogAnalyzer('tpt_millennium.log')

   # Get error statistics
   error_stats = log_analyzer.get_error_statistics()
   print(f"Total errors: {error_stats['total_errors']}")
   print(f"Most common error: {error_stats['most_common_error']}")

   # Get performance metrics
   perf_stats = log_analyzer.get_performance_statistics()
   print(f"Average computation time: {perf_stats['avg_time']}")

Session Manager
---------------

.. automodule:: utils.session_manager
   :members:
   :undoc-members:
   :show-inheritance:

**Session Management:**

.. code-block:: python

   from utils.session_manager import SessionManager

   # Create session manager
   session_mgr = SessionManager()

   # Save current session
   session_data = {
       'current_problem': 'navier_stokes',
       'parameters': {'grid_size': 64, 'reynolds': 1000},
       'results': computation_results
   }
   session_mgr.save_session('my_session.json', session_data)

   # Load previous session
   loaded_session = session_mgr.load_session('my_session.json')
   print(f"Loaded session for problem: {loaded_session['current_problem']}")

**Session Features:**

- **Automatic saving**: Save session on application exit
- **Recovery**: Restore session after crash or restart
- **Versioning**: Track changes across sessions
- **Metadata**: Include timestamps, versions, and system info

Computation History
-------------------

.. automodule:: utils.computation_history
   :members:
   :undoc-members:
   :show-inheritance:

**History Tracking:**

.. code-block:: python

   from utils.computation_history import ComputationHistory

   # Initialize history tracker
   history = ComputationHistory()

   # Record computation
   computation_id = history.record_computation(
       problem_type='riemann_zeros',
       parameters={'start_height': 1000, 'num_zeros': 50},
       start_time=datetime.now(),
       status='running'
   )

   # Update completion
   history.update_computation(
       computation_id,
       status='completed',
       results=results,
       end_time=datetime.now()
   )

**History Analysis:**

.. code-block:: python

   # Get computation statistics
   stats = history.get_statistics()
   print(f"Total computations: {stats['total']}")
   print(f"Success rate: {stats['success_rate']}%")

   # Search history
   recent_computations = history.search_computations(
       problem_type='navier_stokes',
       date_range=('2025-01-01', '2025-12-31')
   )

Theme Manager
-------------

.. automodule:: utils.theme_manager
   :members:
   :undoc-members:
   :show-inheritance:

**Theme Configuration:**

.. code-block:: python

   from utils.theme_manager import ThemeManager

   # Create theme manager
   theme_mgr = ThemeManager()

   # Apply dark theme
   theme_mgr.apply_theme('dark')

   # Customize colors
   custom_theme = {
       'primary': '#2980B9',
       'secondary': '#E74C3C',
       'background': '#2C3E50',
       'text': '#ECF0F1'
   }
   theme_mgr.apply_custom_theme(custom_theme)

**Available Themes:**

- **Light**: Clean, professional appearance
- **Dark**: Easy on the eyes for long sessions
- **High Contrast**: Accessibility-focused
- **Custom**: User-defined color schemes

Progress Estimator
------------------

.. automodule:: utils.progress_estimator
   :members:
   :undoc-members:
   :show-inheritance:

**Progress Estimation:**

.. code-block:: python

   from utils.progress_estimator import ProgressEstimator

   # Create estimator
   estimator = ProgressEstimator()

   # Estimate completion time
   total_operations = 10000
   completed = 2500

   estimated_time = estimator.estimate_time_remaining(
       total_operations, completed
   )
   print(f"Estimated time remaining: {estimated_time}")

   # Get progress statistics
   stats = estimator.get_progress_statistics()
   print(f"Current speed: {stats['operations_per_second']} ops/sec")

**Estimation Methods:**

- **Linear extrapolation**: Simple time-based estimation
- **Exponential smoothing**: Adaptive estimation
- **Machine learning**: Pattern-based prediction
- **Historical data**: Learning from past computations

Memory Optimizer
----------------

.. automodule:: utils.memory_optimizer
   :members:
   :undoc-members:
   :show-inheritance:

**Memory Management:**

.. code-block:: python

   from utils.memory_optimizer import MemoryOptimizer

   # Create memory optimizer
   mem_opt = MemoryOptimizer()

   # Monitor memory usage
   memory_info = mem_opt.get_memory_info()
   print(f"Current usage: {memory_info['used_mb']} MB")
   print(f"Available: {memory_info['available_mb']} MB")

   # Optimize memory for large computations
   if memory_info['usage_percent'] > 80:
       mem_opt.optimize_memory()
       print("Memory optimization applied")

**Optimization Strategies:**

- **Garbage collection**: Force cleanup of unused objects
- **Memory pooling**: Reuse allocated memory blocks
- **Data compression**: Compress inactive data
- **Virtual memory**: Use disk when RAM is insufficient

GPU Accelerator
---------------

.. automodule:: utils.gpu_accelerator
   :members:
   :undoc-members:
   :show-inheritance:

**GPU Acceleration:**

.. code-block:: python

   from utils.gpu_accelerator import GPUAccelerator

   # Check GPU availability
   gpu = GPUAccelerator()
   if gpu.is_available():
       print(f"GPU found: {gpu.get_device_name()}")
       print(f"Memory: {gpu.get_memory_info()}")

       # Enable GPU acceleration
       gpu.enable_acceleration()

       # Run GPU-accelerated computation
       result = gpu.run_computation(data, kernel_function)
   else:
       print("GPU not available, using CPU")

**GPU Features:**

- **CUDA support**: NVIDIA GPU acceleration
- **OpenCL support**: Cross-platform GPU computing
- **Memory management**: Efficient GPU memory allocation
- **Kernel optimization**: Optimized GPU kernels for mathematical operations

**Supported Operations:**

- Matrix operations (BLAS level 1-3)
- Fast Fourier transforms
- Random number generation
- Custom mathematical kernels

Configuration Manager
---------------------

.. code-block:: python

   from utils.config_manager import ConfigManager

   # Load configuration
   config = ConfigManager()
   settings = config.load_config('user_settings.json')

   # Get default settings
   defaults = config.get_defaults()

   # Update settings
   new_settings = {
       'precision': 200,
       'max_memory': '8GB',
       'gpu_enabled': True
   }
   config.update_config(new_settings)
   config.save_config('user_settings.json')

**Configuration Areas:**

- **Computation settings**: Precision, algorithms, optimization
- **UI preferences**: Themes, layouts, shortcuts
- **Export options**: Default formats, destinations
- **Performance tuning**: Memory limits, thread counts

Validation Utilities
--------------------

**Parameter Validation:**

.. code-block:: python

   from utils.validators import ParameterValidator

   validator = ParameterValidator()

   # Validate computation parameters
   params = {
       'grid_size': 64,
       'reynolds_number': 1000,
       'precision': 100
   }

   is_valid, errors = validator.validate_parameters(params, 'navier_stokes')
   if not is_valid:
       for error in errors:
           print(f"Validation error: {error}")

**Data Validation:**

.. code-block:: python

   from utils.validators import DataValidator

   validator = DataValidator()

   # Validate numerical data
   data = np.array([1.0, 2.0, np.nan, 4.0])
   is_valid, cleaned_data = validator.validate_numerical_data(data)

   if not is_valid:
       print("Data contains invalid values")
   else:
       print("Data is valid for computation")

Mathematical Utilities
----------------------

**Precision Arithmetic:**

.. code-block:: python

   from utils.math_utils import PrecisionMath

   # High-precision calculations
   pm = PrecisionMath(precision=100)

   # Compute with high precision
   result = pm.compute_zeta(0.5 + 100j)
   print(f"Zeta(0.5 + 100i) = {result}")

   # Error analysis
   error = pm.estimate_error(result)
   print(f"Estimated error: {error}")

**Special Functions:**

.. code-block:: python

   from utils.math_utils import SpecialFunctions

   sf = SpecialFunctions()

   # Compute special functions
   gamma_val = sf.gamma(0.5 + 1j)
   bessel_val = sf.bessel_j(0, 2.0)
   erf_val = sf.error_function(1.0 + 0.5j)

   print(f"Gamma(0.5+i) = {gamma_val}")
   print(f"J_0(2) = {bessel_val}")
   print(f"erf(1+0.5i) = {erf_val}")

**Numerical Integration:**

.. code-block:: python

   from utils.math_utils import NumericalIntegration

   integrator = NumericalIntegration()

   # Integrate complex function
   def f(z):
       return 1 / (z**2 + 1)

   result = integrator.integrate_complex_function(
       f, contour='unit_circle', method='trapezoidal'
   )

   print(f"Integral result: {result}")

File System Utilities
---------------------

**File Operations:**

.. code-block:: python

   from utils.file_utils import FileManager

   fm = FileManager()

   # Safe file operations
   data = fm.safe_read_json('results.json')
   fm.safe_write_json('backup.json', data)

   # File compression
   fm.compress_file('large_results.json', 'compressed_results.gz')

   # Directory management
   fm.ensure_directory('exports/2025/09/')
   fm.clean_old_files('exports/', max_age_days=30)

**Path Management:**

.. code-block:: python

   from utils.file_utils import PathManager

   pm = PathManager()

   # Get standard paths
   export_dir = pm.get_export_directory()
   config_dir = pm.get_config_directory()
   log_dir = pm.get_log_directory()

   # Resolve relative paths
   full_path = pm.resolve_path('results/data.json')

   # Create backup paths
   backup_path = pm.create_backup_path('results.json')

Network Utilities
-----------------

**Download Management:**

.. code-block:: python

   from utils.network_utils import DownloadManager

   dm = DownloadManager()

   # Download reference data
   success = dm.download_file(
       'https://example.com/reference_data.json',
       'local_reference.json',
       progress_callback=print_progress
   )

   if success:
       print("Download completed")
   else:
       print("Download failed")

**API Integration:**

.. code-block:: python

   from utils.network_utils import APIClient

   client = APIClient()

   # Query mathematical databases
   results = client.query_oeis('A000040')  # Prime numbers
   papers = client.search_arxiv('Riemann hypothesis')

   # Submit computational results
   response = client.submit_results(
       problem='riemann_zeros',
       results=zeros_data,
       metadata={'precision': 100}
   )

System Information
------------------

**System Diagnostics:**

.. code-block:: python

   from utils.system_utils import SystemInfo

   sys_info = SystemInfo()

   # Get system information
   info = sys_info.get_system_info()
   print(f"CPU: {info['cpu_model']}")
   print(f"Memory: {info['total_memory']} GB")
   print(f"OS: {info['os_version']}")

   # Performance monitoring
   perf = sys_info.get_performance_info()
   print(f"CPU usage: {perf['cpu_percent']}%")
   print(f"Memory usage: {perf['memory_percent']}%")

**Resource Monitoring:**

.. code-block:: python

   from utils.system_utils import ResourceMonitor

   monitor = ResourceMonitor()

   # Monitor computation resources
   with monitor.track_resources():
       # Run computation
       result = run_expensive_computation()

   # Get resource usage
   usage = monitor.get_resource_usage()
   print(f"Peak memory: {usage['peak_memory_mb']} MB")
   print(f"Total time: {usage['total_time_seconds']} s")

Benchmarking Tools
-------------------

**Performance Benchmarking:**

.. code-block:: python

   from utils.benchmark_utils import PerformanceBenchmark

   benchmark = PerformanceBenchmark()

   # Benchmark algorithm
   results = benchmark.benchmark_algorithm(
       algorithm=riemann_zero_verification,
       test_cases=[
           {'start_height': 1000, 'num_zeros': 10},
           {'start_height': 10000, 'num_zeros': 50},
           {'start_height': 100000, 'num_zeros': 100}
       ]
   )

   # Generate report
   benchmark.generate_report(results, 'benchmark_report.html')

**Comparative Analysis:**

.. code-block:: python

   from utils.benchmark_utils import ComparativeBenchmark

   comp_benchmark = ComparativeBenchmark()

   # Compare different implementations
   algorithms = {
       'cpu_version': cpu_riemann_solver,
       'gpu_version': gpu_riemann_solver,
       'optimized_version': optimized_riemann_solver
   }

   comparison = comp_benchmark.compare_algorithms(
       algorithms, test_case={'start_height': 10000, 'num_zeros': 50}
   )

   print("Performance comparison:")
   for name, metrics in comparison.items():
       print(f"{name}: {metrics['time_seconds']}s, {metrics['memory_mb']}MB")

Testing Utilities
-----------------

**Automated Testing:**

.. code-block:: python

   from utils.test_utils import TestRunner

   test_runner = TestRunner()

   # Run all tests
   results = test_runner.run_all_tests()

   # Run specific test suite
   math_tests = test_runner.run_test_suite('mathematical_tests')

   # Generate test report
   test_runner.generate_report(results, 'test_report.html')

**Test Data Generation:**

.. code-block:: python

   from utils.test_utils import TestDataGenerator

   generator = TestDataGenerator()

   # Generate test data
   test_zeros = generator.generate_riemann_zeros(50)
   test_flow = generator.generate_fluid_flow(64, 64)

   # Validate test data
   is_valid = generator.validate_test_data(test_zeros, 'riemann_zeros')

   if is_valid:
       print("Test data generated successfully")
   else:
       print("Test data validation failed")

Integration Testing
-------------------

**End-to-End Testing:**

.. code-block:: python

   from utils.integration_tests import IntegrationTester

   tester = IntegrationTester()

   # Test complete workflow
   test_result = tester.test_full_workflow(
       problem='navier_stokes',
       parameters={'grid_size': 32, 'time_steps': 100},
       expected_outputs=['velocity_field', 'pressure_field']
   )

   if test_result['success']:
       print("Integration test passed")
   else:
       print(f"Integration test failed: {test_result['error']}")

**GUI Testing:**

.. code-block:: python

   from utils.integration_tests import GUITester

   gui_tester = GUITester()

   # Test GUI components
   gui_tester.test_problem_selection()
   gui_tester.test_parameter_input()
   gui_tester.test_result_display()
   gui_tester.test_export_functionality()

   # Generate GUI test report
   report = gui_tester.generate_report()

Best Practices
--------------

**Error Handling:**

.. code-block:: python

   # Robust error handling pattern
   def safe_computation(computation_func, *args, **kwargs):
       try:
           result = computation_func(*args, **kwargs)
           logger.log_info("Computation completed successfully")
           return result, None
       except ComputationError as e:
           logger.log_error(f"Computation error: {e}")
           return None, str(e)
       except MemoryError as e:
           logger.log_error(f"Memory error: {e}")
           # Try memory optimization
           mem_opt.optimize_memory()
           return None, "Memory optimization applied, please retry"
       except Exception as e:
           logger.log_critical(f"Unexpected error: {e}")
           return None, f"Unexpected error: {str(e)}"

**Resource Management:**

.. code-block:: python

   # Proper resource management
   class ResourceManagedComputation:
       def __init__(self):
           self.memory_opt = MemoryOptimizer()
           self.gpu_accelerator = GPUAccelerator()
           self.logger = ErrorLogger()

       def __enter__(self):
           self.logger.log_info("Starting computation")
           return self

       def __exit__(self, exc_type, exc_val, exc_tb):
           # Clean up resources
           self.memory_opt.cleanup()
           self.gpu_accelerator.cleanup()
           self.logger.log_info("Computation finished")

   # Usage
   with ResourceManagedComputation() as comp:
       result = comp.run_computation()

**Configuration Management:**

.. code-block:: python

   # Configuration with validation
   def load_validated_config(config_file):
       config_mgr = ConfigManager()

       # Load configuration
       config = config_mgr.load_config(config_file)

       # Validate configuration
       validator = ParameterValidator()
       is_valid, errors = validator.validate_config(config)

       if not is_valid:
           # Try to fix common issues
           config = config_mgr.fix_common_config_issues(config)
           is_valid, errors = validator.validate_config(config)

           if not is_valid:
               raise ConfigurationError(f"Invalid configuration: {errors}")

       return config

Troubleshooting
---------------

**Common Issues:**

1. **Memory Errors**: Use memory optimizer or reduce problem size
2. **GPU Issues**: Check GPU drivers and CUDA installation
3. **File Permission Errors**: Ensure write access to export directories
4. **Network Timeouts**: Increase timeout values for large downloads
5. **Configuration Errors**: Validate configuration files before use

**Debug Tools:**

.. code-block:: python

   def debug_system_issue():
       """Comprehensive system debugging"""
       sys_info = SystemInfo()
       mem_opt = MemoryOptimizer()
       gpu = GPUAccelerator()

       # Gather diagnostic information
       diagnostics = {
           'system': sys_info.get_system_info(),
           'memory': mem_opt.get_memory_info(),
           'gpu': gpu.get_device_info() if gpu.is_available() else None,
           'configuration': config_mgr.get_current_config(),
           'logs': logger.get_recent_logs()
       }

       # Save diagnostics
       with open('diagnostics.json', 'w') as f:
           json.dump(diagnostics, f, indent=2)

       return diagnostics

**Performance Optimization:**

.. code-block:: python

   def optimize_performance():
       """Apply all available optimizations"""
       optimizations = {
           'memory': MemoryOptimizer().optimize_memory(),
           'gpu': GPUAccelerator().enable_acceleration(),
           'config': ConfigManager().optimize_config(),
           'system': SystemInfo().tune_system_settings()
       }

       applied = [k for k, v in optimizations.items() if v]
       logger.log_info(f"Applied optimizations: {applied}")

       return applied

References
----------

**Python Libraries:**

- **NumPy**: Harris et al. (2020). Array programming with NumPy
- **SciPy**: Virtanen et al. (2020). SciPy 1.0: fundamental algorithms for scientific computing
- **SymPy**: Meurer et al. (2017). SymPy: symbolic computing in Python
- **Matplotlib**: Hunter, J. D. (2007). Matplotlib: A 2D graphics environment

**Performance Optimization:**

- **Memory Management**: Python memory management documentation
- **GPU Computing**: CUDA programming guide
- **Parallel Processing**: Python multiprocessing documentation
- **Profiling**: Python cProfile documentation

**Testing and Validation:**

- **Unit Testing**: Python unittest documentation
- **Integration Testing**: pytest documentation
- **Benchmarking**: Python timeit documentation
- **Code Coverage**: coverage.py documentation
