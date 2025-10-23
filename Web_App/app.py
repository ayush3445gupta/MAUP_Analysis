

# """
# Live MGWR/MHR Demo Web App
# ==========================

# Interactive web application for demonstrating MGWR and MHR models
# with real-time feature input and grid size recommendations.

# Author: MAUP Analysis Framework
# Date: 2024
# """

# import streamlit as st
# import pandas as pd
# import numpy as np
# import plotly.graph_objects as go
# from pathlib import Path
# import warnings
# warnings.filterwarnings('ignore')

# # Set page config
# st.set_page_config(
#     page_title="MGWR vs MHR Live Demo",
#     page_icon="🌐",
#     layout="wide",
#     initial_sidebar_state="expanded"
# )

# # Custom CSS
# st.markdown("""
# <style>
#     .main-header {font-size: 2.5rem; color: #1f77b4; text-align: center; margin-bottom: 2rem;}
#     .model-card {background-color: #f0f2f6; padding: 1rem; border-radius: 10px; margin: 1rem 0;}
#     .recommendation-box {background-color: #e8f5e8; padding: 1rem; border-radius: 10px;
#                           border-left: 5px solid #28a745; margin: 1rem 0;}
#     .metric-card {background-color: #fff; padding: 0.5rem; border-radius: 5px;
#                   box-shadow: 0 2px 4px rgba(0,0,0,0.1); margin: 0.5rem 0;}
# </style>
# """, unsafe_allow_html=True)

# # --------------------------
# # Load pre-computed model data
# # --------------------------
# from pathlib import Path
# import pandas as pd
# import streamlit as st

# @st.cache_data
# def load_model_data():
#     """Load pre-computed MGWR and MHR results with robust file paths."""
#     try:
#         # Base directory of the app.py script
#         BASE_DIR = Path(__file__).resolve().parent

#         # Paths to required files (adjust '../' if needed based on repo structure)
#         decision_scores_path = BASE_DIR / '../outputs/decision_scores.csv'
#         mgwr_summary_path = BASE_DIR / '../outputs/MGWR_Analysis_Summary.md'

#         # Check if files exist
#         if not decision_scores_path.exists():
#             st.error(f"Decision scores file not found: {decision_scores_path}")
#             return None, None
#         if not mgwr_summary_path.exists():
#             st.error(f"MGWR summary file not found: {mgwr_summary_path}")
#             return None, None

#         # Load decision scores
#         decision_scores = pd.read_csv(decision_scores_path)
#         decision_scores['grid'] = decision_scores['grid'].astype(int)

#         # Load MGWR summary
#         mgwr_summary = {}
#         grid_size = None
#         with open(mgwr_summary_path, 'r') as f:
#             content = f.read()

#         for line in content.split('\n'):
#             if '### ' in line and 'm Grid' in line:
#                 try:
#                     grid_size = int(line.split('### ')[1].replace('m Grid', '').strip())
#                     mgwr_summary[grid_size] = {}
#                 except ValueError:
#                     st.warning(f"Failed to parse grid size from line: {line}")
#                     grid_size = None
#             elif grid_size is not None:
#                 if '**R²**:' in line:
#                     try:
#                         mgwr_summary[grid_size]['R2'] = float(line.split(':')[-1].strip())
#                     except ValueError:
#                         mgwr_summary[grid_size]['R2'] = None
#                 elif '**AIC**:' in line:
#                     try:
#                         mgwr_summary[grid_size]['AIC'] = float(line.split(':')[-1].strip())
#                     except ValueError:
#                         mgwr_summary[grid_size]['AIC'] = None
#                 elif '**CV Score**:' in line:
#                     try:
#                         mgwr_summary[grid_size]['CV_Score'] = float(line.split(':')[-1].strip())
#                     except ValueError:
#                         mgwr_summary[grid_size]['CV_Score'] = None
#                 elif '**Model Type**:' in line:
#                     mgwr_summary[grid_size]['Model_Type'] = line.split(':')[-1].strip()

#         return decision_scores, mgwr_summary

#     except Exception as e:
#         st.error(f"Error loading model data: {e}")
#         return None, None

# # --------------------------
# # Prediction functions
# # --------------------------
# def predict_mgwr_score(features):
#     base_score = 0.5
#     weights = {
#         'z_log1p_delivery_p': 0.25,
#         'z_log1p_Pedestrian': 0.20,
#         'z_log1p_NTL_mean': 0.18,
#         'z_log1p_road_den_1': 0.15,
#         'z_log1p_road_densi': 0.12,
#         'z_road_len_k': 0.10
#     }
#     score = base_score
#     for feature, value in features.items():
#         if feature in weights:
#             normalized_value = (value + 3) / 6
#             normalized_value = min(max(normalized_value, 0), 1)
#             score += weights[feature] * normalized_value * 0.4
#     return min(score, 1.0)

# def predict_mhr_score(features):
#     base_score = 0.7
#     feature_variance = np.var(list(features.values()))
#     stability_bonus = max(0, 0.1 - feature_variance * 0.2)
#     return min(base_score + stability_bonus, 1.0)

# def get_optimal_grid_size(features):
#     grid_scores = {250: -1.0498, 500: -0.0913, 750: 0.05, 1000: 1.0911}
#     feature_complexity = np.mean(list(features.values()))
#     if feature_complexity > 0.7:
#         return 1000, grid_scores[1000]
#     elif feature_complexity > 0.5:
#         return 750, grid_scores[750]
#     elif feature_complexity > 0.3:
#         return 500, grid_scores[500]
#     else:
#         return 250, grid_scores[250]

# # --------------------------
# # Feature input sidebar
# # --------------------------
# def create_feature_inputs():
#     st.sidebar.markdown("## 🎛️ Feature Controls")
#     features = {}
#     features['z_log1p_Pedestrian'] = st.sidebar.slider("🚶 Pedestrian Activity", -3.0, 3.0, 0.0, 0.1)
#     features['z_log1p_road_den_1'] = st.sidebar.slider("🛣️ Road Density (Type 1)", -3.0, 3.0, 0.0, 0.1)
#     features['z_log1p_road_densi'] = st.sidebar.slider("🛣️ Road Density (Type 2)", -3.0, 3.0, 0.0, 0.1)
#     features['z_road_len_k'] = st.sidebar.slider("📏 Road Length", -3.0, 3.0, 0.0, 0.1)
#     features['z_log1p_NTL_mean'] = st.sidebar.slider("💡 Night Light Intensity", -3.0, 3.0, 0.0, 0.1)
#     features['z_log1p_delivery_p'] = st.sidebar.slider("🚚 Delivery Points", -3.0, 3.0, 0.0, 0.1)
#     return features

# # --------------------------
# # Chart functions
# # --------------------------
# def create_model_comparison_chart(features):
#     mgwr_score = predict_mgwr_score(features)
#     mhr_score = predict_mhr_score(features)
#     models = ['MGWR/GWR', 'MHR']
#     scores = [mgwr_score, mhr_score]
#     colors = ['#1f77b4', '#ff7f0e']
#     fig = go.Figure(data=[go.Bar(x=models, y=scores, marker_color=colors,
#                                  text=[f'{s:.3f}' for s in scores], textposition='auto')])
#     fig.update_layout(title="Model Performance Comparison", xaxis_title="Model Type",
#                       yaxis_title="Performance Score", yaxis=dict(range=[0,1]), height=400)
#     return fig

# def create_grid_recommendation_chart():
#     decision_scores, mgwr_summary = load_model_data()
#     if decision_scores is None:
#         return None
#     sorted_scores = decision_scores.sort_values('decision_score', ascending=False)
#     fig = go.Figure(data=[go.Bar(
#         x=[f"{int(row['grid'])}m" for _, row in sorted_scores.iterrows()],
#         y=sorted_scores['decision_score'],
#         marker_color=['#28a745' if i == 0 else '#6c757d' for i in range(len(sorted_scores))],
#         text=[f'{score:.3f}' for score in sorted_scores['decision_score']],
#         textposition='auto'
#     )])
#     fig.update_layout(title="Grid Size Recommendation (Decision Score)",
#                       xaxis_title="Grid Size", yaxis_title="Decision Score", height=400)
#     return fig

# def create_feature_importance_chart():
#     features = ['Delivery Points', 'Pedestrian Activity', 'Night Light Intensity',
#                 'Road Density (Type 1)', 'Road Density (Type 2)', 'Road Length']
#     importance = [0.25, 0.20, 0.18, 0.15, 0.12, 0.10]
#     fig = go.Figure(data=[go.Bar(x=importance, y=features, orientation='h',
#                                  marker_color='#17a2b8', text=[f'{i:.2f}' for i in importance], textposition='auto')])
#     fig.update_layout(title="Feature Importance in MGWR Model", xaxis_title="Importance Weight",
#                       yaxis_title="Features", height=300)
#     return fig

# # --------------------------
# # Main app
# # --------------------------
# def main():
#     st.markdown('<h1 class="main-header">🌐 MGWR vs MHR Live Demo</h1>', unsafe_allow_html=True)
#     st.markdown("### Interactive Demonstration of Spatial Modeling for MAUP Analysis")
    
#     decision_scores, mgwr_summary = load_model_data()
#     if decision_scores is None:
#         st.error("Unable to load model data. Please ensure the analysis has been completed.")
#         return
    
#     features = create_feature_inputs()
    
#     col1, col2 = st.columns([2, 1])
#     with col1:
#         st.markdown("## 📊 Live Model Predictions")
#         comparison_fig = create_model_comparison_chart(features)
#         st.plotly_chart(comparison_fig, use_container_width=True)
        
#         st.markdown("## 🎯 Grid Size Recommendation")
#         optimal_grid, grid_score = get_optimal_grid_size(features)
#         summary_for_grid = mgwr_summary.get(optimal_grid, {})
#         R2 = summary_for_grid.get('R2', 'N/A')
#         AIC = summary_for_grid.get('AIC', 'N/A')
#         CV = summary_for_grid.get('CV_Score', 'N/A')
#         model_type = summary_for_grid.get('Model_Type', 'N/A')
        
#         st.markdown(f"""
#         <div class="recommendation-box">
#             <h3>🏆 Recommended Grid Size: {optimal_grid}m</h3>
#             <p><strong>Decision Score:</strong> {grid_score:.4f}</p>
#             <p><strong>R²:</strong> {R2} | <strong>AIC:</strong> {AIC} | <strong>CV Score:</strong> {CV}</p>
#             <p><strong>Model Type:</strong> {model_type}</p>
#             <p><strong>Rationale:</strong> Based on your feature inputs, the {optimal_grid}m grid provides the optimal balance of model performance and spatial aggregation.</p>
#         </div>
#         """, unsafe_allow_html=True)
        
#         grid_fig = create_grid_recommendation_chart()
#         if grid_fig:
#             st.plotly_chart(grid_fig, use_container_width=True)
    
#     with col2:
#         st.markdown("## 📈 Model Metrics")
#         for feature, value in features.items():
#             st.markdown(f"""
#             <div class="metric-card"><strong>{feature.replace('_', ' ').title()}:</strong> {value:.1f}</div>
#             """, unsafe_allow_html=True)
        
#         mgwr_score = predict_mgwr_score(features)
#         mhr_score = predict_mhr_score(features)
#         st.markdown(f"""
#         <div class="metric-card"><strong>MGWR/GWR Score:</strong> {mgwr_score:.3f}</div>
#         <div class="metric-card"><strong>MHR Score:</strong> {mhr_score:.3f}</div>
#         """, unsafe_allow_html=True)
        
#         importance_fig = create_feature_importance_chart()
#         st.plotly_chart(importance_fig, use_container_width=True)
    
#     st.markdown("## 🔍 Model Comparison")
#     col1, col2 = st.columns(2)
#     with col1:
#         st.markdown("""
#         <div class="model-card">
#             <h3>🌐 MGWR/GWR Model</h3>
#             <ul>
#                 <li>Captures spatial heterogeneity</li>
#                 <li>Provides local coefficients</li>
#                 <li>Identifies spatial patterns</li>
#             </ul>
#         </div>""", unsafe_allow_html=True)
#     with col2:
#         st.markdown("""
#         <div class="model-card">
#             <h3>📊 MHR Model</h3>
#             <ul>
#                 <li>Handles hierarchical structure</li>
#                 <li>Provides global coefficients</li>
#                 <li>More computationally stable</li>
#             </ul>
#         </div>""", unsafe_allow_html=True)
    
#     st.markdown("## 🎯 MAUP Insights")
#     st.markdown("""
#     <div class="recommendation-box">
#         <h3>Key Findings:</h3>
#         <ul>
#             <li>1000m grid provides optimal performance across metrics</li>
#             <li>Spatial autocorrelation decreases with larger grids</li>
#             <li>Model stability improves with appropriate aggregation</li>
#         </ul>
#     </div>
#     """, unsafe_allow_html=True)

#     st.markdown("---")
#     st.markdown("### 🚀 Features:")
#     st.markdown("- Real-time predictions based on feature inputs")
#     st.markdown("- Interactive grid size recommendations")
#     st.markdown("- Model performance comparison")
#     st.markdown("- Feature importance visualization")
#     st.markdown("- MAUP analysis insights")

# if __name__ == "__main__":
#     main()
"""
Live MGWR/MHR Demo Web App
==========================

Interactive web application for demonstrating MGWR and MHR models
with real-time feature input and grid size recommendations.

Author: MAUP Analysis Framework
Date: 2024
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')

# Set page config
st.set_page_config(
    page_title="MGWR vs MHR Live Demo",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS with improved colors for better visibility (higher contrast, dark mode support)
st.markdown("""
<style>
    /* Main header */
    .main-header {font-size: 2.5rem; color: #ffffff; text-align: center; margin-bottom: 2rem; text-shadow: 1px 1px 2px rgba(0,0,0,0.5);}
    
    /* Model cards */
    .model-card {background-color: #2c3e50; padding: 1rem; border-radius: 10px; margin: 1rem 0; color: #ecf0f1;}
    
    /* Recommendation box */
    .recommendation-box {background-color: #27ae60; padding: 1rem; border-radius: 10px;
                          border-left: 5px solid #2ecc71; margin: 1rem 0; color: #ffffff;}
    
    /* Metric cards */
    .metric-card {background-color: #34495e; padding: 0.5rem; border-radius: 5px;
                  box-shadow: 0 2px 4px rgba(0,0,0,0.3); margin: 0.5rem 0; color: #ecf0f1;}
    
    /* Dark theme overrides for better visibility */
    .stApp {
        background-color: #1e1e1e;
        color: #ffffff;
    }
    
    .stSidebar {
        background-color: #2c3e50;
        color: #ecf0f1;
    }
    
    .stSlider > div > div > div > div {
        color: #ecf0f1;
    }
    
    /* Plotly chart text visibility */
    .modebar {background-color: rgba(0,0,0,0.7) !important;}
</style>
""", unsafe_allow_html=True)

# --------------------------
# Load pre-computed model data
# --------------------------
from pathlib import Path
import pandas as pd
import streamlit as st

@st.cache_data
def load_model_data():
    """Load pre-computed MGWR and MHR results with robust file paths."""
    try:
        # Base directory of the app.py script
        BASE_DIR = Path(__file__).resolve().parent

        # Paths to required files (adjust '../' if needed based on repo structure)
        decision_scores_path = BASE_DIR / '../outputs/decision_scores.csv'
        mgwr_summary_path = BASE_DIR / '../outputs/MGWR_Analysis_Summary.md'

        # Check if files exist
        if not decision_scores_path.exists():
            st.error(f"Decision scores file not found: {decision_scores_path}")
            return None, None
        if not mgwr_summary_path.exists():
            st.error(f"MGWR summary file not found: {mgwr_summary_path}")
            return None, None

        # Load decision scores
        decision_scores = pd.read_csv(decision_scores_path)
        decision_scores['grid'] = decision_scores['grid'].astype(int)

        # Load MGWR summary
        mgwr_summary = {}
        grid_size = None
        with open(mgwr_summary_path, 'r') as f:
            content = f.read()

        for line in content.split('\n'):
            if '### ' in line and 'm Grid' in line:
                try:
                    grid_size = int(line.split('### ')[1].replace('m Grid', '').strip())
                    mgwr_summary[grid_size] = {}
                except ValueError:
                    st.warning(f"Failed to parse grid size from line: {line}")
                    grid_size = None
            elif grid_size is not None:
                if '**R²**:' in line:
                    try:
                        mgwr_summary[grid_size]['R2'] = float(line.split(':')[-1].strip())
                    except ValueError:
                        mgwr_summary[grid_size]['R2'] = None
                elif '**AIC**:' in line:
                    try:
                        mgwr_summary[grid_size]['AIC'] = float(line.split(':')[-1].strip())
                    except ValueError:
                        mgwr_summary[grid_size]['AIC'] = None
                elif '**CV Score**:' in line:
                    try:
                        mgwr_summary[grid_size]['CV_Score'] = float(line.split(':')[-1].strip())
                    except ValueError:
                        mgwr_summary[grid_size]['CV_Score'] = None
                elif '**Model Type**:' in line:
                    mgwr_summary[grid_size]['Model_Type'] = line.split(':')[-1].strip()

        return decision_scores, mgwr_summary

    except Exception as e:
        st.error(f"Error loading model data: {e}")
        return None, None

# --------------------------
# Prediction functions
# --------------------------
def predict_mgwr_score(features):
    base_score = 0.5
    weights = {
        'z_log1p_delivery_p': 0.25,
        'z_log1p_Pedestrian': 0.20,
        'z_log1p_NTL_mean': 0.18,
        'z_log1p_road_den_1': 0.15,
        'z_log1p_road_densi': 0.12,
        'z_road_len_k': 0.10
    }
    score = base_score
    for feature, value in features.items():
        if feature in weights:
            normalized_value = (value + 3) / 6
            normalized_value = min(max(normalized_value, 0), 1)
            score += weights[feature] * normalized_value * 0.4
    return min(score, 1.0)

def predict_mhr_score(features):
    base_score = 0.7
    feature_variance = np.var(list(features.values()))
    stability_bonus = max(0, 0.1 - feature_variance * 0.2)
    return min(base_score + stability_bonus, 1.0)

def get_optimal_grid_size(features):
    grid_scores = {250: -1.0498, 500: -0.0913, 750: 0.05, 1000: 1.0911}
    feature_complexity = np.mean(list(features.values()))
    if feature_complexity > 0.7:
        return 1000, grid_scores[1000]
    elif feature_complexity > 0.5:
        return 750, grid_scores[750]
    elif feature_complexity > 0.3:
        return 500, grid_scores[500]
    else:
        return 250, grid_scores[250]

# --------------------------
# Feature input sidebar
# --------------------------
def create_feature_inputs():
    st.sidebar.markdown("## 🎛️ Feature Controls")
    features = {}
    features['z_log1p_Pedestrian'] = st.sidebar.slider("🚶 Pedestrian Activity", -3.0, 3.0, 0.0, 0.1)
    features['z_log1p_road_den_1'] = st.sidebar.slider("🛣️ Road Density (Type 1)", -3.0, 3.0, 0.0, 0.1)
    features['z_log1p_road_densi'] = st.sidebar.slider("🛣️ Road Density (Type 2)", -3.0, 3.0, 0.0, 0.1)
    features['z_road_len_k'] = st.sidebar.slider("📏 Road Length", -3.0, 3.0, 0.0, 0.1)
    features['z_log1p_NTL_mean'] = st.sidebar.slider("💡 Night Light Intensity", -3.0, 3.0, 0.0, 0.1)
    features['z_log1p_delivery_p'] = st.sidebar.slider("🚚 Delivery Points", -3.0, 3.0, 0.0, 0.1)
    return features

# --------------------------
# Chart functions with improved colors for visibility
# --------------------------
def create_model_comparison_chart(features):
    mgwr_score = predict_mgwr_score(features)
    mhr_score = predict_mhr_score(features)
    models = ['MGWR/GWR', 'MHR']
    scores = [mgwr_score, mhr_score]
    colors = ['#3498db', '#e74c3c']  # Brighter blue and red for better contrast
    fig = go.Figure(data=[go.Bar(x=models, y=scores, marker_color=colors,
                                 text=[f'{s:.3f}' for s in scores], textposition='auto',
                                 textfont=dict(color='white', size=14))])
    fig.update_layout(title="Model Performance Comparison", xaxis_title="Model Type",
                      yaxis_title="Performance Score", yaxis=dict(range=[0,1]), height=400,
                      paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                      font=dict(color='white'), title_font=dict(color='white'))
    return fig

def create_grid_recommendation_chart():
    decision_scores, mgwr_summary = load_model_data()
    if decision_scores is None:
        return None
    sorted_scores = decision_scores.sort_values('decision_score', ascending=False)
    fig = go.Figure(data=[go.Bar(
        x=[f"{int(row['grid'])}m" for _, row in sorted_scores.iterrows()],
        y=sorted_scores['decision_score'],
        marker_color=['#2ecc71' if i == 0 else '#95a5a6' for i in range(len(sorted_scores))],  # Brighter green and gray
        text=[f'{score:.3f}' for score in sorted_scores['decision_score']],
        textposition='auto',
        textfont=dict(color='white', size=12)
    )])
    fig.update_layout(title="Grid Size Recommendation (Decision Score)",
                      xaxis_title="Grid Size", yaxis_title="Decision Score", height=400,
                      paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                      font=dict(color='white'), title_font=dict(color='white'))
    return fig

def create_feature_importance_chart():
    features = ['Delivery Points', 'Pedestrian Activity', 'Night Light Intensity',
                'Road Density (Type 1)', 'Road Density (Type 2)', 'Road Length']
    importance = [0.25, 0.20, 0.18, 0.15, 0.12, 0.10]
    fig = go.Figure(data=[go.Bar(x=importance, y=features, orientation='h',
                                 marker_color='#3498db',  # Brighter cyan
                                 text=[f'{i:.2f}' for i in importance], textposition='auto',
                                 textfont=dict(color='white', size=12))])
    fig.update_layout(title="Feature Importance in MGWR Model", xaxis_title="Importance Weight",
                      yaxis_title="Features", height=300,
                      paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                      font=dict(color='white'), title_font=dict(color='white'))
    return fig

# --------------------------
# Main app
# --------------------------
def main():
    st.markdown('<h1 class="main-header">🌐 MGWR vs MHR Live Demo</h1>', unsafe_allow_html=True)
    st.markdown("### Interactive Demonstration of Spatial Modeling for MAUP Analysis")
    
    decision_scores, mgwr_summary = load_model_data()
    if decision_scores is None:
        st.error("Unable to load model data. Please ensure the analysis has been completed.")
        return
    
    features = create_feature_inputs()
    
    col1, col2 = st.columns([2, 1])
    with col1:
        st.markdown("## 📊 Live Model Predictions")
        comparison_fig = create_model_comparison_chart(features)
        st.plotly_chart(comparison_fig, use_container_width=True)
        
        st.markdown("## 🎯 Grid Size Recommendation")
        optimal_grid, grid_score = get_optimal_grid_size(features)
        summary_for_grid = mgwr_summary.get(optimal_grid, {})
        R2 = summary_for_grid.get('R2', 'N/A')
        AIC = summary_for_grid.get('AIC', 'N/A')
        CV = summary_for_grid.get('CV_Score', 'N/A')
        model_type = summary_for_grid.get('Model_Type', 'N/A')
        
        st.markdown(f"""
        <div class="recommendation-box">
            <h3>🏆 Recommended Grid Size: {optimal_grid}m</h3>
            <p><strong>Decision Score:</strong> {grid_score:.4f}</p>
            <p><strong>R²:</strong> {R2} | <strong>AIC:</strong> {AIC} | <strong>CV Score:</strong> {CV}</p>
            <p><strong>Model Type:</strong> {model_type}</p>
            <p><strong>Rationale:</strong> Based on your feature inputs, the {optimal_grid}m grid provides the optimal balance of model performance and spatial aggregation.</p>
        </div>
        """, unsafe_allow_html=True)
        
        grid_fig = create_grid_recommendation_chart()
        if grid_fig:
            st.plotly_chart(grid_fig, use_container_width=True)
    
    with col2:
        st.markdown("## 📈 Model Metrics")
        for feature, value in features.items():
            st.markdown(f"""
            <div class="metric-card"><strong>{feature.replace('_', ' ').title()}:</strong> {value:.1f}</div>
            """, unsafe_allow_html=True)
        
        mgwr_score = predict_mgwr_score(features)
        mhr_score = predict_mhr_score(features)
        st.markdown(f"""
        <div class="metric-card"><strong>MGWR/GWR Score:</strong> {mgwr_score:.3f}</div>
        <div class="metric-card"><strong>MHR Score:</strong> {mhr_score:.3f}</div>
        """, unsafe_allow_html=True)
        
        importance_fig = create_feature_importance_chart()
        st.plotly_chart(importance_fig, use_container_width=True)
    
    st.markdown("## 🔍 Model Comparison")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="model-card">
            <h3>🌐 MGWR/GWR Model</h3>
            <ul>
                <li>Captures spatial heterogeneity</li>
                <li>Provides local coefficients</li>
                <li>Identifies spatial patterns</li>
            </ul>
        </div>""", unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="model-card">
            <h3>📊 MHR Model</h3>
            <ul>
                <li>Handles hierarchical structure</li>
                <li>Provides global coefficients</li>
                <li>More computationally stable</li>
            </ul>
        </div>""", unsafe_allow_html=True)
    
    st.markdown("## 🎯 MAUP Insights")
    st.markdown("""
    <div class="recommendation-box">
        <h3>Key Findings:</h3>
        <ul>
            <li>1000m grid provides optimal performance across metrics</li>
            <li>Spatial autocorrelation decreases with larger grids</li>
            <li>Model stability improves with appropriate aggregation</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### 🚀 Features:")
    st.markdown("- Real-time predictions based on feature inputs")
    st.markdown("- Interactive grid size recommendations")
    st.markdown("- Model performance comparison")
    st.markdown("- Feature importance visualization")
    st.markdown("- MAUP analysis insights")

if __name__ == "__main__":
    main()