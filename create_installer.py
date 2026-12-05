#!/usr/bin/env python3
"""
Deployment Script for TPT Millennium
Creates executable packages for Windows, macOS, and Linux distribution.
"""

import os
import shutil
import subprocess
import sys
from pathlib import Path


def create_windows_executable():
    """Create Windows executable using PyInstaller."""
    print("🏗️ Creating Windows Executable...")

    try:
        # Install PyInstaller if not present
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])

        # Create executable
        cmd = [
            sys.executable,
            "-m",
            "PyInstaller",
            "--onefile",  # Single executable file
            "--windowed",  # No console window
            "--name",
            "TPT_Millennium",
            "--icon",
            "icon.ico",  # Would need an icon file
            "main.py",
        ]

        subprocess.check_call(cmd)

        # Move executable to dist directory
        exe_path = Path("dist/TPT_Millennium.exe")
        if exe_path.exists():
            installer_dir = Path("installers/windows")
            installer_dir.mkdir(parents=True, exist_ok=True)
            shutil.move(str(exe_path), str(installer_dir / "TPT_Millennium.exe"))
            print(
                "✅ Windows executable created: installers/windows/TPT_Millennium.exe"
            )
            return True
        else:
            print("❌ Executable not found after build")
            return False

    except subprocess.CalledProcessError as e:
        print(f"❌ Windows executable creation failed: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False


def create_macos_app():
    """Create macOS application bundle."""
    print("🍎 Creating macOS Application Bundle...")

    try:
        # Install PyInstaller if not present
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])

        # Create app bundle
        cmd = [
            sys.executable,
            "-m",
            "PyInstaller",
            "--onefile",
            "--windowed",
            "--name",
            "TPT Millennium",
            "--osx-bundle-identifier",
            "com.tpt.millennium",
            "main.py",
        ]

        subprocess.check_call(cmd)

        # Move app bundle
        app_path = Path("dist/TPT Millennium.app")
        if app_path.exists():
            installer_dir = Path("installers/macos")
            installer_dir.mkdir(parents=True, exist_ok=True)
            shutil.move(str(app_path), str(installer_dir / "TPT Millennium.app"))
            print("✅ macOS app created: installers/macos/TPT Millennium.app")
            return True
        else:
            print("❌ App bundle not found after build")
            return False

    except subprocess.CalledProcessError as e:
        print(f"❌ macOS app creation failed: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False


def create_linux_appimage():
    """Create Linux AppImage."""
    print("🐧 Creating Linux AppImage...")

    try:
        # For Linux, we'll create a more portable solution
        # Install appimage-builder or use a simpler approach

        # Create a portable directory structure
        app_dir = Path("TPT_Millennium.AppDir")
        if app_dir.exists():
            shutil.rmtree(app_dir)
        app_dir.mkdir()

        # Copy application files
        shutil.copytree(
            ".",
            app_dir / "usr/share/tpt-millennium",
            ignore=shutil.ignore_patterns(
                "*.pyc",
                "__pycache__",
                ".git*",
                "*.log",
                "dist",
                "build",
                "*.spec",
                "installers",
            ),
        )

        # Create AppRun script
        apprun_script = """#!/bin/bash
HERE="$(dirname "$(readlink -f "${0}")")"
export PYTHONPATH="${HERE}/usr/share/tpt-millennium:$PYTHONPATH"
exec python3 "${HERE}/usr/share/tpt-millennium/main.py" "$@"
"""

        with open(app_dir / "AppRun", "w") as f:
            f.write(apprun_script)

        # Make executable
        os.chmod(app_dir / "AppRun", 0o755)

        # Create desktop file
        desktop_file = """[Desktop Entry]
Name=TPT Millennium
Exec=AppRun
Icon=tpt-millennium
Type=Application
Categories=Science;Math;
"""

        with open(app_dir / "TPT_Millennium.desktop", "w") as f:
            f.write(desktop_file)

        # Move to installers directory
        installer_dir = Path("installers/linux")
        installer_dir.mkdir(parents=True, exist_ok=True)

        final_app_dir = installer_dir / "TPT_Millennium.AppDir"
        if final_app_dir.exists():
            shutil.rmtree(final_app_dir)
        shutil.move(str(app_dir), str(final_app_dir))

        print("✅ Linux AppDir created: installers/linux/TPT_Millennium.AppDir")
        print("   Note: To create AppImage, use appimage-builder or similar tool")
        return True

    except Exception as e:
        print(f"❌ Linux AppDir creation failed: {e}")
        return False


def create_portable_package():
    """Create a portable ZIP package for all platforms."""
    print("📦 Creating Portable ZIP Package...")

    try:
        import zipfile

        # Create portable directory
        portable_dir = Path("tpt_millennium_portable")
        if portable_dir.exists():
            shutil.rmtree(portable_dir)
        portable_dir.mkdir()

        # Copy essential files
        essential_files = [
            "main.py",
            "requirements.txt",
            "README.md",
            "USER_MANUAL.md",
            "test_app.py",
            "benchmark.py",
        ]

        for file in essential_files:
            if Path(file).exists():
                shutil.copy2(file, portable_dir)

        # Copy directories
        dirs_to_copy = ["gui", "problems", "utils"]
        for dir_name in dirs_to_copy:
            if Path(dir_name).exists():
                shutil.copytree(
                    dir_name,
                    portable_dir / dir_name,
                    ignore=shutil.ignore_patterns("*.pyc", "__pycache__"),
                )

        # Create run script
        run_script = """#!/bin/bash
# TPT Millennium Portable Launcher
echo "TPT Millennium - Portable Version"
echo "=================================="
echo "Checking Python installation..."

if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is required but not found."
    echo "Please install Python 3.8 or higher."
    read -p "Press Enter to exit..."
    exit 1
fi

echo "Installing dependencies..."
python3 -m pip install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "Starting TPT Millennium..."
    python3 main.py
else
    echo "Failed to install dependencies."
    read -p "Press Enter to exit..."
    exit 1
fi
"""

        with open(portable_dir / "run.sh", "w") as f:
            f.write(run_script)

        os.chmod(portable_dir / "run.sh", 0o755)

        # Create Windows batch file
        batch_script = """@echo off
echo TPT Millennium - Portable Version
echo ==================================
echo Checking Python installation...

python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is required but not found.
    echo Please install Python 3.8 or higher from https://python.org
    pause
    exit /b 1
)

echo Installing dependencies...
python -m pip install -r requirements.txt

if %errorlevel% equ 0 (
    echo Starting TPT Millennium...
    python main.py
) else (
    echo Failed to install dependencies.
    pause
    exit /b 1
)
"""

        with open(portable_dir / "run.bat", "w") as f:
            f.write(batch_script)

        # Create ZIP file
        installer_dir = Path("installers")
        installer_dir.mkdir(exist_ok=True)

        zip_path = installer_dir / "tpt_millennium_portable.zip"
        with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zipf:
            for file_path in portable_dir.rglob("*"):
                if file_path.is_file():
                    zipf.write(file_path, file_path.relative_to(portable_dir.parent))

        # Clean up
        shutil.rmtree(portable_dir)

        print("✅ Portable ZIP created: installers/tpt_millennium_portable.zip")
        print("   Contains run.sh (Linux/Mac) and run.bat (Windows)")
        return True

    except Exception as e:
        print(f"❌ Portable package creation failed: {e}")
        return False


def create_installer_package():
    """Create installer packages for all supported platforms."""
    print("🚀 TPT Millennium Deployment Package Creator")
    print("=" * 60)

    # Create installers directory
    installer_dir = Path("installers")
    installer_dir.mkdir(exist_ok=True)

    success_count = 0
    total_platforms = 4  # Windows, macOS, Linux, Portable

    # Detect platform
    import platform

    system = platform.system().lower()

    print(f"Detected platform: {system}")
    print("Creating deployment packages...")
    print()

    # Create portable package (works on all platforms)
    if create_portable_package():
        success_count += 1

    # Platform-specific packages
    if system == "windows":
        if create_windows_executable():
            success_count += 1
    elif system == "darwin":  # macOS
        if create_macos_app():
            success_count += 1
    elif system == "linux":
        if create_linux_appimage():
            success_count += 1

    print()
    print("=" * 60)
    print("📦 DEPLOYMENT SUMMARY")
    print("=" * 60)
    print(f"Platform: {system}")
    print(f"Packages created: {success_count}/{total_platforms}")
    print()
    print("Created packages:")
    print("  📁 installers/")
    if Path("installers/tpt_millennium_portable.zip").exists():
        print("    ├── tpt_millennium_portable.zip (Universal)")
    if Path("installers/windows/TPT_Millennium.exe").exists():
        print("    ├── windows/TPT_Millennium.exe")
    if Path("installers/macos/TPT Millennium.app").exists():
        print("    ├── macos/TPT Millennium.app")
    if Path("installers/linux/TPT_Millennium.AppDir").exists():
        print("    └── linux/TPT_Millennium.AppDir")

    print()
    print("🎯 Deployment Instructions:")
    print("1. Test the portable version on your system first")
    print("2. Use platform-specific packages for distribution")
    print("3. Include README.md and USER_MANUAL.md with distributions")
    print("4. Verify all dependencies are included")

    return success_count > 0


if __name__ == "__main__":
    print("Starting TPT Millennium Deployment Package Creation...")

    success = create_installer_package()

    if success:
        print("\n✅ Deployment packages created successfully!")
        print("Ready for distribution and testing.")
    else:
        print("\n❌ Deployment package creation failed.")
        sys.exit(1)
