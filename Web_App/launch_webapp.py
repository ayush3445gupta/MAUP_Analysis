"""
Launch Script for MGWR/MHR Live Demo Web App
============================================

Simple launcher script for the interactive web application.

Usage:
    python launch_webapp.py

Author: MAUP Analysis Framework
Date: 2024
"""

import subprocess
import sys
import os
from pathlib import Path

def check_requirements():
    """Check if required packages are installed"""
    required_packages = ['streamlit', 'plotly', 'pandas', 'numpy']
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print(f"❌ Missing required packages: {', '.join(missing_packages)}")
        print("📦 Installing missing packages...")
        
        try:
            subprocess.check_call([sys.executable, '-m', 'pip', 'install'] + missing_packages)
            print("✅ All packages installed successfully!")
        except subprocess.CalledProcessError:
            print("❌ Failed to install packages. Please install manually:")
            print(f"pip install {' '.join(missing_packages)}")
            return False
    
    return True

def check_data_files():
    """Check if required data files exist"""
    required_files = [
        'outputs/decision_scores.csv',
        'outputs/MGWR_Analysis_Summary.md'
    ]
    
    missing_files = []
    for file_path in required_files:
        if not Path(file_path).exists():
            missing_files.append(file_path)
    
    if missing_files:
        print(f"❌ Missing required data files: {', '.join(missing_files)}")
        print("🔧 Please run the MGWR analysis first:")
        print("   python run_simplified_mgwr_analysis.py")
        return False
    
    return True

def launch_app():
    """Launch the Streamlit web app"""
    print("🚀 Launching MGWR/MHR Live Demo Web App...")
    print("📱 The app will open in your default web browser")
    print("🌐 If it doesn't open automatically, go to: http://localhost:8501")
    print("⏹️  Press Ctrl+C to stop the app")
    print("-" * 50)
    
    try:
        subprocess.run([
            sys.executable, '-m', 'streamlit', 'run', 
            'mgwr_mhr_live_demo.py',
            '--server.port', '8501',
            '--server.headless', 'false',
            '--browser.gatherUsageStats', 'false'
        ])
    except KeyboardInterrupt:
        print("\n👋 Web app stopped. Thank you for using the MGWR/MHR Live Demo!")
    except Exception as e:
        print(f"❌ Error launching app: {e}")

def main():
    """Main launcher function"""
    print("🌐 MGWR/MHR Live Demo Web App Launcher")
    print("=" * 40)
    
    # Check requirements
    if not check_requirements():
        return
    
    # Check data files
    if not check_data_files():
        return
    
    print("✅ All requirements satisfied!")
    print()
    
    # Launch the app
    launch_app()

if __name__ == "__main__":
    main()
