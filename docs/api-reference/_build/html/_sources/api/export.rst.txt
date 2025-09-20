Export and Publishing API
===========================

This section documents the export and publishing capabilities of TPT Millennium for sharing computational results with the research community.

.. currentmodule:: utils.result_exporter

Core Export Classes
-------------------

ResultExporter
--------------

.. automodule:: utils.result_exporter
   :members:
   :undoc-members:
   :show-inheritance:

**Key Methods:**

.. autofunction:: utils.result_exporter.ResultExporter.export_to_json
.. autofunction:: utils.result_exporter.ResultExporter.export_to_csv
.. autofunction:: utils.result_exporter.ResultExporter.export_to_latex
.. autofunction:: utils.result_exporter.ResultExporter.export_to_pdf

**Usage Examples:**

Academic Publishing
~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   from utils.result_exporter import ResultExporter

   # Create exporter with academic formatting
   exporter = ResultExporter(academic_mode=True)

   # Export Riemann zeta zero verification results
   riemann_results = {
       'zeros': [0.5 + 14.134725j, 0.5 + 21.022040j],
       'precision': 100,
       'verification_range': 'First 10 zeros',
       'computation_time': '2.5 hours',
       'method': 'Odlyzko-Schönhage algorithm'
   }

   # Generate LaTeX for journal submission
   exporter.export_to_latex(
       riemann_results,
       'riemann_zeros_verification.tex',
       template='academic_paper'
   )

   # Create PDF with embedded plots
   exporter.export_to_pdf(
       riemann_results,
       'riemann_zeros_verification.pdf',
       include_plots=True
   )

Data Interchange
~~~~~~~~~~~~~~~~

.. code-block:: python

   # Export for data sharing
   navier_stokes_data = {
       'velocity_field': velocity_array,
       'pressure_field': pressure_array,
       'grid_size': 128,
       'reynolds_number': 1000,
       'time_steps': 1000,
       'metadata': {
           'solver': 'fractional_step',
           'precision': 'double',
           'boundary_conditions': 'no_slip'
       }
   }

   # JSON export for web applications
   exporter.export_to_json(
       navier_stokes_data,
       'fluid_simulation_data.json',
       pretty_print=True,
       compress=True
   )

   # CSV export for spreadsheet analysis
   exporter.export_to_csv(
       navier_stokes_data,
       'fluid_simulation_data.csv',
       include_metadata=True
   )

Export Formats
--------------

JSON Export
~~~~~~~~~~~

**Features:**

- **Structured data**: Hierarchical organization of results
- **Metadata preservation**: Includes computation parameters and settings
- **Type preservation**: Maintains data types (complex numbers, arrays)
- **Compression**: Optional gzip compression for large files
- **Pretty printing**: Human-readable formatting

**Example Output:**

.. code-block:: json

   {
     "problem": "riemann_hypothesis",
     "computation": {
       "zeros": [
         {"real": 0.5, "imag": 14.134725141734693},
         {"real": 0.5, "imag": 21.022039638771554}
       ],
       "precision": 100,
       "verification_method": "critical_line"
     },
     "metadata": {
       "timestamp": "2025-01-18T10:30:00Z",
       "version": "1.0.0",
       "computation_time": 7200.5,
       "system_info": {
         "cpu": "Intel Core i7",
         "memory": "16GB",
         "os": "Linux"
       }
     }
   }

CSV Export
~~~~~~~~~~

**Features:**

- **Tabular format**: Compatible with Excel, R, and data analysis tools
- **Multiple sheets**: Separate worksheets for different data types
- **Headers**: Descriptive column headers with units
- **Metadata**: Computation parameters in separate sheet
- **Data validation**: Automatic data type detection

**Example Output:**

.. code-block::

   Riemann Zeros Verification Results
   ==================================

   Zero Index,Real Part,Imaginary Part,Verification Status
   1,0.5,14.134725141734693,VERIFIED
   2,0.5,21.022039638771554,VERIFIED
   3,0.5,25.010857580145688,VERIFIED

   Computation Metadata
   ====================

   Parameter,Value
   Precision,100
   Algorithm,Odlyzko-Schönhage
   Start Height,1000000
   Number of Zeros,10
   Computation Time (s),7200.5

LaTeX Export
~~~~~~~~~~~~

**Features:**

- **Academic formatting**: Professional mathematical typesetting
- **Equation rendering**: Proper display of mathematical expressions
- **Table generation**: Automated table creation for data
- **Bibliography**: Citation management and references
- **Figure inclusion**: Automatic plot embedding

**Example Output:**

.. code-block:: latex

   \documentclass[11pt,a4paper]{article}
   \usepackage{amsmath,amssymb,graphicx}

   \title{Riemann Hypothesis: Zero Verification Results}
   \author{TPT Millennium v1.0.0}
   \date{\today}

   \begin{document}

   \maketitle

   \section{Results}

   The first ten zeros of the Riemann zeta function have been verified
   to lie on the critical line $\Re(s) = 1/2$ with 100-digit precision:

   \begin{table}[h]
   \centering
   \begin{tabular}{|c|c|c|}
   \hline
   Zero Index & Imaginary Part & Verification Status \\
   \hline
   1 & 14.134725141734693 & VERIFIED \\
   2 & 21.022039638771554 & VERIFIED \\
   3 & 25.010857580145688 & VERIFIED \\
   \hline
   \end{tabular}
   \caption{First three verified zeros}
   \end{table}

   \section{Methodology}

   The verification was performed using the Odlyzko-Schönhage algorithm
   with the following parameters:

   \begin{itemize}
   \item Precision: 100 decimal digits
   \item Start height: $10^6$
   \item Number of zeros: 10
   \item Computation time: 7200.5 seconds
   \end{itemize}

   \end{document}

PDF Export
~~~~~~~~~~

**Features:**

- **Self-contained**: All data and plots embedded
- **Professional layout**: Academic paper formatting
- **Hyperlinks**: Cross-references and web links
- **Bookmarks**: Navigation aids for long documents
- **Compression**: Optimized file size

**Generation Process:**

1. **LaTeX compilation**: Generate intermediate LaTeX
2. **Plot embedding**: Include matplotlib figures
3. **PDF generation**: Use pdflatex or xelatex
4. **Optimization**: Compress and optimize PDF

Publishing Workflows
--------------------

Academic Journal Submission
~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   def prepare_journal_submission(results, journal_format):
       """
       Prepare results for academic journal submission.

       Parameters:
       - results: Computation results dictionary
       - journal_format: Target journal ('nature', 'science', 'ieee')
       """
       exporter = ResultExporter()

       # Configure for specific journal
       exporter.set_journal_format(journal_format)

       # Generate manuscript files
       manuscript_files = exporter.generate_manuscript_package(
           results,
           include_supplementary=True,
           include_data=True
       )

       return manuscript_files

   # Example usage
   riemann_paper = prepare_journal_submission(
       riemann_results,
       'nature'
   )

Conference Presentation
~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   def create_presentation_materials(results, conference_theme):
       """
       Create presentation materials for conferences.

       Parameters:
       - results: Results to present
       - conference_theme: Conference theme/styling
       """
       exporter = ResultExporter()

       # Generate slides
       slides = exporter.generate_presentation_slides(
           results,
           theme=conference_theme,
           include_animations=True
       )

       # Create handout
       handout = exporter.generate_handout(
           results,
           format='pdf',
           include_notes=True
       )

       return {
           'slides': slides,
           'handout': handout
       }

Data Repository Submission
~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   def prepare_data_repository_submission(results, repository):
       """
       Prepare data for submission to research data repositories.

       Parameters:
       - results: Research data and results
       - repository: Target repository ('zenodo', 'figshare', 'dryad')
       """
       exporter = ResultExporter()

       # Generate repository package
       data_package = exporter.generate_repository_package(
           results,
           repository=repository,
           include_metadata=True,
           include_code=True
       )

       # Create data documentation
       documentation = exporter.generate_data_documentation(
           results,
           format='markdown',
           include_usage_examples=True
       )

       return {
           'data_package': data_package,
           'documentation': documentation
       }

Batch Export
~~~~~~~~~~~~

.. code-block:: python

   def batch_export_results(result_list, formats, base_filename):
       """
       Export multiple results in batch mode.

       Parameters:
       - result_list: List of result dictionaries
       - formats: List of export formats
       - base_filename: Base filename for exports
       """
       exporter = ResultExporter()

       exported_files = []

       for i, results in enumerate(result_list):
           filename_base = f"{base_filename}_{i+1}"

           for fmt in formats:
               filename = f"{filename_base}.{fmt.lower()}"
               export_method = getattr(exporter, f"export_to_{fmt.lower()}")

               export_method(results, filename)
               exported_files.append(filename)

       # Generate batch summary
       summary = exporter.generate_batch_summary(
           result_list,
           exported_files,
           formats
       )

       return exported_files, summary

Custom Templates
----------------

Template System
~~~~~~~~~~~~~~~

.. code-block:: python

   # Create custom export template
   custom_template = """
   # {title}

   ## Summary
   {summary}

   ## Results
   {results_table}

   ## Methodology
   {methodology}

   ## References
   {references}
   """

   exporter.register_template('custom_report', custom_template)

   # Use custom template
   exporter.export_with_template(
       results,
       'custom_report.md',
       template_name='custom_report'
   )

Template Variables
~~~~~~~~~~~~~~~~~~

**Available Variables:**

- ``{title}``: Document title
- ``{summary}``: Brief summary of results
- ``{results_table}``: Formatted results table
- ``{methodology}``: Description of computational method
- ``{parameters}``: Computation parameters
- ``{metadata}``: System and timing information
- ``{references}``: Academic references
- ``{plots}``: Embedded plot references

**Custom Variable Example:**

.. code-block:: python

   def add_custom_variables(results):
       """Add custom template variables."""
       custom_vars = {
           'conclusion': generate_conclusion(results),
           'future_work': suggest_future_work(results),
           'impact_statement': assess_scientific_impact(results)
       }

       return custom_vars

   # Register custom variables
   exporter.add_template_variables(custom_vars)

Quality Assurance
-----------------

Validation Checks
~~~~~~~~~~~~~~~~~

.. code-block:: python

   def validate_export_quality(exported_file, original_data):
       """
       Validate quality of exported files.

       Parameters:
       - exported_file: Path to exported file
       - original_data: Original computation data
       """
       validator = ExportValidator()

       # Check file integrity
       integrity_ok = validator.check_file_integrity(exported_file)

       # Validate data preservation
       data_ok = validator.validate_data_preservation(
           exported_file, original_data
       )

       # Check formatting quality
       format_ok = validator.check_formatting_quality(exported_file)

       return {
           'integrity': integrity_ok,
           'data_preservation': data_ok,
           'formatting': format_ok
       }

Automated Quality Checks
~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   # Automated export validation
   quality_report = exporter.validate_export_quality(
       exported_files=['results.json', 'results.pdf'],
       original_data=computation_results
   )

   if not quality_report['all_passed']:
       print("Export quality issues found:")
       for issue in quality_report['issues']:
           print(f"- {issue}")

   # Generate quality certificate
   certificate = exporter.generate_quality_certificate(
       quality_report,
       'export_quality_certificate.pdf'
   )

Archival and Preservation
-------------------------

Long-term Preservation
~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   def create_archival_package(results, preservation_format):
       """
       Create archival package for long-term preservation.

       Parameters:
       - results: Results to preserve
       - preservation_format: Archival format ('bagit', 'oais')
       """
       archivist = DataArchivist()

       # Create archival package
       archival_package = archivist.create_package(
           results,
           format=preservation_format,
           include_metadata=True,
           include_provenance=True
       )

       # Generate preservation metadata
       metadata = archivist.generate_preservation_metadata(
           results,
           format='xml',
           standard='premis'
       )

       return archival_package, metadata

Digital Preservation Standards
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Supported Standards:**

- **OAIS**: Open Archival Information System
- **BagIt**: Library of Congress bag format
- **PREMIS**: Preservation metadata standard
- **METS**: Metadata Encoding and Transmission Standard

**Implementation:**

.. code-block:: python

   # OAIS-compliant archival
   oais_package = create_oais_package(
       results,
       content_information={
           'type': 'mathematical_computation',
           'format': 'json',
           'size': get_data_size(results)
       },
       preservation_description={
           'original_format': 'python_dict',
           'software_environment': get_software_info(),
           'creation_date': get_current_timestamp()
       }
   )

Collaboration Features
----------------------

Shared Workspaces
~~~~~~~~~~~~~~~~~

.. code-block:: python

   def setup_collaboration_workspace(project_name, collaborators):
       """
       Set up shared workspace for collaborative research.

       Parameters:
       - project_name: Name of research project
       - collaborators: List of collaborator information
       """
       workspace = CollaborationWorkspace()

       # Create shared workspace
       workspace.create_workspace(
           project_name,
           collaborators=collaborators,
           permissions={
               'read': 'all',
               'write': 'collaborators',
               'admin': 'owner'
           }
       )

       # Set up automated export sharing
       workspace.enable_auto_sharing(
           formats=['pdf', 'json'],
           destinations=collaborators
       )

       return workspace

Version Control Integration
~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   def integrate_with_version_control(results, repository):
       """
       Integrate export with version control system.

       Parameters:
       - results: Results to version control
       - repository: Git repository path
       """
       vcs = VersionControlIntegration()

       # Create versioned export
       versioned_export = vcs.create_versioned_export(
           results,
           repository=repository,
           commit_message="Export computational results"
       )

       # Generate version history
       history = vcs.get_export_history(repository)

       return versioned_export, history

Peer Review Support
~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   def prepare_for_peer_review(results, reviewer_guidelines):
       """
       Prepare results package for peer review.

       Parameters:
       - results: Results to submit for review
       - reviewer_guidelines: Journal/conference guidelines
       """
       review_prep = PeerReviewPreparer()

       # Create review package
       review_package = review_prep.create_review_package(
           results,
           guidelines=reviewer_guidelines,
           include_raw_data=True,
           include_code=True
       )

       # Generate reviewer summary
       summary = review_prep.generate_reviewer_summary(
           results,
           format='pdf',
           include_confidential_notes=False
       )

       return review_package, summary

Performance Monitoring
----------------------

Export Performance
~~~~~~~~~~~~~~~~~~

.. code-block:: python

   def monitor_export_performance():
       """Monitor performance of export operations."""
       monitor = ExportPerformanceMonitor()

       # Track export times
       with monitor.track_export_time():
           exporter.export_to_pdf(large_results, 'output.pdf')

       # Get performance statistics
       stats = monitor.get_performance_stats()

       print(f"Export time: {stats['total_time']} seconds")
       print(f"Peak memory: {stats['peak_memory']} MB")
       print(f"File size: {stats['file_size']} MB")

Optimization Strategies
~~~~~~~~~~~~~~~~~~~~~~~

**Large Dataset Handling:**

.. code-block:: python

   def optimize_large_export(data, target_size_mb=100):
       """
       Optimize export for large datasets.

       Parameters:
       - data: Large dataset to export
       - target_size_mb: Target file size in MB
       """
       optimizer = ExportOptimizer()

       # Analyze data size
       data_size = optimizer.analyze_data_size(data)

       if data_size > target_size_mb * 1024 * 1024:
           # Apply compression
           compressed_data = optimizer.compress_data(data)

           # Split into chunks if still too large
           if optimizer.get_compressed_size(compressed_data) > target_size_mb * 1024 * 1024:
               chunks = optimizer.split_data(compressed_data, target_size_mb)
               return chunks
           else:
               return compressed_data
       else:
           return data

Error Handling and Recovery
---------------------------

Export Error Recovery
~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   def robust_export(results, filename, formats, max_retries=3):
       """
       Robust export with error recovery.

       Parameters:
       - results: Data to export
       - filename: Base filename
       - formats: List of export formats
       - max_retries: Maximum retry attempts
       """
       exporter = ResultExporter()

       for fmt in formats:
           for attempt in range(max_retries):
               try:
                   export_method = getattr(exporter, f"export_to_{fmt}")
                   export_method(results, f"{filename}.{fmt}")

                   print(f"Successfully exported {filename}.{fmt}")
                   break

               except ExportError as e:
                   if attempt == max_retries - 1:
                       print(f"Failed to export {filename}.{fmt}: {e}")
                       # Log error for later analysis
                       exporter.log_export_error(e, fmt, attempt)
                   else:
                       print(f"Export attempt {attempt + 1} failed, retrying...")
                       time.sleep(1)  # Wait before retry

Robustness Features
~~~~~~~~~~~~~~~~~~~

- **Automatic retry**: Failed exports are automatically retried
- **Partial recovery**: Resume interrupted exports
- **Backup creation**: Automatic backup of successful exports
- **Error logging**: Detailed error logs for troubleshooting
- **Fallback formats**: Alternative formats when primary format fails

Best Practices
--------------

Export Guidelines
~~~~~~~~~~~~~~~~~

**File Organization:**

1. **Consistent naming**: Use descriptive, consistent filenames
2. **Version control**: Include version numbers in filenames
3. **Directory structure**: Organize exports in logical directories
4. **Metadata**: Include comprehensive metadata with all exports
5. **Documentation**: Provide README files with export packages

**Quality Assurance:**

1. **Validation**: Always validate exported files
2. **Testing**: Test exports with target applications
3. **Review**: Have exports reviewed by colleagues
4. **Backup**: Maintain backups of important exports
5. **Archival**: Use appropriate archival formats for long-term storage

**Collaboration:**

1. **Version control**: Use git for collaborative projects
2. **Shared formats**: Choose formats accessible to all collaborators
3. **Documentation**: Maintain clear documentation of export processes
4. **Communication**: Discuss export requirements with collaborators
5. **Standards**: Follow community standards for data sharing

Troubleshooting
---------------

Common Export Issues
~~~~~~~~~~~~~~~~~~~~

**LaTeX Compilation Errors:**

- **Missing packages**: Install required LaTeX packages
- **Font issues**: Use system fonts or install missing fonts
- **Path problems**: Use absolute paths for included files
- **Memory limits**: Increase LaTeX memory limits for large documents

**PDF Generation Issues:**

- **Font embedding**: Ensure fonts are embedded in PDF
- **Image quality**: Check resolution of embedded images
- **File size**: Compress PDF if too large
- **Compatibility**: Test PDF on target systems

**Data Format Issues:**

- **Encoding problems**: Use UTF-8 encoding for text data
- **Type preservation**: Ensure data types are preserved in export
- **Precision loss**: Check numerical precision in exported data
- **Compatibility**: Test exported files with target applications

Debug Tools
~~~~~~~~~~~

.. code-block:: python

   def debug_export_issue(results, export_format, error):
       """Debug common export issues."""
       debugger = ExportDebugger()

       # Analyze export error
       analysis = debugger.analyze_error(error, export_format)

       # Check data compatibility
       compatibility = debugger.check_data_compatibility(
           results, export_format
       )

       # Generate debug report
       report = debugger.generate_debug_report(
           analysis, compatibility, export_format
       )

       return report

References
----------

**Export Standards:**

- **JSON Schema**: JSON data validation standard
- **CSV RFC 4180**: CSV file format specification
- **LaTeX**: LaTeX document preparation system
- **PDF Reference**: PDF file format specification

**Data Sharing:**

- **DataCite**: DOI registration for research data
- **Zenodo**: Research data repository
- **Figshare**: Academic research sharing platform
- **Dryad**: Data repository for life sciences

**Archival Standards:**

- **OAIS**: Reference model for archival systems
- **BagIt**: Hierarchical file packaging format
- **PREMIS**: Preservation metadata standard
- **METS**: Metadata encoding standard
