#!/usr/bin/env python3
"""
Script to install dependencies for the heart sound analysis project
"""
import subprocess
import sys

def install_package(package_name):
    """Install a single package"""
    try:
        print(f"Installing {package_name}...")
        result = subprocess.run([sys.executable, '-m', 'pip', 'install', package_name],
                              capture_output=True, text=True, timeout=60)
        if result.returncode == 0:
            print(f"✓ {package_name} installed successfully")
            return True
        else:
            print(f"✗ Failed to install {package_name}")
            print(f"Error: {result.stderr}")
            return False
    except Exception as e:
        print(f"✗ Error installing {package_name}: {e}")
        return False

def main():
    packages = [
        'numpy',
        'scipy',
        'librosa',
        'scikit-learn',
        'matplotlib',
        'PyQt5',
        'joblib',
        'pandas'
    ]

    print("Installing dependencies for Heart Sound Analysis...")
    print("=" * 50)

    success_count = 0
    for package in packages:
        if install_package(package):
            success_count += 1

    print("=" * 50)
    print(f"Installed {success_count}/{len(packages)} packages successfully")

    if success_count == len(packages):
        print("✓ All dependencies installed!")
    else:
        print("✗ Some packages failed to install")

if __name__ == '__main__':
    main()