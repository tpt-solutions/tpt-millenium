Visualization API
==================

This section documents the visualization and plotting capabilities of TPT Millennium for mathematical data analysis and result presentation.

.. currentmodule:: utils

Core Visualization Classes
--------------------------

Result Plotter
~~~~~~~~~~~~~~

.. automodule:: utils.result_plotter
   :members:
   :undoc-members:
   :show-inheritance:

**Key Features:**

.. autoclass:: ResultPlotter
   :members:
   :undoc-members:
   :show-inheritance:

**Usage Example:**

.. code-block:: python

   from utils.result_plotter import ResultPlotter

   # Create plotter instance
   plotter = ResultPlotter()

   # Plot Riemann zeta zeros
   zeros_data = riemann_solver.get_zeros()
   plotter.plot_complex_plane(zeros_data, title="Riemann Zeta Zeros")

   # Plot Navier-Stokes velocity field
   velocity_data = ns_solver.get_velocity_field()
   plotter.plot_vector_field(velocity_data, title="Fluid Velocity Field")

Interactive Plotting
~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   # Create interactive plot
   interactive_plot = plotter.create_interactive_plot(
       data=results,
       plot_type='complex_plane',
       parameters={
           'zoom': True,
           'pan': True,
           'selection': True,
           'export': ['png', 'svg', 'pdf']
       }
   )

   # Display interactive plot
   interactive_plot.show()

Mathematical Plot Types
-----------------------

Complex Plane Visualization
~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Riemann Zeta Zeros:**

.. code-block:: python

   def plot_riemann_zeros(zeros, height_range=None):
       """
       Plot Riemann zeta function zeros in the complex plane.

       Parameters:
       - zeros: List of complex zeros
       - height_range: Optional range for imaginary parts
       """
       plotter = ResultPlotter()

       # Plot zeros on critical line
       plotter.plot_complex_plane(
           zeros,
           title="Riemann Zeta Function Zeros",
           xlabel="Real Part",
           ylabel="Imaginary Part",
           color='red',
           marker='x',
           size=50
       )

       # Add critical line reference
       plotter.add_reference_line(x=0.5, orientation='vertical',
                                 label='Critical Line (Re(s) = 1/2)')

       return plotter.get_figure()

**Complex Function Visualization:**

.. code-block:: python

   def plot_complex_function(func, domain):
       """
       Visualize complex-valued function on a domain.

       Parameters:
       - func: Complex function to plot
       - domain: Domain specification (rectangle, disk, etc.)
       """
       # Generate mesh grid
       real_parts, imag_parts = create_complex_mesh(domain)

       # Evaluate function
       values = evaluate_complex_function(func, real_parts, imag_parts)

       # Plot magnitude and phase
       plotter.plot_complex_function_magnitude(values, real_parts, imag_parts)
       plotter.plot_complex_function_phase(values, real_parts, imag_parts)

Vector Field Visualization
~~~~~~~~~~~~~~~~~~~~~~~~~

**Navier-Stokes Flow Fields:**

.. code-block:: python

   def plot_fluid_flow(velocity_field, pressure_field=None):
       """
       Plot fluid velocity field with optional pressure contours.

       Parameters:
       - velocity_field: 2D or 3D velocity array
       - pressure_field: Optional pressure field for contours
       """
       plotter = ResultPlotter()

       # Plot velocity vectors
       plotter.plot_vector_field(
           velocity_field,
           title="Fluid Velocity Field",
           arrow_scale=0.5,
           arrow_width=0.005,
           color_by_magnitude=True
       )

       # Add pressure contours if available
       if pressure_field is not None:
           plotter.add_contours(
               pressure_field,
               levels=20,
               colors='black',
               linewidths=0.5,
               alpha=0.7
           )

       # Add colorbar
       plotter.add_colorbar(label="Velocity Magnitude")

       return plotter.get_figure()

**Streamline Visualization:**

.. code-block:: python

   def plot_streamlines(velocity_field, start_points=None):
       """
       Plot streamlines of vector field.

       Parameters:
       - velocity_field: Velocity field data
       - start_points: Starting points for streamlines
       """
       plotter = ResultPlotter()

       # Generate streamline starting points
       if start_points is None:
           start_points = generate_streamline_starts(velocity_field)

       # Plot streamlines
       plotter.plot_streamlines(
           velocity_field,
           start_points,
           linewidth=1.0,
           color='blue',
           alpha=0.8
       )

       return plotter.get_figure()

Algebraic Geometry Visualization
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Hodge Conjecture Cycles:**

.. code-block:: python

   def plot_algebraic_cycles(cycles, ambient_space):
       """
       Plot algebraic cycles in projective space.

       Parameters:
       - cycles: List of algebraic cycles
       - ambient_space: Ambient projective space
       """
       plotter = ResultPlotter()

       for i, cycle in enumerate(cycles):
           # Plot each cycle
           plotter.plot_algebraic_cycle(
               cycle,
               ambient_space,
               label=f"Cycle {i+1}",
               color=get_cycle_color(i),
               alpha=0.7
           )

       # Add coordinate axes
       plotter.add_coordinate_axes()

       return plotter.get_figure()

**Chern Classes Visualization:**

.. code-block:: python

   def plot_chern_classes(bundle, chern_classes):
       """
       Visualize Chern classes of a vector bundle.

       Parameters:
       - bundle: Vector bundle data
       - chern_classes: Computed Chern classes
       """
       plotter = ResultPlotter()

       # Plot Chern class polynomials
       for degree, chern_class in enumerate(chern_classes, 1):
           plotter.plot_polynomial(
               chern_class,
               label=f"c_{degree}",
               degree=degree
           )

       plotter.set_title("Chern Classes")
       plotter.add_legend()

       return plotter.get_figure()

Number Theory Visualization
---------------------------

Prime Distribution Plots
~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   def plot_prime_distribution(primes, max_value):
       """
       Plot prime number distribution.

       Parameters:
       - primes: List of prime numbers
       - max_value: Maximum value to plot
       """
       plotter = ResultPlotter()

       # Plot primes on number line
       plotter.plot_discrete_points(
           primes,
           y_values=[0.5] * len(primes),  # All at same height
           title="Prime Number Distribution",
           xlabel="Number",
           ylabel="",
           marker='|',
           markersize=1
       )

       # Add reference lines
       plotter.add_reference_line(y=0.5, orientation='horizontal')
       plotter.set_xlim(0, max_value)

       return plotter.get_figure()

Zeta Function Zeros
~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   def plot_zeta_zeros_histogram(zeros, bin_width=1.0):
       """
       Plot histogram of zeta function zero spacings.

       Parameters:
       - zeros: Complex zeros of zeta function
       - bin_width: Histogram bin width
       """
       plotter = ResultPlotter()

       # Extract imaginary parts
       imag_parts = [zero.imag for zero in zeros]

       # Compute spacings
       spacings = compute_zero_spacings(imag_parts)

       # Plot histogram
       plotter.plot_histogram(
           spacings,
           bins=int(max(spacings) / bin_width),
           title="Zeta Zero Spacing Distribution",
           xlabel="Spacing",
           ylabel="Frequency",
           alpha=0.7
       )

       # Add theoretical prediction (GOE)
       plotter.add_theoretical_curve(
           lambda x: goe_spacing_distribution(x),
           label="GOE Prediction",
           color='red',
           linestyle='--'
       )

       return plotter.get_figure()

Computational Results Visualization
-----------------------------------

Convergence Plots
~~~~~~~~~~~~~~~~~

.. code-block:: python

   def plot_convergence_history(history, tolerance=None):
       """
       Plot convergence history of iterative algorithm.

       Parameters:
       - history: List of residual values or errors
       - tolerance: Optional convergence tolerance
       """
       plotter = ResultPlotter()

       iterations = range(1, len(history) + 1)

       plotter.plot_line(
           iterations,
           history,
           title="Convergence History",
           xlabel="Iteration",
           ylabel="Residual/Error",
           marker='o',
           markersize=3
       )

       # Add tolerance line if specified
       if tolerance is not None:
           plotter.add_reference_line(
               y=tolerance,
               orientation='horizontal',
               color='red',
               linestyle='--',
               label=f'Tolerance: {tolerance}'
           )

       # Use logarithmic scale for y-axis
       plotter.set_yscale('log')

       return plotter.get_figure()

Error Analysis Plots
~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   def plot_error_analysis(results, reference=None):
       """
       Plot error analysis for computational results.

       Parameters:
       - results: Computed results
       - reference: Optional reference solution
       """
       plotter = ResultPlotter()

       if reference is not None:
           # Plot absolute error
           absolute_errors = compute_absolute_errors(results, reference)
           plotter.plot_line(
               range(len(absolute_errors)),
               absolute_errors,
               title="Absolute Error Analysis",
               xlabel="Data Point",
               ylabel="Absolute Error",
               color='red'
           )

           # Plot relative error
           relative_errors = compute_relative_errors(results, reference)
           plotter.plot_line(
               range(len(relative_errors)),
               relative_errors,
               title="Relative Error Analysis",
               xlabel="Data Point",
               ylabel="Relative Error",
               color='blue'
           )

       else:
           # Plot error bounds
           error_bounds = estimate_error_bounds(results)
           plotter.plot_error_bars(
               range(len(results)),
               results,
               error_bounds,
               title="Results with Error Bounds",
               xlabel="Data Point",
               ylabel="Value"
           )

       return plotter.get_figure()

Performance Visualization
~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   def plot_performance_metrics(metrics):
       """
       Plot computational performance metrics.

       Parameters:
       - metrics: Dictionary of performance data
       """
       plotter = ResultPlotter()

       # Plot execution time
       if 'execution_time' in metrics:
           plotter.plot_bar(
               list(metrics.keys()),
               [m['execution_time'] for m in metrics.values()],
               title="Execution Time by Algorithm",
               xlabel="Algorithm",
               ylabel="Time (seconds)"
           )

       # Plot memory usage
       if 'memory_usage' in metrics:
           plotter.plot_bar(
               list(metrics.keys()),
               [m['memory_usage'] for m in metrics.values()],
               title="Memory Usage by Algorithm",
               xlabel="Algorithm",
               ylabel="Memory (MB)"
           )

       return plotter.get_figure()

Advanced Visualization Features
-------------------------------

3D Visualization
~~~~~~~~~~~~~~~~

**3D Vector Fields:**

.. code-block:: python

   def plot_3d_vector_field(vector_field_3d):
       """
       Plot 3D vector field using Mayavi or PyVista.

       Parameters:
       - vector_field_3d: 3D vector field data
       """
       try:
           import mayavi.mlab as mlab

           # Create 3D visualization
           mlab.figure()

           # Plot vector field
           mlab.quiver3d(*vector_field_3d)

           # Add scalar field if available
           if hasattr(vector_field_3d, 'magnitude'):
               mlab.scalar_field(vector_field_3d.magnitude)

           return mlab.gcf()

       except ImportError:
           print("Mayavi not available, falling back to matplotlib")
           return plot_3d_vector_field_fallback(vector_field_3d)

**3D Algebraic Varieties:**

.. code-block:: python

   def plot_3d_algebraic_variety(polynomial_system):
       """
       Plot 3D algebraic variety defined by polynomials.

       Parameters:
       - polynomial_system: System of polynomial equations
       """
       plotter = ResultPlotter()

       # Generate surface points
       points = solve_polynomial_system(polynomial_system)

       # Plot 3D surface
       plotter.plot_3d_surface(
           points,
           title="Algebraic Variety",
           xlabel="x",
           ylabel="y",
           zlabel="z"
       )

       return plotter.get_figure()

Animation and Time Series
~~~~~~~~~~~~~~~~~~~~~~~~~

**Time Evolution Animation:**

.. code-block:: python

   def create_time_evolution_animation(time_series_data):
       """
       Create animation of time-evolving data.

       Parameters:
       - time_series_data: List of data snapshots over time
       """
       plotter = ResultPlotter()

       # Create animation
       animation = plotter.create_animation(
           time_series_data,
           interval=100,  # milliseconds between frames
           title="Time Evolution"
       )

       return animation

**Parameter Study Animation:**

.. code-block:: python

   def create_parameter_study_animation(parameter_range, results):
       """
       Create animation showing results for different parameters.

       Parameters:
       - parameter_range: Range of parameter values
       - results: Results for each parameter value
       """
       plotter = ResultPlotter()

       # Create parameter animation
       animation = plotter.create_parameter_animation(
           parameter_range,
           results,
           title="Parameter Study"
       )

       return animation

Interactive Features
--------------------

Data Exploration Tools
~~~~~~~~~~~~~~~~~~~~~~

**Zoom and Pan:**

.. code-block:: python

   def create_interactive_plot(data, plot_type='auto'):
       """
       Create interactive plot with zoom, pan, and selection.

       Parameters:
       - data: Data to plot
       - plot_type: Type of plot ('auto', 'complex', 'vector', etc.)
       """
       plotter = ResultPlotter()

       # Create interactive plot
       interactive_plot = plotter.create_interactive_plot(
           data,
           plot_type=plot_type,
           tools=['zoom', 'pan', 'selection', 'save']
       )

       return interactive_plot

**Data Selection and Analysis:**

.. code-block:: python

   def add_data_selection_tools(plot, callback=None):
       """
       Add data selection and analysis tools to plot.

       Parameters:
       - plot: Plot to enhance
       - callback: Function to call when data is selected
       """
       # Add selection tools
       plot.add_selection_tool(callback=callback)

       # Add analysis tools
       plot.add_analysis_tools([
           'statistics',
           'histogram',
           'correlation',
           'regression'
       ])

       return plot

Export and Publishing
---------------------

Multiple Format Export
~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   def export_plot(plot, filename, formats=None):
       """
       Export plot in multiple formats.

       Parameters:
       - plot: Plot to export
       - filename: Base filename
       - formats: List of formats ('png', 'svg', 'pdf', 'eps')
       """
       if formats is None:
           formats = ['png', 'pdf']

       plotter = ResultPlotter()

       for fmt in formats:
           output_filename = f"{filename}.{fmt}"
           plotter.export_plot(plot, output_filename, format=fmt)

           print(f"Exported {output_filename}")

**Publication-Ready Figures:**

.. code-block:: python

   def create_publication_figure(data, style='nature'):
       """
       Create publication-ready figure with proper styling.

       Parameters:
       - data: Data to plot
       - style: Journal style ('nature', 'science', 'ieee', etc.)
       """
       plotter = ResultPlotter()

       # Apply journal style
       plotter.set_journal_style(style)

       # Create high-quality plot
       figure = plotter.create_high_quality_plot(
           data,
           title=None,  # Titles usually in captions
           figsize=(8, 6),  # Standard figure size
           dpi=300  # High resolution
       )

       return figure

Customization and Styling
--------------------------

Plot Styling
~~~~~~~~~~~~

**Color Schemes:**

.. code-block:: python

   def apply_color_scheme(plot, scheme='default'):
       """
       Apply predefined color scheme to plot.

       Parameters:
       - plot: Plot to style
       - scheme: Color scheme name
       """
       color_schemes = {
           'default': ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728'],
           'publication': ['#000000', '#404040', '#808080', '#c0c0c0'],
           'colorblind': ['#0072B2', '#E69F00', '#F0E442', '#009E73']
       }

       if scheme in color_schemes:
           plot.set_colors(color_schemes[scheme])

       return plot

**Font and Layout Customization:**

.. code-block:: python

   def customize_plot_appearance(plot, font_size=12, style='modern'):
       """
       Customize plot appearance for different contexts.

       Parameters:
       - plot: Plot to customize
       - font_size: Base font size
       - style: Style preset
       """
       # Apply style presets
       if style == 'modern':
           plot.set_font('DejaVu Sans', font_size)
           plot.set_line_width(2.0)
           plot.set_marker_size(6)
       elif style == 'classic':
           plot.set_font('Times New Roman', font_size)
           plot.set_line_width(1.5)
           plot.set_marker_size(4)

       return plot

Integration with GUI
--------------------

Automatic Plot Generation
~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   # Automatic plot generation in GUI
   class ProblemWidget(QTabWidget):
       def __init__(self):
           super().__init__()
           self.plotter = ResultPlotter()

       def display_results(self, results):
           # Automatically generate appropriate plots
           plots = self.plotter.generate_plots(results)

           # Display plots in GUI
           for plot in plots:
               self.add_plot_tab(plot)

       def export_plots(self, results, filename):
           # Export all relevant plots
           self.plotter.export_all_plots(results, filename)

Real-time Visualization
~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   def setup_real_time_visualization(computation_thread):
       """
       Set up real-time visualization during computation.

       Parameters:
       - computation_thread: Running computation thread
       """
       plotter = ResultPlotter()

       # Create real-time plot
       real_time_plot = plotter.create_real_time_plot()

       # Connect to computation updates
       computation_thread.progress_updated.connect(
           lambda progress: update_real_time_plot(real_time_plot, progress)
       )

       return real_time_plot

Performance Considerations
--------------------------

Efficient Plotting
~~~~~~~~~~~~~~~~~~

**Large Dataset Handling:**

.. code-block:: python

   def plot_large_dataset(data, max_points=10000):
       """
       Efficiently plot large datasets using sampling.

       Parameters:
       - data: Large dataset
       - max_points: Maximum number of points to plot
       """
       plotter = ResultPlotter()

       if len(data) > max_points:
           # Sample data for plotting
           indices = sample_indices(len(data), max_points)
           plot_data = data[indices]
       else:
           plot_data = data

       return plotter.plot_data(plot_data)

**Memory Optimization:**

.. code-block:: python

   def optimize_plot_memory(plot):
       """
       Optimize plot for memory efficiency.

       Parameters:
       - plot: Plot to optimize
       """
       # Reduce data precision if possible
       plot.reduce_precision()

       # Use efficient data structures
       plot.optimize_data_structures()

       # Clear unnecessary cached data
       plot.clear_cache()

       return plot

Best Practices
--------------

Visualization Guidelines
~~~~~~~~~~~~~~~~~~~~~~~~

**Clarity and Readability:**

1. **Choose appropriate plot types** for your data
2. **Use clear labels and legends** for all elements
3. **Select color schemes** that are accessible
4. **Ensure sufficient contrast** for all text and lines
5. **Provide context** with reference lines and annotations

**Mathematical Accuracy:**

1. **Use appropriate scales** (linear, log, etc.)
2. **Include error bars** when relevant
3. **Show uncertainty** in data visualization
4. **Validate visual results** against numerical data
5. **Document visualization methods** and parameters

**Publication Standards:**

1. **Follow journal guidelines** for figure preparation
2. **Use vector formats** (PDF, SVG) for publication
3. **Ensure high resolution** (300+ DPI)
4. **Create self-contained figures** with all necessary information
5. **Include figure captions** and references

Troubleshooting
---------------

Common Issues
~~~~~~~~~~~~~

**Performance Problems:**

- **Large datasets**: Use sampling or aggregation
- **Complex plots**: Simplify or use lower resolution
- **Memory issues**: Clear cache and optimize data structures
- **Slow rendering**: Use faster backends or reduce complexity

**Display Issues:**

- **Missing fonts**: Install required font packages
- **Color problems**: Check color scheme compatibility
- **Layout issues**: Adjust figure size and margins
- **Export failures**: Verify file permissions and formats

**Data Issues:**

- **Invalid data**: Validate input data before plotting
- **Missing values**: Handle NaN and infinite values appropriately
- **Scale problems**: Check data ranges and use appropriate scaling
- **Type errors**: Ensure data types are compatible with plotting functions

Debugging Tools
~~~~~~~~~~~~~~~

.. code-block:: python

   def debug_plotting_issue(plot, data):
       """
       Debug common plotting issues.

       Parameters:
       - plot: Plot object with issues
       - data: Data being plotted
       """
       # Check data validity
       print(f"Data shape: {data.shape}")
       print(f"Data type: {data.dtype}")
       print(f"Data range: {data.min()} to {data.max()}")

       # Check for invalid values
       nan_count = np.isnan(data).sum()
       inf_count = np.isinf(data).sum()

       print(f"NaN values: {nan_count}")
       print(f"Infinite values: {inf_count}")

       # Validate plot object
       print(f"Plot backend: {plot.get_backend()}")
       print(f"Plot size: {plot.get_size_inches()}")

       return {
           'data_valid': nan_count == 0 and inf_count == 0,
           'plot_valid': plot.is_valid()
       }

References
----------

**Visualization Libraries:**

- **Matplotlib**: Hunter, J. D. (2007). Matplotlib: A 2D graphics environment
- **Plotly**: Plotly Technologies Inc. (2015). Collaborative data science
- **Mayavi**: Ramachandran, P., & Varoquaux, G. (2011). Mayavi: 3D visualization of scientific data
- **Bokeh**: Bokeh Development Team (2018). Bokeh: Python library for interactive visualization

**Scientific Visualization:**

- **Scientific Visualization**: Brodlie et al. (2012). Scientific Visualization: Techniques and Applications
- **Information Visualization**: Spence, R. (2007). Information Visualization
- **Data Visualization**: Tufte, E. R. (2001). The Visual Display of Quantitative Information

**Color and Perception:**

- **Color Universal Design**: Ishihara et al. (2003). Color universal design
- **Visualization Analysis and Design**: Munzner, T. (2014). Visualization Analysis and Design
- **ColorBrewer**: Harrower, M., & Brewer, C. A. (2003). ColorBrewer.org: An online tool for selecting colour schemes
