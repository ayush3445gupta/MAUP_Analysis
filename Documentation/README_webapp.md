# 🌐 MGWR/MHR Live Demo Web App

Interactive web application for demonstrating Multi-Scale Geographically Weighted Regression (MGWR) and Mixed-Effects Hierarchical Regression (MHR) models with real-time feature input and grid size recommendations.

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- Completed MGWR analysis (run `run_simplified_mgwr_analysis.py` first)

### Installation & Launch

1. **Install dependencies:**
   ```bash
   pip install -r requirements_webapp.txt
   ```

2. **Launch the web app:**
   ```bash
   python launch_webapp.py
   ```

3. **Open your browser:**
   - The app will automatically open at `http://localhost:8501`
   - If not, manually navigate to the URL

## 🎛️ Features

### Interactive Controls
- **Feature Sliders**: Adjust 5 key spatial features in real-time
  - 🚚 Delivery Infrastructure
  - 👥 Population Density  
  - 💰 Economic Activity
  - 🚇 Transportation Access
  - 🏢 Land Use Mix

### Live Predictions
- **Model Performance**: Real-time MGWR vs MHR comparison
- **Grid Recommendations**: Optimal grid size based on feature inputs
- **Decision Scores**: Visual ranking of grid sizes (250m, 500m, 750m, 1000m)

### Visualizations
- **Performance Charts**: Interactive bar charts showing model scores
- **Feature Importance**: Horizontal bar chart of feature weights
- **Grid Comparison**: Decision score rankings with optimal selection

### MAUP Insights
- **Scale Effects**: How different grid sizes affect model performance
- **Spatial Autocorrelation**: Impact of aggregation on spatial dependency
- **Model Stability**: Computational efficiency across scales

## 🎯 Use Cases

### For Presentations
- **Live Demonstrations**: Show real-time model behavior
- **Interactive Exploration**: Let audience adjust features
- **Visual Impact**: Professional charts and metrics
- **Educational Tool**: Explain MAUP concepts visually

### For Research
- **Sensitivity Analysis**: Test different feature combinations
- **Model Comparison**: Compare MGWR vs MHR performance
- **Grid Selection**: Validate optimal spatial scale choices
- **Parameter Exploration**: Understand feature importance

## 📊 Model Information

### MGWR/GWR Model
- **Purpose**: Captures spatial heterogeneity
- **Strengths**: Local coefficients, spatial patterns
- **Best For**: Detailed spatial analysis, policy targeting
- **Limitations**: Computational complexity, convergence issues

### MHR Model  
- **Purpose**: Handles hierarchical structure
- **Strengths**: Global coefficients, computational stability
- **Best For**: Global inference, scale analysis
- **Limitations**: Less spatial detail

## 🔧 Technical Details

### Architecture
- **Frontend**: Streamlit web framework
- **Visualizations**: Plotly interactive charts
- **Data Source**: Pre-computed MGWR analysis results
- **Prediction Engine**: Simplified feature-based scoring

### File Structure
```
├── mgwr_mhr_live_demo.py    # Main web app
├── launch_webapp.py         # Launcher script
├── requirements_webapp.txt   # Dependencies
├── outputs/                 # Data directory
│   ├── decision_scores.csv
│   └── MGWR_Analysis_Summary.md
└── README_webapp.md         # This file
```

### Dependencies
- `streamlit>=1.28.0` - Web framework
- `plotly>=5.15.0` - Interactive visualizations
- `pandas>=1.5.0` - Data manipulation
- `numpy>=1.24.0` - Numerical computing

## 🎨 Customization

### Adding New Features
1. Add feature slider in `create_feature_inputs()`
2. Update feature weights in `predict_mgwr_score()`
3. Modify grid recommendation logic in `get_optimal_grid_size()`

### Styling
- Modify CSS in the `st.markdown()` sections
- Update colors in Plotly chart configurations
- Adjust layout with Streamlit column configurations

### Data Integration
- Replace simplified prediction functions with actual model calls
- Add more sophisticated feature engineering
- Integrate with real-time data sources

## 🚨 Troubleshooting

### Common Issues

**App won't start:**
- Ensure all dependencies are installed: `pip install -r requirements_webapp.txt`
- Check that MGWR analysis has been completed
- Verify data files exist in `outputs/` directory

**Missing data:**
- Run `python run_simplified_mgwr_analysis.py` first
- Ensure `outputs/decision_scores.csv` and `outputs/MGWR_Analysis_Summary.md` exist

**Port conflicts:**
- Change port in `launch_webapp.py`: `--server.port 8502`
- Or kill existing Streamlit processes

**Performance issues:**
- Reduce data size for faster loading
- Use `@st.cache_data` for expensive operations
- Optimize chart rendering

## 📱 Mobile Support

The web app is responsive and works on:
- 💻 Desktop browsers (Chrome, Firefox, Safari, Edge)
- 📱 Mobile devices (iOS Safari, Android Chrome)
- 📊 Tablets (iPad, Android tablets)

## 🔮 Future Enhancements

### Planned Features
- **Real-time Data**: Connect to live spatial data feeds
- **Advanced Models**: Integrate full MGWR implementation
- **Export Options**: Download results and visualizations
- **User Accounts**: Save and share custom configurations
- **API Integration**: RESTful API for programmatic access

### Advanced Visualizations
- **3D Maps**: Interactive spatial visualizations
- **Time Series**: Temporal analysis capabilities
- **Heat Maps**: Spatial coefficient maps
- **Network Analysis**: Connectivity and flow analysis

## 📞 Support

For issues or questions:
1. Check the troubleshooting section above
2. Review the main MGWR analysis documentation
3. Ensure all prerequisites are met
4. Verify data files are properly generated

## 🎉 Enjoy Your Live Demo!

This web app provides an engaging way to demonstrate the power of spatial modeling and the Modifiable Areal Unit Problem (MAUP) analysis. Perfect for presentations, research, and educational purposes!
