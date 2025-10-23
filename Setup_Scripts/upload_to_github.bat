@echo off
echo 🌐 MAUP Analysis - GitHub Upload Helper
echo =====================================
echo.

echo 📁 Initializing Git repository...
git init

echo.
echo 📄 Adding README and core files...
git add README.md
git add .gitignore
git add requirements.txt
git add requirements_webapp.txt
git commit -m "Initial commit: Add documentation and requirements"

echo.
echo 🔬 Adding analysis scripts...
git add run_simplified_mgwr_analysis.py
git add create_mgwr_mhr_comparison.py
git commit -m "Add core MGWR analysis scripts"

echo.
echo 🌐 Adding web app components...
git add mgwr_mhr_live_demo.py
git add launch_webapp.py
git add demo_webapp.py
git commit -m "Add interactive web app components"

echo.
echo 📚 Adding documentation...
git add README_webapp.md
git add FEATURE_CLARIFICATION.md
git add WEBAPP_COMPLETE_SUMMARY.md
git add MGWR_Analysis_Final_Summary.md
git add GITHUB_REPOSITORY_GUIDE.md
git commit -m "Add comprehensive documentation"

echo.
echo 📊 Adding analysis results...
git add outputs/decision_scores.csv
git add outputs/MGWR_Analysis_Summary.md
git add outputs/MGWR_vs_MHR_Comparison_Report.md
git add outputs/mixed_effects_summary.txt
git commit -m "Add analysis results and summaries"

echo.
echo 🗺️ Adding spatial data files...
git add outputs/clean_grid_*.gpkg
git add outputs/mgwr_results_grid_*.gpkg
git commit -m "Add spatial grid data and MGWR results"

echo.
echo 📈 Adding visualizations...
git add outputs/*.png
git commit -m "Add analysis visualizations and charts"

echo.
echo 🎯 Setting up GitHub remote...
echo Please enter your GitHub repository URL:
echo Example: https://github.com/yourusername/maup-analysis.git
set /p REPO_URL="Repository URL: "

git branch -M main
git remote add origin %REPO_URL%

echo.
echo 🚀 Pushing to GitHub...
git push -u origin main

echo.
echo ✅ Upload complete! Your MAUP analysis is now on GitHub!
echo 🌐 Repository URL: %REPO_URL%
echo.
pause
