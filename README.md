🌐 MAUP Analysis: MGWR vs MHR Spatial Modeling
=


A comprehensive analysis of the Modifiable Areal Unit Problem (MAUP) using Multi-Scale Geographically Weighted Regression (MGWR) and Mixed-Effects Hierarchical Regression (MHR) approaches for Online Food Delivery Frequency (ODFD) analysis.
🎯 Project Overview 
=
This project investigates how different spatial aggregation scales (250m, 500m, 750m, 1000m grids) affect model performance and spatial relationships in urban delivery systems. We compare two distinct modeling approaches:

🌐 MGWR: Captures spatial heterogeneity with local coefficients
=
📊 MHR: Handles hierarchical structure with global coefficients
=
🚀 Quick Start
=
1. Clone Repository
bashgit clone https://github.com/ayush3445gupta/MAUP_Analysis.git
cd MAUP_Analysis
2. Install Dependencies
bashpip install -r requirements.txt
pip install -r requirements_webapp.txt
3. Run Analysis
bashpython Analysis_Scripts/run_simplified_mgwr_analysis.py
4. Launch Interactive Web App
bashstreamlit run Web_App/app.py
Opens at http://localhost:8501


📊 Key Findings
=
Optimal Grid Size: 1000m

Decision Score: 1.0911 (highest)
R²: 0.9195 (excellent model fit)
CV RMSE: 0.4008 (lowest prediction error)
Moran's I: 0.0162 (lowest spatial autocorrelation)

Feature Importance Ranking
=
🚚 Delivery Points (0.25) - Most important predictor
🚶 Pedestrian Activity (0.20) - Second most important
💡 Night Light Intensity (0.18) - Economic activity proxy
🛣️ Road Density Type 1 (0.15) - Transportation infrastructure
🛣️ Road Density Type 2 (0.12) - Secondary road network
📏 Road Length (0.10) - Total road infrastructure

🎛️ Interactive Web App Features
Real-time Controls

6 Feature Sliders: Adjust spatial features interactively
Live Model Comparison: MGWR vs MHR performance scores
Grid Recommendations: Optimal grid size based on inputs
Decision Scores: Visual ranking with clear rationale

Professional Visualizations

Interactive Charts: Plotly-powered comparisons
Feature Importance: Horizontal bar charts
Grid Performance: Decision score rankings
Model Metrics: Real-time performance indicators

📁 Repository Structure
=
textMAUP_Analysis/
├── 📄 requirements.txt                      # Core dependencies
├── 📄 requirements_webapp.txt               # Web app dependencies
├── 🔬 Analysis_Scripts/                      # Analysis code
│   ├── create_mgwr_mhr_comparison.py        # Comparison analysis
│   └── run_simplified_mgwr_analysis.py      # Main MGWR analysis
├── 📚 Documentation/                        # Guides and docs
│   ├── FEATURE_CLARIFICATION.md             # Feature explanations
│   ├── GITHUB_REPOSITORY_GUIDE.md           # Repository guide
│   ├── GITHUB_SETUP_HELP.md                 # GitHub setup help
│   ├── MGWR_Analysis_Final_Summary.md       # Analysis summary
│   ├── README_webapp.md                     # Web app documentation
│   ├── UPLOAD_INSTRUCTIONS.md               # Upload instructions
│   └── WEBAPP_COMPLETE_SUMMARY.md           # Web app summary
├── 🗂️ Grid_Data/                            # Spatial grid data
│   ├── clean_grid_250.gpkg                  # 250m grid
│   ├── clean_grid_500.gpkg                  # 500m grid
│   ├── clean_grid_750.gpkg                  # 750m grid
│   └── clean_grid_1000.gpkg                 # 1000m grid
├── 📊 MGWR_Results/                         # MGWR analysis results
│   ├── mgwr_analysis_grid_250.png           # 250m analysis plot
│   ├── mgwr_analysis_grid_500.png           # 500m analysis plot
│   ├── mgwr_analysis_grid_750.png           # 750m analysis plot
│   ├── mgwr_analysis_grid_1000.png          # 1000m analysis plot
│   ├── mgwr_individual_grid_performance.png # Grid performance plot
│   ├── mgwr_results_grid_250.gpkg           # MGWR 250m results
│   ├── mgwr_results_grid_500.gpkg           # MGWR 500m results
│   ├── mgwr_results_grid_750.gpkg           # MGWR 750m results
│   ├── mgwr_results_grid_1000.gpkg          # MGWR 1000m results
│   └── mgwr_vs_mhr_comparison.png           # Model comparison plot
├── 📊 Results_Data/                         # Analysis results
│   ├── decision_scores.csv                  # Performance metrics
│   ├── MGWR_Analysis_Summary.md             # MGWR results
│   ├── MGWR_vs_MHR_Comparison_Report.md     # Comparison report
│   └── mixed_effects_summary.txt            # MHR results
├── 🚀 Setup_Scripts/                        # Setup utilities
│   ├── organize_for_github.py               # Organization script
│   └── upload_to_github.bat                 # Upload helper
├── 🌐 Web_App/                              # Interactive web app
│   ├── app.py                               # Main Streamlit web app
│   ├── demo_webapp.py                       # Demo script
│   ├── launch_webapp.py                     # App launcher
│   └── mgwr_mhr_live_demo.py                # Alternative Streamlit app
├── 📈 Visualizations/                       # Charts and plots
│   ├── eda_grid_250.png                     # EDA 250m plot
│   ├── eda_grid_500.png                     # EDA 500m plot
│   ├── eda_grid_750.png                     # EDA 750m plot
│   ├── eda_grid_1000.png                    # EDA 1000m plot
│   └── mgwr_vs_mhr_comparison.png           # Model comparison
└── 📤 outputs/                              # Generated outputs
    ├── Complete_Coefficients_and_Metrics_Summary.md
    ├── Complete_Coefficients_and_Metrics_Summary.pdf
    ├── decision_scores.csv
    ├── decision_score_by_grid.png
    ├── enhanced_results_summary.pptx
    ├── FINAL_SUMMARY.md
    ├── gwr_analysis_grid_500.png
    ├── gwr_analysis_grid_750.png
    ├── gwr_results_grid_500.gpkg
    ├── gwr_results_grid_750.cpg
    ├── gwr_results_grid_750.dbf
    ├── gwr_results_grid_750.gpkg
    ├── gwr_results_grid_750.prj
    ├── gwr_results_grid_750.shp
    ├── gwr_results_grid_750.shx
    ├── MAUP_Analysis_Complete_Summary.md
    ├── MGWR_Analysis_Presentation.pptx
    ├── MGWR_Analysis_Summary.md
    ├── MGWR_Analysis_Summary.pdf
    ├── MGWR_Methodology_Document.md
    ├── MGWR_vs_MHR_Comparison_Document.md
    ├── MGWR_vs_MHR_Comparison_Report.pdf
    ├── MGWR_vs_MHR_Comprehensive_Comparison.pptx
    ├── MHR_Analysis_Presentation.pptx
    ├── MHR_Methodology_Document.md
    ├── mgwr_analysis_grid_1000.png
    ├── mgwr_analysis_grid_250.png
    ├── mgwr_analysis_grid_500.png
    ├── mgwr_analysis_grid_750.png
    ├── mgwr_individual_grid_performance.png
    ├── mgwr_vs_mhr_comparison.png
    ├── Professor_Presentation_Table.md
    └── results_summary.pptx

🔬 Methodology
=
Data Processing

Spatial Sampling: 200 observations per grid for computational efficiency
Feature Engineering: Log-transformation and z-score standardization
Outlier Removal: IQR-based outlier detection and removal
Feature Selection: Correlation-based feature importance ranking

Model Implementation

MGWR/GWR: Geographically weighted regression with adaptive bandwidths
OLS Fallback: Robust error handling for computational stability
MHR: Mixed-effects hierarchical regression with random intercepts
Cross-validation: RMSE-based model evaluation

Spatial Analysis

Moran's I: Spatial autocorrelation measurement
Decision Scoring: Multi-criteria optimization for grid selection
Coefficient Instability: Cross-validation-based stability assessment

📈 Results Summary
Grid Size Performance Rankings













































RankGrid SizeDecision ScoreR²CV RMSEMoran's I11000m1.09110.91950.40080.01622750m0.05000.88050.76950.02413500m-0.09130.89830.75440.10264250m-1.04980.88000.82790.3222
MAUP Evidence
=
Clear scale effects: Larger grids show better performance
Spatial autocorrelation: Decreases from 0.322 (250m) to 0.016 (1000m)
Model stability: Larger grids provide more stable estimates
Information loss vs noise reduction: Optimal balance at 1000m

🛠️ Technical Specifications
=
Dependencies

Core Analysis: geopandas, mgwr, statsmodels, libpysal, esda
Web App: streamlit, plotly, pandas, numpy
Visualization: matplotlib, seaborn, plotly

Computational Optimizations

Smart Sampling: Spatial stratification maintains structure
Feature Selection: Top 4-6 features based on correlation
Robust Error Handling: OLS fallback for convergence issues
Memory Management: Efficient data structures and caching

🎯 Use Cases
=
Research Applications

MAUP Investigation: Understanding scale effects in spatial analysis
Model Comparison: Evaluating MGWR vs MHR approaches
Urban Planning: Optimal grid size for policy analysis
Spatial Modeling: Best practices for computational efficiency

Educational Purposes

Interactive Learning: Hands-on exploration of spatial concepts
Visual Demonstrations: Real-time model behavior visualization
Concept Explanation: MAUP effects made tangible
Method Comparison: Side-by-side model performance analysis

🚀 Getting Started
=
For Researchers

Clone the repository
Install dependencies: pip install -r requirements.txt
Run analysis: python Analysis_Scripts/run_simplified_mgwr_analysis.py
Explore results: Check Results_Data/ and outputs/ directories
Launch web app: streamlit run Web_App/app.py

For Presentations

Launch web app: streamlit run Web_App/app.py
Use interactive controls: Adjust feature sliders
Show real-time results: Demonstrate model behavior
Explain MAUP concepts: Use visualizations and metrics

For Developers

Review code structure: Check analysis scripts
Customize features: Modify prediction algorithms
Extend functionality: Add new visualizations
Integrate data: Connect to real-time sources

📚 Documentation

Web App Guide: Interactive application documentation
Feature Explanation: Detailed feature descriptions
Repository Guide: Upload and organization guide
Analysis Summary: Complete results overview

🤝 Contributing
Contributions are welcome! Please feel free to submit:

Bug reports: Issues with analysis or web app
Feature requests: New functionality ideas
Code improvements: Optimizations and enhancements
Documentation: Better explanations and examples

📄 License
This project is licensed under the MIT License - see the LICENSE file for details.
🙏 Acknowledgments

Spatial Analysis: Built on mgwr, libpysal, and esda libraries
Web Framework: Powered by streamlit and plotly
Data Processing: Enhanced with geopandas and pandas
Research Community: Inspired by MAUP and spatial modeling literature

📞 Contact
For questions, suggestions, or collaboration opportunities:

Issues: Use GitHub Issues for bug reports and feature requests
Discussions: Use GitHub Discussions for questions and ideas
Email: [ayussh3445gupta@gmail.com]  


🌐 Explore the interactive web app and discover the fascinating world of spatial modeling and the Modifiable Areal Unit Problem!
=
