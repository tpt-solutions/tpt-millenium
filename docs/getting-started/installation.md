# Installation Guide

## 🚀 Quick Installation

### Option 1: Pre-built Executables (Recommended)

1. **Download** the latest release for your platform from [GitHub Releases](https://github.com/tpt-millennium/tpt-millennium/releases):
   - **Windows**: `tpt-millennium-windows.zip`
   - **macOS**: `tpt-millennium-macos.zip`
   - **Linux**: `tpt-millennium-linux.zip`

2. **Extract** the downloaded ZIP file to your desired location

3. **Run** the executable:
   ```bash
   # Windows
   tpt_millennium.exe

   # macOS/Linux
   ./tpt_millennium
   ```

### Option 2: From Source Code

#### Prerequisites
- Python 3.8 or higher
- pip package manager
- Git (optional, for cloning)

#### Installation Steps

1. **Clone or download** the repository:
   ```bash
   git clone https://github.com/tpt-millennium/tpt-millennium.git
   cd tpt-millennium
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   python main.py
   ```

## 📋 System Requirements

### Minimum Requirements
- **Operating System**: Windows 10, macOS 10.15, or Ubuntu 18.04+
- **Python**: 3.8+ (if running from source)
- **RAM**: 2GB
- **Storage**: 500MB free space
- **Display**: 1024x768 resolution

### Recommended Requirements
- **Operating System**: Windows 11, macOS 12+, or Ubuntu 20.04+
- **Python**: 3.11+ (if running from source)
- **RAM**: 4GB or more
- **Storage**: 2GB free space
- **Display**: 1280x720 resolution or higher

## 🔧 Dependencies

### Core Dependencies
- **PyQt6**: GUI framework
- **numpy**: Numerical computations
- **scipy**: Scientific computing
- **matplotlib**: Plotting (optional)
- **sympy**: Symbolic mathematics
- **mpmath**: High-precision arithmetic
- **pandas**: Data manipulation
- **reportlab**: PDF generation

### Optional Dependencies
- **pytest**: Testing framework
- **black**: Code formatting
- **flake8**: Linting
- **mypy**: Type checking

## 🐧 Platform-Specific Instructions

### Windows

#### Using Pre-built Executable
1. Download `tpt-millennium-windows.zip`
2. Extract to a folder (e.g., `C:\Program Files\TPT Millennium`)
3. Run `tpt_millennium.exe`

#### From Source
```powershell
# Install Python 3.8+ from python.org
# Open PowerShell and run:
pip install -r requirements.txt
python main.py
```

### macOS

#### Using Pre-built Executable
1. Download `tpt-millennium-macos.zip`
2. Extract to Applications folder or desired location
3. Run `./tpt_millennium`

#### From Source
```bash
# Install Python 3.8+ (use Homebrew or python.org installer)
brew install python  # or download from python.org

pip install -r requirements.txt
python main.py
```

### Linux (Ubuntu/Debian)

#### Using Pre-built Executable
1. Download `tpt-millennium-linux.zip`
2. Extract to home directory or `/opt`
3. Make executable: `chmod +x tpt_millennium`
4. Run: `./tpt_millennium`

#### From Source
```bash
# Install system dependencies
sudo apt update
sudo apt install python3 python3-pip python3-dev

# Install Python dependencies
pip install -r requirements.txt
python main.py
```

## 🐳 Docker Installation (Advanced)

For development or isolated environments:

```bash
# Build Docker image
docker build -t tpt-millennium .

# Run container
docker run -it --rm \
  -v $(pwd)/exports:/app/exports \
  -v $(pwd)/logs:/app/logs \
  tpt-millennium
```

## 🔍 Troubleshooting

### Common Issues

#### "Python not found" or "pip not found"
- Ensure Python 3.8+ is installed and in your PATH
- On Windows, check "Add Python to PATH" during installation
- On macOS/Linux, Python is usually pre-installed

#### Import errors
```bash
# Upgrade pip
pip install --upgrade pip

# Install in user space (if permission issues)
pip install --user -r requirements.txt
```

#### GUI doesn't start
- Ensure you have a display server (X11 on Linux, Quartz on macOS)
- For SSH connections, enable X11 forwarding
- Check that PyQt6 installed correctly

#### Performance issues
- Close other applications to free up RAM
- Reduce precision settings in computationally intensive problems
- Consider using pre-built executables instead of source

### Getting Help

- **Documentation**: Check the [User Manual](../../USER_MANUAL.md)
- **Issues**: Report bugs on [GitHub Issues](https://github.com/tpt-millennium/tpt-millennium/issues)
- **Discussions**: Ask questions on [GitHub Discussions](https://github.com/tpt-millennium/tpt-millennium/discussions)

## ✅ Verification

After installation, verify everything works:

1. **Run the application**
2. **Check the interface loads correctly**
3. **Try a simple computation** (e.g., small Waring's problem test)
4. **Export a result** to verify the export system works

## 🎯 Next Steps

Once installed:
- Read the [Quick Start Guide](quick-start.md)
- Explore the [Interface Overview](../user-guide/interface.md)
- Try the [Mathematical Problems Guide](../user-guide/problems.md)

Happy computing! 🧮
