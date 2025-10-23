"""
GitHub Repository Setup Script
============================

This script will help you organize and upload your MAUP analysis
to GitHub with perfect structure and professional documentation.

Author: MAUP Analysis Framework
Date: 2024
"""

import os
import shutil
import subprocess
import sys
from pathlib import Path

def print_banner():
    """Print welcome banner"""
    print("🌐" + "="*60)
    print("   MAUP Analysis - GitHub Repository Setup")
    print("   MGWR vs MHR Spatial Modeling")
    print("="*62)
    print()

def create_directory_structure():
    """Create organized directory structure"""
    print("📁 Creating organized directory structure...")
    
    directories = [
        "Analysis_Scripts",
        "Web_App", 
        "Results_Data",
        "Results_Data/Grid_Data",
        "Results_Data/MGWR_Results", 
        "Results_Data/Visualizations",
        "Documentation",
        "Setup_Scripts"
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        print(f"   ✅ Created: {directory}")
    
    print()

def organize_files():
    """Organize files into proper directories"""
    print("📋 Organizing files into directories...")
    
    # Analysis Scripts
    analysis_files = [
        "run_simplified_mgwr_analysis.py",
        "create_mgwr_mhr_comparison.py"
    ]
    
    for file in analysis_files:
        if Path(file).exists():
            shutil.move(file, f"Analysis_Scripts/{file}")
            print(f"   ✅ Moved: {file} → Analysis_Scripts/")
    
    # Web App Files
    webapp_files = [
        "mgwr_mhr_live_demo.py",
        "launch_webapp.py", 
        "demo_webapp.py"
    ]
    
    for file in webapp_files:
        if Path(file).exists():
            shutil.move(file, f"Web_App/{file}")
            print(f"   ✅ Moved: {file} → Web_App/")
    
    # Documentation Files
    doc_files = [
        "README_webapp.md",
        "FEATURE_CLARIFICATION.md",
        "WEBAPP_COMPLETE_SUMMARY.md", 
        "MGWR_Analysis_Final_Summary.md",
        "GITHUB_REPOSITORY_GUIDE.md",
        "GITHUB_SETUP_HELP.md",
        "UPLOAD_INSTRUCTIONS.md"
    ]
    
    for file in doc_files:
        if Path(file).exists():
            shutil.move(file, f"Documentation/{file}")
            print(f"   ✅ Moved: {file} → Documentation/")
    
    # Setup Scripts
    setup_files = [
        "upload_to_github.bat",
        "upload_to_github.py"
    ]
    
    for file in setup_files:
        if Path(file).exists():
            shutil.move(file, f"Setup_Scripts/{file}")
            print(f"   ✅ Moved: {file} → Setup_Scripts/")
    
    print()

def organize_outputs():
    """Organize outputs directory"""
    print("📊 Organizing outputs directory...")
    
    if not Path("outputs").exists():
        print("   ❌ No outputs directory found!")
        return
    
    # Move grid data files
    grid_files = list(Path("outputs").glob("clean_grid_*.gpkg"))
    for file in grid_files:
        shutil.move(str(file), f"Results_Data/Grid_Data/{file.name}")
        print(f"   ✅ Moved: {file.name} → Results_Data/Grid_Data/")
    
    # Move MGWR results
    mgwr_files = list(Path("outputs").glob("mgwr_results_grid_*.gpkg"))
    for file in mgwr_files:
        shutil.move(str(file), f"Results_Data/MGWR_Results/{file.name}")
        print(f"   ✅ Moved: {file.name} → Results_Data/MGWR_Results/")
    
    # Move visualizations
    viz_files = list(Path("outputs").glob("*.png"))
    for file in viz_files:
        shutil.move(str(file), f"Results_Data/Visualizations/{file.name}")
        print(f"   ✅ Moved: {file.name} → Results_Data/Visualizations/")
    
    # Move remaining files to Results_Data
    remaining_files = [
        "decision_scores.csv",
        "MGWR_Analysis_Summary.md",
        "MGWR_vs_MHR_Comparison_Report.md", 
        "mixed_effects_summary.txt"
    ]
    
    for file in remaining_files:
        file_path = Path("outputs") / file
        if file_path.exists():
            shutil.move(str(file_path), f"Results_Data/{file}")
            print(f"   ✅ Moved: {file} → Results_Data/")
    
    # Remove empty outputs directory
    try:
        Path("outputs").rmdir()
        print("   ✅ Removed empty outputs directory")
    except:
        print("   ⚠️  Outputs directory not empty, keeping it")
    
    print()

def create_main_readme():
    """Create professional main README"""
    print("📄 Creating professional README.md...")
    
    readme_content = """# 🌐 MAUP Analysis: MGWR vs MHR Spatial Modeling

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)](https://streamlit.io)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

A comprehensive analysis of the **Modifiable Areal Unit Problem (MAUP)** using Multi-Scale Geographically Weighted Regression (MGWR) and Mixed-Effects Hierarchical Regression (MHR) approaches for Online Food Delivery Frequency (ODFD) analysis.

## 🎯 **Project Overview**

This project investigates how different spatial aggregation scales (250m, 500m, 750m, 1000m grids) affect model performance and spatial relationships in urban delivery systems. We compare two distinct modeling approaches:

- **🌐 MGWR/GWR**: Captures spatial heterogeneity with local coefficients
- **📊 MHR**: Handles hierarchical structure with global coefficients

## 🚀 **Quick Start**

### **1. Clone Repository**
```bash
git clone https://github.com/YOUR_USERNAME/maup-analysis-mgwr-mhr.git
cd maup-analysis-mgwr-mhr
```

### **2. Install Dependencies**
```bash
pip install -r requirements.txt
pip install -r requirements_webapp.txt
```

### **3. Run Analysis**
```bash
python Analysis_Scripts/run_simplified_mgwr_analysis.py
```

### **4. Launch Interactive Web App**
```bash
python Web_App/launch_webapp.py
```

## 📊 **Key Findings**

### **Optimal Grid Size: 1000m**
- **Decision Score**: 1.0911 (highest)
- **R²**: 0.9195 (excellent model fit)
- **CV RMSE**: 0.4008 (lowest prediction error)
- **Moran's I**: 0.0162 (lowest spatial autocorrelation)

### **Feature Importance Ranking**
1. **🚚 Delivery Points** (0.25) - Most important predictor
2. **🚶 Pedestrian Activity** (0.20) - Second most important
3. **💡 Night Light Intensity** (0.18) - Economic activity proxy
4. **🛣️ Road Density Type 1** (0.15) - Transportation infrastructure
5. **🛣️ Road Density Type 2** (0.12) - Secondary road network
6. **📏 Road Length** (0.10) - Total road infrastructure

## 🎛️ **Interactive Web App Features**

### **Real-time Controls**
- **6 Feature Sliders**: Adjust spatial features interactively
- **Live Model Comparison**: MGWR vs MHR performance scores
- **Grid Recommendations**: Optimal grid size based on inputs
- **Decision Scores**: Visual ranking with clear rationale

### **Professional Visualizations**
- **Interactive Charts**: Plotly-powered comparisons
- **Feature Importance**: Horizontal bar charts
- **Grid Performance**: Decision score rankings
- **Model Metrics**: Real-time performance indicators

### **Launch Web App**
```bash
python Web_App/launch_webapp.py
# Opens at http://localhost:8501
```

## 📁 **Repository Structure**

```
maup-analysis-mgwr-mhr/
├── 📄 README.md                              # This file
├── 📄 .gitignore                             # Git ignore rules
├── 📄 requirements.txt                      # Core dependencies
├── 📄 requirements_webapp.txt               # Web app dependencies
├── 🔬 Analysis_Scripts/                      # Analysis code
│   ├── run_simplified_mgwr_analysis.py      # Main MGWR analysis
│   └── create_mgwr_mhr_comparison.py       # Comparison analysis
├── 🌐 Web_App/                              # Interactive web app
│   ├── mgwr_mhr_live_demo.py               # Streamlit web app
│   ├── launch_webapp.py                    # App launcher
│   └── demo_webapp.py                      # Demo script
├── 📊 Results_Data/                         # Analysis results
│   ├── decision_scores.csv                 # Performance metrics
│   ├── MGWR_Analysis_Summary.md            # MGWR results
│   ├── MGWR_vs_MHR_Comparison_Report.md    # Comparison report
│   ├── mixed_effects_summary.txt           # MHR results
│   ├── Grid_Data/                          # Spatial grid data
│   │   ├── clean_grid_250.gpkg            # 250m grid
│   │   ├── clean_grid_500.gpkg            # 500m grid
│   │   ├── clean_grid_750.gpkg            # 750m grid
│   │   └── clean_grid_1000.gpkg           # 1000m grid
│   ├── MGWR_Results/                       # MGWR analysis results
│   │   ├── mgwr_results_grid_250.gpkg     # MGWR 250m results
│   │   ├── mgwr_results_grid_500.gpkg     # MGWR 500m results
│   │   ├── mgwr_results_grid_750.gpkg     # MGWR 750m results
│   │   └── mgwr_results_grid_1000.gpkg    # MGWR 1000m results
│   └── Visualizations/                     # Charts and plots
│       ├── mgwr_analysis_grid_*.png        # Analysis plots
│       ├── mgwr_vs_mhr_comparison.png      # Model comparison
│       ├── mgwr_individual_grid_performance.png # Performance analysis
│       └── decision_score_by_grid.png      # Decision scores
├── 📚 Documentation/                       # Guides and docs
│   ├── README_webapp.md                    # Web app documentation
│   ├── FEATURE_CLARIFICATION.md            # Feature explanations
│   ├── WEBAPP_COMPLETE_SUMMARY.md          # Web app summary
│   ├── MGWR_Analysis_Final_Summary.md     # Analysis summary
│   └── GITHUB_REPOSITORY_GUIDE.md         # Repository guide
└── 🚀 Setup_Scripts/                       # Setup utilities
    └── upload_to_github.py                # Upload helper
```

## 🔬 **Methodology**

### **Data Processing**
- **Spatial Sampling**: 200 observations per grid for computational efficiency
- **Feature Engineering**: Log-transformation and z-score standardization
- **Outlier Removal**: IQR-based outlier detection and removal
- **Feature Selection**: Correlation-based feature importance ranking

### **Model Implementation**
- **MGWR/GWR**: Geographically weighted regression with adaptive bandwidths
- **OLS Fallback**: Robust error handling for computational stability
- **MHR**: Mixed-effects hierarchical regression with random intercepts
- **Cross-validation**: RMSE-based model evaluation

### **Spatial Analysis**
- **Moran's I**: Spatial autocorrelation measurement
- **Decision Scoring**: Multi-criteria optimization for grid selection
- **Coefficient Instability**: Cross-validation-based stability assessment

## 📈 **Results Summary**

### **Grid Size Performance Rankings**
| Rank | Grid Size | Decision Score | R² | CV RMSE | Moran's I |
|------|-----------|----------------|----|---------|-----------| 
| 1 | 1000m | 1.0911 | 0.9195 | 0.4008 | 0.0162 |
| 2 | 750m | 0.0500 | 0.8805 | 0.7695 | 0.0241 |
| 3 | 500m | -0.0913 | 0.8983 | 0.7544 | 0.1026 |
| 4 | 250m | -1.0498 | 0.8800 | 0.8279 | 0.3222 |

### **MAUP Evidence**
- **Clear scale effects**: Larger grids show better performance
- **Spatial autocorrelation**: Decreases from 0.322 (250m) to 0.016 (1000m)
- **Model stability**: Larger grids provide more stable estimates
- **Information loss vs noise reduction**: Optimal balance at 1000m

## 🛠️ **Technical Specifications**

### **Dependencies**
- **Core Analysis**: `geopandas`, `mgwr`, `statsmodels`, `libpysal`, `esda`
- **Web App**: `streamlit`, `plotly`, `pandas`, `numpy`
- **Visualization**: `matplotlib`, `seaborn`, `plotly`

### **Computational Optimizations**
- **Smart Sampling**: Spatial stratification maintains structure
- **Feature Selection**: Top 4-6 features based on correlation
- **Robust Error Handling**: OLS fallback for convergence issues
- **Memory Management**: Efficient data structures and caching

## 🎯 **Use Cases**

### **Research Applications**
- **MAUP Investigation**: Understanding scale effects in spatial analysis
- **Model Comparison**: Evaluating MGWR vs MHR approaches
- **Urban Planning**: Optimal grid size for policy analysis
- **Spatial Modeling**: Best practices for computational efficiency

### **Educational Purposes**
- **Interactive Learning**: Hands-on exploration of spatial concepts
- **Visual Demonstrations**: Real-time model behavior visualization
- **Concept Explanation**: MAUP effects made tangible
- **Method Comparison**: Side-by-side model performance analysis

## 🚀 **Getting Started**

### **For Researchers**
1. **Clone the repository**
2. **Install dependencies**: `pip install -r requirements.txt`
3. **Run analysis**: `python Analysis_Scripts/run_simplified_mgwr_analysis.py`
4. **Explore results**: Check `Results_Data/` directory
5. **Launch web app**: `python Web_App/launch_webapp.py`

### **For Presentations**
1. **Launch web app**: `python Web_App/launch_webapp.py`
2. **Use interactive controls**: Adjust feature sliders
3. **Show real-time results**: Demonstrate model behavior
4. **Explain MAUP concepts**: Use visualizations and metrics

### **For Developers**
1. **Review code structure**: Check analysis scripts
2. **Customize features**: Modify prediction algorithms
3. **Extend functionality**: Add new visualizations
4. **Integrate data**: Connect to real-time sources

## 📚 **Documentation**

- **[Web App Guide](Documentation/README_webapp.md)**: Interactive application documentation
- **[Feature Explanation](Documentation/FEATURE_CLARIFICATION.md)**: Detailed feature descriptions
- **[Repository Guide](Documentation/GITHUB_REPOSITORY_GUIDE.md)**: Upload and organization guide
- **[Analysis Summary](Results_Data/MGWR_Analysis_Summary.md)**: Complete results overview

## 🤝 **Contributing**

Contributions are welcome! Please feel free to submit:
- **Bug reports**: Issues with analysis or web app
- **Feature requests**: New functionality ideas
- **Code improvements**: Optimizations and enhancements
- **Documentation**: Better explanations and examples

## 📄 **License**

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 **Acknowledgments**

- **Spatial Analysis**: Built on `mgwr`, `libpysal`, and `esda` libraries
- **Web Framework**: Powered by `streamlit` and `plotly`
- **Data Processing**: Enhanced with `geopandas` and `pandas`
- **Research Community**: Inspired by MAUP and spatial modeling literature

## 📞 **Contact**

For questions, suggestions, or collaboration opportunities:
- **Issues**: Use GitHub Issues for bug reports and feature requests
- **Discussions**: Use GitHub Discussions for questions and ideas
- **Email**: [Your contact information]

---

**🌐 Explore the interactive web app and discover the fascinating world of spatial modeling and the Modifiable Areal Unit Problem!**
"""
    
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(readme_content)
    
    print("   ✅ Created professional README.md")
    print()

def create_git_commands():
    """Create git commands for easy upload"""
    print("🚀 Creating git upload commands...")
    
    commands = """# GitHub Upload Commands
# =====================

# 1. Initialize git repository
git init

# 2. Add all files
git add .

# 3. Commit with message
git commit -m "Complete MAUP analysis: MGWR vs MHR with interactive web app"

# 4. Set main branch
git branch -M main

# 5. Add remote origin (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/maup-analysis-mgwr-mhr.git

# 6. Push to GitHub
git push -u origin main

# Alternative: If you already have a repository, just push
git push origin main
"""
    
    with open("git_commands.txt", "w") as f:
        f.write(commands)
    
    print("   ✅ Created git_commands.txt")
    print()

def main():
    """Main setup function"""
    print_banner()
    
    print("🎯 This script will organize your MAUP analysis files")
    print("   into a perfect GitHub repository structure!")
    print()
    
    # Create directory structure
    create_directory_structure()
    
    # Organize files
    organize_files()
    
    # Organize outputs
    organize_outputs()
    
    # Create main README
    create_main_readme()
    
    # Create git commands
    create_git_commands()
    
    print("🎉 Repository organization complete!")
    print()
    print("📋 Next steps:")
    print("   1. Create GitHub repository: maup-analysis-mgwr-mhr")
    print("   2. Copy your repository URL")
    print("   3. Run the commands in git_commands.txt")
    print("   4. Replace YOUR_USERNAME with your GitHub username")
    print()
    print("🚀 Your repository will be perfectly organized and ready to impress!")
    print()

if __name__ == "__main__":
    main()
