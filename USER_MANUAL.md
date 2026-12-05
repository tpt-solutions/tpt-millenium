# TPT Millennium - User Manual

## Table of Contents
1. [Introduction](#introduction)
2. [Installation](#installation)
3. [Getting Started](#getting-started)
4. [User Interface Overview](#user-interface-overview)
5. [Problem-Specific Guides](#problem-specific-guides)
   - [Riemann Hypothesis](#riemann-hypothesis)
   - [Birch-Swinnerton-Dyer Conjecture](#birch-swinnerton-dyer-conjecture)
   - [Waring's Problem](#warings-problem)
6. [Exporting Results](#exporting-results)
7. [Troubleshooting](#troubleshooting)
8. [Technical Details](#technical-details)
9. [Contributing to Mathematics](#contributing-to-mathematics)

## Introduction

**TPT Millennium** is a desktop application designed to enable researchers, students, and enthusiasts to contribute to solving some of the most important unsolved problems in mathematics using computational methods on desktop computers.

### What You Can Do
- **Verify mathematical conjectures** through computational experiments
- **Extend known results** by testing larger parameter ranges
- **Generate publication-ready results** in academic formats
- **Contribute to ongoing research** in number theory and analysis

### Target Audience
- Mathematics researchers and professors
- Graduate students in pure mathematics
- Computer science students interested in mathematical computing
- Amateur mathematicians and enthusiasts
- Anyone interested in contributing to mathematical research

## Installation

### Prerequisites
- **Operating System**: Windows 10/11, macOS 10.14+, or Linux
- **Python**: Version 3.8 or higher
- **RAM**: Minimum 4GB, recommended 8GB+
- **Storage**: 500MB free space

### Step-by-Step Installation

1. **Download the Source Code**
   ```bash
   git clone https://github.com/tpt-solutions/tpt-millenium.git
   cd tpt-millennium
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Verify Installation**
   ```bash
   python test_app.py
   ```
   You should see "✓ All tests passed!" if everything is working correctly.

4. **Launch the Application**
   ```bash
   python main.py
   ```

### Troubleshooting Installation
- **Import Errors**: Ensure all dependencies are installed with `pip install -r requirements.txt`
- **Python Version**: Use Python 3.8+ (check with `python --version`)
- **Permission Issues**: On Linux/Mac, you may need to use `pip3` instead of `pip`

## Getting Started

### First Launch
1. Start the application with `python main.py`
2. You'll see the main window with three tabs for different mathematical problems
3. The interface is divided into:
   - **Left Panel**: Problem selection and parameter configuration
   - **Right Panel**: Results display and controls

### Basic Workflow
1. **Select a Problem**: Click on one of the tabs (Riemann Hypothesis, BSD Conjecture, Waring's Problem)
2. **Configure Parameters**: Adjust the input fields according to your research goals
3. **Start Computation**: Click the "Start Computation" button
4. **Monitor Progress**: Watch the progress bar and status updates
5. **Review Results**: Examine the computational results in the text area
6. **Export Results**: Save your findings in academic formats

### Safety First
- **Start Small**: Begin with small parameter values to understand computation times
- **Monitor Resources**: Large computations may take hours or days
- **Save Regularly**: Export important results as you work
- **Backup Data**: Keep copies of valuable computational results

## User Interface Overview

### Main Window Layout

```
┌─────────────────────────────────────────────────────────┐
│ File  Help                                              │  ← Menu Bar
├─────────────────┬───────────────────────────────────────┤
│ Riemann         │ Computational Results                │
│ Hypothesis      │                                       │
│                 │ Progress: ████████░░░░ 65%           │
│ [Parameters]    │                                       │
│ Start Height:   │ [Results Text Area]                  │
│ [     ]         │                                       │
│                 │ Start Computation  Stop  Export      │
│ Number of Zeros:│                                       │
│ [     ]         │ Ready                                 │
│                 │                                       │
│ Precision:      │                                       │
│ [     ]         │                                       │
└─────────────────┴───────────────────────────────────────┘
  ↑ Problem Tabs     ↑ Results Panel & Controls
```

### Key Components

#### Menu Bar
- **File → Export Results**: Save current computation results
- **File → Exit**: Close the application
- **Help → About**: View application information

#### Problem Tabs
- **Riemann Hypothesis**: Verify zeros on the critical line
- **Birch-Swinnerton-Dyer**: Test the BSD conjecture
- **Waring's Problem**: Compute g(k) bounds

#### Parameter Controls
- **Input Fields**: Text boxes and spin boxes for computation parameters
- **Tooltips**: Hover over labels and controls for help (💡)
- **Validation**: Automatic checking of input values

#### Results Panel
- **Progress Bar**: Visual indication of computation progress
- **Results Display**: Text area showing computational output
- **Control Buttons**: Start, Stop, and Export functions
- **Status Bar**: Current application status

## Problem-Specific Guides

### Riemann Hypothesis

**Goal**: Numerically verify that non-trivial zeros of the Riemann zeta function lie on the critical line Re(s) = 1/2.

#### Parameters
- **Start Height (t)**: Imaginary part where to begin verification
  - Default: 1,000,000,000 (1e9)
  - Range: 0 to 1e15
  - Current record: ~1e13 zeros verified

- **Number of Zeros**: How many consecutive zeros to check
  - Default: 100
  - Range: 1-10,000
  - Higher values = longer computation time

- **Precision**: Decimal digits for zeta function calculations
  - Default: 50
  - Range: 10-100
  - Higher precision = slower but more accurate

#### Example Usage
1. Set Start Height to 1000000000 (1 billion)
2. Set Number of Zeros to 50
3. Set Precision to 30
4. Click "Start Computation"
5. Wait for verification to complete
6. Export results for publication

#### Expected Results
```
Starting Riemann hypothesis verification
Height range: 1000000000 to 1000000050
Precision: 30 decimal digits

Zero 1: t ≈ 1000000000.123456, |ζ(1/2+1000000000.123456i)| = 2.45e-15
Zero 2: t ≈ 1000000050.789012, |ζ(1/2+1000000050.789012i)| = 1.89e-14

Verification complete!
Verified zeros: 50/50
Computation time: 45.23 seconds
```

### Birch-Swinnerton-Dyer Conjecture

**Goal**: Test whether L(E,1) = 0 if and only if the elliptic curve E has positive rank.

#### Parameters
- **Curve Type**: Family of elliptic curves to analyze
  - **General**: Mixed ranks (recommended for research)
  - **Rank 0**: Curves with no rational points
  - **Rank 1**: Curves with exactly one rational point

- **Start Conductor**: Smallest conductor N to begin analysis
  - Default: 11
  - Range: 1-1,000,000
  - Must be positive integer

- **Number of Curves**: How many consecutive conductors to test
  - Default: 50
  - Range: 1-1,000
  - Higher values provide better statistical significance

#### Example Usage
1. Select "General" curve type
2. Set Start Conductor to 11
3. Set Number of Curves to 25
4. Click "Start Computation"
5. Review BSD conformity results
6. Export for mathematical analysis

#### Expected Results
```
Starting BSD Conjecture Analysis
Curve type: General
Starting conductor: 11
Number of curves: 25

Curve 11: L(E,1) = 0.034567, Analytic rank = 0, BSD: ✓
Curve 12: L(E,1) = 0.000000, Analytic rank = 1, BSD: ✓
Curve 13: L(E,1) = 0.089012, Analytic rank = 0, BSD: ✓

BSD Analysis complete!
Curves where BSD holds: 25/25
Computation time: 12.45 seconds
```

### Waring's Problem

**Goal**: Find the smallest number g(k) such that every positive integer is the sum of at most g(k) k-th powers.

#### Parameters
- **Power k**: The exponent for the powers
  - Default: 2 (squares)
  - Range: 2-20
  - k=2: squares, k=3: cubes, k=4: fourth powers, etc.

- **Test up to n**: Largest number to test for representations
  - Default: 100
  - Range: 10-10,000
  - Higher values give better bounds but take longer

- **Show known bounds**: Display established mathematical bounds from literature
  - Default: Checked
  - Shows bounds like g(2)=4, g(3)=9, etc.

#### Example Usage
1. Set Power k to 2 (for squares)
2. Set Test up to n to 50
3. Check "Show known bounds"
4. Click "Start Computation"
5. Examine the computed g(2) bound
6. Review example representations

#### Expected Results
```
Starting Waring's Problem Analysis
Power k = 2
Testing up to n = 50

Known bounds for g(2): 4 (Lagrange's four-square theorem)

Computed g(2) ≤ 4 for n ≤ 50
Computation time: 0.23 seconds

Example representations:
1 = 1^2
2 = 1^2 + 1^2
3 = 1^2 + 1^2 + 1^2
4 = 2^2
5 = 1^2 + 2^2
```

## Exporting Results

### Export Formats

TPT Millennium supports four export formats, all generated simultaneously:

#### 1. JSON Format (`results.json`)
- **Purpose**: Programmatic analysis and data processing
- **Contents**: Structured data with metadata, parameters, and results
- **Usage**: Import into Python, R, or other analysis tools

#### 2. CSV Format (`results.csv`)
- **Purpose**: Spreadsheet analysis and data visualization
- **Contents**: Tabular data suitable for Excel, Google Sheets, etc.
- **Usage**: Statistical analysis and plotting

#### 3. PDF Format (`results.pdf`)
- **Purpose**: Professional reports and documentation
- **Contents**: Formatted report with tables, headers, and metadata
- **Usage**: Direct submission to journals or sharing with colleagues

#### 4. LaTeX Format (`results.tex`)
- **Purpose**: Academic paper integration
- **Contents**: LaTeX source code ready for compilation
- **Usage**: Include in research papers and theses

### Export Process

1. **Complete a Computation**: Run any of the three problems to generate results
2. **Click "Export Results"**: Located in the main control panel or File menu
3. **Automatic Generation**: All four formats are created simultaneously
4. **File Location**: Check the `exports/` directory for timestamped files
5. **File Naming**: `ProblemName_Timestamp.format`

### Export Contents

Each export includes:
- **Metadata**: Generation timestamp, software version, problem type
- **Parameters**: All input values used for the computation
- **Results**: Complete computational output
- **Verification**: Data integrity and reproducibility information

## Troubleshooting

### Common Issues

#### Application Won't Start
**Problem**: `python main.py` fails with import errors
**Solution**:
1. Verify Python 3.8+ is installed: `python --version`
2. Install dependencies: `pip install -r requirements.txt`
3. Check for missing system libraries (especially on Linux)

#### Computations Are Slow
**Problem**: Large parameter values cause long computation times
**Solution**:
1. Start with smaller values to understand timing
2. Reduce precision for initial experiments
3. Use fewer test cases for parameter exploration
4. Consider batch processing for large parameter sweeps

#### Memory Errors
**Problem**: Application crashes with memory-related errors
**Solution**:
1. Reduce the number of items being computed simultaneously
2. Close other memory-intensive applications
3. Ensure adequate RAM (8GB+ recommended)
4. Use smaller parameter ranges

#### Export Fails
**Problem**: Export button doesn't work or files aren't created
**Solution**:
1. Ensure you have write permissions in the application directory
2. Check that a computation has been completed first
3. Verify the `exports/` directory exists
4. Look for error messages in the results panel

### Performance Tips

#### General Optimization
- **Start Small**: Use minimal parameter values for initial testing
- **Batch Processing**: Run multiple small computations rather than one large one
- **Resource Monitoring**: Keep an eye on CPU and memory usage
- **Regular Backups**: Export results frequently during long computations

#### Problem-Specific Tips

**Riemann Hypothesis**:
- Use precision 30-50 for most applications
- Start with 10-100 zeros for timing estimates
- Higher precision significantly increases computation time

**BSD Conjecture**:
- General curve type provides most research value
- Start with smaller conductor ranges (11-100)
- 50-100 curves provide good statistical sampling

**Waring's Problem**:
- k=2 (squares) is fastest to compute
- Test ranges of 50-200 provide good bounds
- Higher k values require more computation time

### Getting Help

1. **Check This Manual**: Review relevant sections for your specific issue
2. **Run Tests**: Use `python test_app.py` to verify installation
3. **Error Messages**: Pay attention to specific error messages in the results panel
4. **Community Support**: Check for updates and community forums (planned)

## Technical Details

### Where Files Are Saved

Results (`exports/`), saved sessions (`sessions/`), logs (`logs/`) and themes (`themes/`) are written to folders relative to the directory you start the application from. If you start it from a read-only folder, such as inside Program Files, saving will fail. Start the application from a folder you own. A per-user data folder is planned before the next release.

### Command-Line and Check Scripts

- `python -m tpt_millennium list|run|sweep|bundle|replay` runs problems without the window. Run `python -m tpt_millennium --help` for the options.
- `test_app.py` and `gui_test.py` are manual check scripts. They are not part of the automated test suite. Run them with `python test_app.py` or `python gui_test.py`.

### System Requirements
- **CPU**: Multi-core processor (4+ cores recommended)
- **RAM**: 8GB minimum, 16GB+ recommended for large computations
- **Storage**: 1GB free space for application and results
- **OS**: Windows 10+, macOS 10.14+, Ubuntu 18.04+

### Dependencies
- **PyQt6**: GUI framework
- **mpmath**: High-precision mathematical computations
- **NumPy**: Numerical computing
- **pandas**: Data manipulation
- **reportlab**: PDF generation
- **matplotlib**: Plotting (future use)

### Mathematical Libraries
- **mpmath**: Arbitrary-precision floating-point arithmetic
- **SymPy**: Symbolic mathematics (future extensions)
- **gmpy2** (optional): faster integer arithmetic for mpmath, if installed

### Computation Details

#### Riemann Hypothesis
- Evaluates the zeta function directly with `mpmath.zeta`
- Caches zeta evaluations within a run
- Adaptive precision based on requirements

#### BSD Conjecture
- Simplified L-function computations
- Modular form approximations
- Statistical analysis of rank predictions
- Conductor-based curve generation

#### Waring's Problem
- Dynamic programming for optimal representations
- Bounds computation using number theory results
- Example generation for verification
- Literature bounds integration

### Security Considerations
- **No Network Access**: All computations are local
- **Data Privacy**: No data collection or transmission
- **File Safety**: Exports contain only user-generated computational results
- **Resource Limits**: Built-in safeguards prevent system overload

## Contributing to Mathematics

### Research Opportunities

#### Riemann Hypothesis
- **Extend Verification Range**: Current record is ~10^13 zeros
- **High-Precision Verification**: Test zeros at extreme heights
- **Pattern Analysis**: Look for unexpected behaviors
- **Algorithm Improvements**: Develop faster verification methods

#### BSD Conjecture
- **Large-Scale Testing**: Verify conjecture for more curves
- **Rank Prediction**: Test computational rank formulas
- **Special Families**: Focus on curves with particular properties
- **Counterexample Search**: Look for violations of the conjecture

#### Waring's Problem
- **Sharper Bounds**: Improve g(k) estimates
- **Efficient Representations**: Find optimal decompositions
- **Special Cases**: Study behavior for specific number classes
- **Generalizations**: Extend to other number fields

### Academic Contribution Guidelines

1. **Document Methodology**: Clearly describe computational approach
2. **Provide Verification**: Include enough detail for result reproduction
3. **Cite Sources**: Reference mathematical literature and algorithms
4. **Share Data**: Make raw computational results available
5. **Peer Review**: Submit findings to appropriate mathematical forums

### Publication Preparation

When preparing results for publication:

1. **Use LaTeX Export**: Provides academic paper-ready formatting
2. **Include Parameters**: Document all computational settings
3. **Verify Correctness**: Cross-check results with known values
4. **Performance Metrics**: Report computation times and resources
5. **Statistical Analysis**: Provide confidence intervals where applicable

### Collaboration Opportunities

- **Research Groups**: Connect with universities working on these problems
- **Online Communities**: Participate in mathematical computing forums
- **Conference Presentations**: Share findings at number theory meetings
- **Open Source**: Contribute improvements back to the community

### Ethical Computing

- **Resource Awareness**: Be mindful of computational resource usage
- **Result Verification**: Ensure mathematical correctness
- **Credit Attribution**: Properly cite sources and collaborators
- **Open Sharing**: Make results available for community verification

---

**TPT Millennium User Manual**
Version 1.0.0
Last Updated: January 18, 2025

For technical support or feature requests, please refer to the project documentation and community resources.
