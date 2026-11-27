# 🔍 VHS Capture - Dependency Verification Script
# Run this to check if all components are properly installed

import sys
import importlib
import subprocess
from pathlib import Path

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

def check_dependency(name, import_path=None, message=""):
    """Check if a Python dependency is installed."""
    try:
        if import_path:
            importlib.import_module(import_path)
        else:
            # Try common import names
            importlib.import_module(name)
        print(f"✅ {name}")
        return True
    except Exception as e:
        print(f"❌ {name} - {message or str(e)}")
        return False

def check_external_tool(name, cmd="--version"):
    """Check if an external tool (ffmpeg) is installed."""
    try:
        subprocess.run([name, cmd], capture_output=True, timeout=5, check=True)
        print(f"✅ {name} found")
        return True
    except Exception:
        print(f"❌ {name} not found or not in PATH")
        return False

def check_file(path):
    """Check if a file exists."""
    if Path(path).exists():
        print(f"✅ {path}")
        return True
    else:
        print(f"❌ {path} not found")
        return False

def main():
    print("=" * 60)
    print("VHS Capture - Dependency Verification")
    print("=" * 60)
    print()

    all_ok = True

    print("📦 Python Dependencies:")
    all_ok &= check_dependency("PyQt6", "PyQt6.QtWidgets")
    all_ok &= check_dependency("opencv-python", "cv2")
    all_ok &= check_dependency("numpy", "numpy")
    all_ok &= check_dependency("sounddevice", "sounddevice", "(optional - audio meter)")
    all_ok &= check_dependency("imageio-ffmpeg", "imageio_ffmpeg")

    print()
    print("🦀 Rust Extension:")
    try:
        importlib.import_module("vhs_core")
        print("✅ vhs_core imported successfully")
    except Exception:
        print("⚠️  vhs_core extension not found")
        print("   Run: ./build_windows.bat (Windows) or cargo build --release")
        all_ok = False

    print()
    print("🎯 Files & Configuration:")
    all_ok &= check_file("vhs_capture.py")
    all_ok &= check_file("vhs_capture.ico")
    all_ok &= check_file("requirements.txt")
    all_ok &= check_file("SETUP.md")
    all_ok &= check_file("VHS Capture.spec")

    print()
    print("🔧 Build Dependencies:")
    all_ok &= check_dependency("maturin", "maturin")
    all_ok &= check_dependency("pyinstaller", "PyInstaller")
    all_ok &= check_dependency("setuptools", "setuptools")
    all_ok &= check_dependency("wheel", "wheel")

    print()
    print("🛠️  Development Dependencies (Optional):")
    check_dependency("mypy", "mypy", "(optional - type checking)")
    check_dependency("ruff", "ruff", "(optional - linting)")
    check_dependency("pytest", "pytest", "(optional - unit tests)")

    print()
    print("💾 System Tools:")
    # Check for FFmpeg (PATH, local bundled, WinGet, or imageio-ffmpeg)
    ff_path = None
    try:
        from vhs_lib.ffmpeg import _system_ffmpeg, _find_ffmpeg
        ff_path = _system_ffmpeg() or _find_ffmpeg()
    except Exception:
        pass

    if ff_path and Path(ff_path).exists():
        print(f"✅ FFmpeg found: {ff_path}")
    elif check_external_tool("ffmpeg", "-version"):
        pass
    else:
        print("   ⚠️  System FFmpeg not required (uses bundled imageio-ffmpeg)")
        print("   For GPU encoding: run 'winget install ffmpeg' (Windows)")

    print()
    print("🐍 Python Environment:")
    print(f"   Python: {sys.version}")
    print(f"   Platform: {sys.platform}")

    print()
    print("=" * 60)
    if all_ok:
        print("🎉 All required components OK! App should run.")
    else:
        print("⚠️  Some components missing. See suggestions above.")
    print("=" * 60)

    return all_ok

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
