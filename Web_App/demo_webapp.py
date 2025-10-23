"""
MGWR/MHR Live Demo - Quick Start Guide
======================================

This script provides a quick demonstration of the web app features
and shows how to launch it for presentations.

Author: MAUP Analysis Framework
Date: 2024
"""

import subprocess
import webbrowser
import time
import sys
from pathlib import Path

def print_banner():
    """Print welcome banner"""
    print("🌐" + "="*50)
    print("   MGWR/MHR Live Demo Web App")
    print("   Interactive Spatial Modeling Demo")
    print("="*52)
    print()

def check_prerequisites():
    """Check if everything is ready"""
    print("🔍 Checking prerequisites...")
    
    # Check data files
    required_files = [
        'outputs/decision_scores.csv',
        'outputs/MGWR_Analysis_Summary.md'
    ]
    
    missing_files = []
    for file_path in required_files:
        if not Path(file_path).exists():
            missing_files.append(file_path)
    
    if missing_files:
        print(f"❌ Missing files: {missing_files}")
        return False
    
    # Check dependencies
    try:
        import streamlit
        import plotly
        import pandas
        import numpy
        print("✅ All dependencies available")
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("💡 Run: pip install streamlit plotly pandas numpy")
        return False

def show_features():
    """Show web app features"""
    print("🎛️ Web App Features:")
    print("   • Interactive feature sliders (5 spatial features)")
    print("   • Real-time MGWR vs MHR model comparison")
    print("   • Live grid size recommendations (250m-1000m)")
    print("   • Interactive visualizations with Plotly")
    print("   • Decision score rankings")
    print("   • Feature importance analysis")
    print("   • MAUP insights and explanations")
    print()

def launch_demo():
    """Launch the web app"""
    print("🚀 Launching web app...")
    print("📱 The app will open in your browser at: http://localhost:8501")
    print("⏹️  Press Ctrl+C to stop the demo")
    print("-" * 50)
    
    try:
        # Launch Streamlit
        subprocess.run([
            sys.executable, '-m', 'streamlit', 'run', 
            'mgwr_mhr_live_demo.py',
            '--server.port', '8501',
            '--server.headless', 'false',
            '--browser.gatherUsageStats', 'false'
        ])
    except KeyboardInterrupt:
        print("\n👋 Demo stopped. Thank you!")
    except Exception as e:
        print(f"❌ Error: {e}")

def show_usage_tips():
    """Show usage tips for presentations"""
    print("💡 Presentation Tips:")
    print("   • Use the sidebar sliders to adjust features live")
    print("   • Show how different feature combinations affect results")
    print("   • Highlight the optimal 1000m grid recommendation")
    print("   • Compare MGWR vs MHR performance visually")
    print("   • Explain MAUP concepts using the interactive charts")
    print("   • Use full-screen mode for better visibility")
    print()

def main():
    """Main demo function"""
    print_banner()
    
    if not check_prerequisites():
        print("❌ Prerequisites not met. Please fix the issues above.")
        return
    
    print("✅ All prerequisites satisfied!")
    print()
    
    show_features()
    show_usage_tips()
    
    # Ask user if they want to launch
    response = input("🚀 Ready to launch the web app? (y/n): ").lower().strip()
    
    if response in ['y', 'yes', '']:
        launch_demo()
    else:
        print("👋 Demo cancelled. Run this script again when ready!")

if __name__ == "__main__":
    main()
