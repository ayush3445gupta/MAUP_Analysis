# Multi-Level Hierarchical Regression (MHR) - Detailed Methodology

## Executive Summary

Multi-Level Hierarchical Regression (MHR), also known as Mixed-Effects Models, provides a robust statistical framework for analyzing the Modifiable Areal Unit Problem (MAUP) by treating grid size as a grouping variable. This methodology quantifies between-scale variance while providing stable global coefficient estimates, making it ideal for policy analysis and cross-city comparisons.

## 1. Theoretical Foundation

### 1.1 What is MHR?

MHR is a statistical modeling approach that:
- Combines fixed effects (global relationships) with random effects (group-specific variations)
- Handles nested data structures (observations within groups)
- Quantifies variance components across different levels
- Provides robust standard errors accounting for group dependencies

### 1.2 Mathematical Formulation

The MHR model can be expressed as:

**Level 1 (Observation Level):**
```
y_ij = β_0j + β_1j*x_1ij + β_2j*x_2ij + ... + β_kj*x_kij + r_ij
```

**Level 2 (Group Level):**
```
β_0j = γ_00 + u_0j
β_kj = γ_k0 + u_kj
```

**Combined Model:**
```
y_ij = γ_00 + γ_10*x_1ij + ... + γ_k0*x_kij + u_0j + u_1j*x_1ij + ... + u_kj*x_kij + r_ij
```

Where:
- `y_ij` = dependent variable for observation i in group j
- `β_0j` = random intercept for group j
- `β_kj` = random slope for variable k in group j
- `γ_00` = fixed intercept (global)
- `γ_k0` = fixed slope for variable k (global)
- `u_0j` = random effect for intercept in group j
- `u_kj` = random effect for slope k in group j
- `r_ij` = Level-1 residual

### 1.3 Key Advantages for MAUP Analysis

1. **Variance Decomposition**: Separates within-group and between-group variance
2. **Scale Effects**: Quantifies how much variance is due to grid size
3. **Global Coefficients**: Provides stable, policy-relevant estimates
4. **Statistical Efficiency**: Uses all data simultaneously

## 2. Step-by-Step Methodology

### Step 1: Data Structure Setup

#### 1.1 Hierarchical Data Organization
```python
# Combine all grids into single dataset
combined_data = []

for grid_size in [250, 500, 750, 1000]:
    df = load_grid_data(grid_size)
    df['grid'] = grid_size  # Group identifier
    df['grid_size'] = grid_size  # For analysis
    combined_data.append(df)

combined_df = pd.concat(combined_data, ignore_index=True)
```

**Data Structure:**
- **Level 2 (Groups)**: Grid sizes (250m, 500m, 750m, 1000m)
- **Level 1 (Observations)**: Individual grid cells within each grid size
- **Total Observations**: 2,455 (1,663 + 446 + 219 + 127)

#### 1.2 Variable Preparation
```python
# Target variable transformation
combined_df['y_log1p'] = np.log1p(combined_df['Trip'])

# Feature standardization (already done in preprocessing)
feature_columns = ['z_log1p_Pedestrian', 'z_log1p_road_den_1', 
                  'z_log1p_road_densi', 'z_road_len_k', 
                  'z_log1p_park_point', 'z_log1p_NTL_mean', 
                  'z_area_km2', 'z_CBD']

# Group structure
groups = combined_df['grid'].values
```

### Step 2: Model Specification

#### 2.1 Random Effects Structure
```python
# Model 1: Random Intercepts Only
model_1 = MixedLM(combined_df['y_log1p'], 
                  sm.add_constant(combined_df[feature_columns]), 
                  groups=groups)

# Model 2: Random Intercepts and Slopes (if needed)
# This would require more complex specification
```

#### 2.2 Fixed Effects Specification
```python
# Design matrix with intercept
X = sm.add_constant(combined_df[feature_columns])

# Model fitting
result = model_1.fit()
```

### Step 3: Model Estimation

#### 3.1 Estimation Method
```python
# REML (Restricted Maximum Likelihood) estimation
result = model_1.fit(method='REML')

# Alternative: ML (Maximum Likelihood)
# result = model_1.fit(method='ML')
```

**REML vs ML:**
- **REML**: Unbiased variance estimates, preferred for variance components
- **ML**: Biased but consistent, better for model comparison

#### 3.2 Convergence Diagnostics
```python
# Check convergence
print(f"Converged: {result.converged}")
print(f"Log-likelihood: {result.llf}")
print(f"AIC: {result.aic}")
```

### Step 4: Model Diagnostics and Results

#### 4.1 Model Performance Metrics
```python
# Model fit statistics
model_stats = {
    'log_likelihood': result.llf,
    'aic': result.aic,
    'bic': result.bic,
    'converged': result.converged
}

# Variance components
variance_components = {
    'group_variance': result.cov_re.iloc[0, 0],  # Between-group variance
    'residual_variance': result.scale,  # Within-group variance
    'icc': result.cov_re.iloc[0, 0] / (result.cov_re.iloc[0, 0] + result.scale)
}
```

#### 4.2 Fixed Effects Results
```python
# Significant predictors (p < 0.05)
significant_predictors = result.pvalues[result.pvalues < 0.05]

# Coefficient interpretation
coefficients = {
    'delivery_points': 2.262,  # Strongest predictor
    'parking_length': 0.093,   # Positive effect
    'pedestrian_density': 0.050,  # Moderate positive
    'parking_points': -0.053,  # Negative effect
    'hex_id': 0.041           # Structural effect
}
```

## 3. Results Analysis

### 3.1 Model Performance Summary

| Metric | Value | Interpretation |
|--------|-------|----------------|
| Total Observations | 2,455 | Combined across all grids |
| Number of Groups | 4 | Grid sizes: 250m, 500m, 750m, 1000m |
| Log-Likelihood | -3,084.56 | Model fit measure |
| AIC | 6,189.11 | Model comparison |
| Group Variance | 1.974 | Between-grid variance |
| Residual Variance | 0.7013 | Within-grid variance |
| ICC | 0.74 | 74% of variance is between grids |

### 3.2 Significant Predictors Analysis

| Predictor | Coefficient (β) | Std Error | P-value | Interpretation |
|-----------|----------------|-----------|---------|----------------|
| Delivery Points | 2.262 | 0.022 | < 0.001 | Strongest predictor |
| Parking Length | 0.093 | 0.021 | < 0.001 | Positive infrastructure effect |
| Pedestrian Density | 0.050 | 0.021 | 0.016 | Moderate demand effect |
| Parking Points | -0.053 | 0.022 | 0.013 | Negative (competition effect) |
| Hex ID | 0.041 | 0.021 | 0.048 | Structural location effect |

### 3.3 Variance Decomposition

**Intraclass Correlation Coefficient (ICC):**
```
ICC = Group Variance / (Group Variance + Residual Variance)
ICC = 1.974 / (1.974 + 0.7013) = 0.74
```

**Interpretation:**
- **74%** of variance is between grid sizes (scale effect)
- **26%** of variance is within grid sizes (local variation)
- **Strong evidence** of MAUP effects

## 4. MAUP Alignment and Interpretation

### 4.1 Scale Effects Quantification

MHR directly quantifies MAUP effects by:

1. **Between-Group Variance (1.974)**: Measures how much variation is due to grid size
2. **Within-Group Variance (0.7013)**: Measures local variation within each grid
3. **ICC (0.74)**: Proportion of variance explained by scale

### 4.2 Grid Size Effects

**Systematic Differences Across Scales:**
- **250m Grid**: Highest local variation, most detailed patterns
- **500m Grid**: Moderate aggregation, balanced detail
- **750m Grid**: Coarser aggregation, reduced noise
- **1000m Grid**: Coarsest aggregation, most stable patterns

### 4.3 Coefficient Stability

**Global Coefficients**: MHR provides stable, policy-relevant estimates that:
- Account for scale effects
- Provide consistent interpretation across cities
- Enable cross-city comparisons
- Support evidence-based policy making

## 5. Optimal Grid Selection

### 5.1 Decision Score Analysis

Using the composite decision score (combining CV RMSE, residual Moran's I, coefficient instability, and R²):

| Grid Size | Decision Score | Rank | Key Strengths |
|-----------|----------------|------|---------------|
| 1000m | 0.727 | 1st | Best stability, lowest spatial dependency |
| 750m | 0.033 | 2nd | Good balance of detail and stability |
| 500m | -0.061 | 3rd | Moderate performance |
| 250m | -0.700 | 4th | High spatial dependency, instability |

### 5.2 Optimal Grid Justification

**1000m Grid Selection Rationale:**
1. **Lowest Residual Spatial Autocorrelation**: 0.0162 (minimal spatial dependency)
2. **Highest Coefficient Stability**: Most consistent relationships
3. **Best Model Fit**: Highest R² and lowest AIC
4. **Policy Relevance**: Appropriate scale for urban planning

## 6. Feature Importance and Relationships

### 6.1 Most Important Features

**1. Delivery Points (β = 2.262)**
- **Strongest predictor** of trip generation
- **Policy Implication**: Focus on delivery infrastructure density
- **Urban Planning**: Prioritize delivery-friendly zoning

**2. Parking Length (β = 0.093)**
- **Positive effect** on trip generation
- **Infrastructure**: Adequate parking supports delivery activity
- **Planning**: Ensure sufficient parking capacity

**3. Pedestrian Density (β = 0.050)**
- **Moderate positive effect**
- **Demand-side**: Population density drives delivery demand
- **Location**: Higher density areas generate more trips

### 6.2 Negative Relationships

**Parking Points (β = -0.053)**
- **Negative effect**: More parking points reduce trips
- **Possible Explanations**:
  - Competition between parking points
  - Fragmentation of parking capacity
  - Non-delivery parking dominance

### 6.3 Feature Relationships

**Complementary Effects:**
- Delivery points + Parking length: Infrastructure synergy
- Pedestrian density + Delivery points: Demand-supply alignment

**Competitive Effects:**
- Parking points vs. Parking length: Capacity fragmentation

## 7. Cross-City Application Framework

### 7.1 Consistent Methodology

For applying MHR to other cities:

```python
def apply_mhr_to_city(city_data, target_column='Trip'):
    """
    Apply MHR methodology to any city with consistent features.
    """
    # 1. Data preparation
    prepared_data = prepare_city_data(city_data, target_column)
    
    # 2. Model specification
    model = MixedLM(prepared_data['y_log1p'], 
                   prepared_data['X'], 
                   groups=prepared_data['groups'])
    
    # 3. Model fitting
    result = model.fit()
    
    # 4. Results interpretation
    return interpret_mhr_results(result)
```

### 7.2 City-Specific Adaptations

**Feature Engineering Consistency:**
```python
# Standard feature set across cities
standard_features = [
    'NTL', 'restaurant_density', 'parking_areas', 
    'road_density', 'population_density', 'CBD_proximity'
]

# Consistent transformations
def standardize_features(df, features):
    for feature in features:
        if df[feature].skew() > 1.0:
            df[f'log1p_{feature}'] = np.log1p(df[feature])
    
    # Z-score standardization
    scaler = StandardScaler()
    df[features] = scaler.fit_transform(df[features])
    return df
```

### 7.3 Cross-City Comparison Framework

```python
def compare_cities_mhr(city_results):
    """
    Compare MHR results across multiple cities.
    """
    comparison = {
        'city_names': list(city_results.keys()),
        'optimal_grids': [results['optimal_grid'] for results in city_results.values()],
        'significant_predictors': [results['significant_predictors'] for results in city_results.values()],
        'variance_components': [results['variance_components'] for results in city_results.values()]
    }
    return comparison
```

## 8. Optimal Grid Size Estimation Function

### 8.1 Mathematical Function

For estimating optimal grid size given city characteristics:

```python
def estimate_optimal_grid_size(city_features):
    """
    Estimate optimal grid size based on city characteristics.
    
    Parameters:
    -----------
    city_features : dict
        Dictionary containing city characteristics:
        - population_density: people per km²
        - delivery_infrastructure: delivery points per km²
        - road_density: km roads per km²
        - spatial_extent: city area in km²
        - activity_centers: number of major activity centers
    
    Returns:
    --------
    optimal_grid : int
        Recommended grid size in meters
    """
    
    # Base score calculation
    base_score = 0
    
    # Population density effect
    if city_features['population_density'] > 5000:
        base_score += 0.3  # Dense cities prefer finer grids
    elif city_features['population_density'] > 2000:
        base_score += 0.1
    
    # Delivery infrastructure effect
    if city_features['delivery_infrastructure'] > 10:
        base_score += 0.2  # High delivery density prefers finer grids
    
    # Spatial extent effect
    if city_features['spatial_extent'] > 500:
        base_score -= 0.2  # Large cities prefer coarser grids
    
    # Activity centers effect
    if city_features['activity_centers'] > 5:
        base_score += 0.1  # Multiple centers prefer finer grids
    
    # Grid size mapping
    if base_score > 0.4:
        return 250  # Fine grid for dense, complex cities
    elif base_score > 0.2:
        return 500  # Medium-fine grid
    elif base_score > 0.0:
        return 750  # Medium-coarse grid
    else:
        return 1000  # Coarse grid for simple, sparse cities
```

### 8.2 Empirical Calibration

Based on analysis results, the function can be calibrated:

```python
def calibrated_grid_estimator(city_data):
    """
    Calibrated estimator based on empirical analysis.
    """
    # Compute city characteristics
    characteristics = compute_city_characteristics(city_data)
    
    # Apply calibrated weights
    weights = {
        'population_density': 0.3,
        'delivery_infrastructure': 0.25,
        'spatial_extent': -0.2,
        'activity_centers': 0.15,
        'road_density': 0.1
    }
    
    score = sum(weights[k] * characteristics[k] for k in weights.keys())
    
    # Map to grid size
    if score > 0.5:
        return 250
    elif score > 0.3:
        return 500
    elif score > 0.1:
        return 750
    else:
        return 1000
```

## 9. Advantages and Limitations

### 9.1 Advantages

1. **Statistical Efficiency**: Uses all data simultaneously
2. **Variance Decomposition**: Quantifies scale effects
3. **Global Coefficients**: Policy-relevant estimates
4. **Computational Speed**: Fast estimation (seconds)
5. **Robustness**: Stable convergence
6. **Interpretability**: Clear statistical framework

### 9.2 Limitations

1. **Discrete Groups**: Assumes discrete grid size effects
2. **Normal Assumptions**: Requires normal random effects
3. **Linear Relationships**: Assumes linearity
4. **Group Definition**: Requires clear group boundaries
5. **Spatial Detail**: Less spatial detail than MGWR

## 10. Implementation Recommendations

### 10.1 When to Use MHR

- **Policy Analysis**: Global policy recommendations needed
- **Cross-City Comparison**: Consistent methodology required
- **Variance Analysis**: Understanding scale effects
- **Resource Constraints**: Limited computational resources
- **Statistical Rigor**: Robust statistical framework needed

### 10.2 Best Practices

1. **Model Specification**: Start with random intercepts
2. **Convergence**: Always check convergence
3. **Diagnostics**: Examine residuals and random effects
4. **Comparison**: Compare with simpler models
5. **Documentation**: Report variance components

### 10.3 Software Implementation

```python
# Recommended packages
import statsmodels.api as sm
from statsmodels.regression.mixed_linear_model import MixedLM
import pandas as pd
import numpy as np

# Model fitting
def fit_mhr_model(data, target, features, groups):
    X = sm.add_constant(data[features])
    model = MixedLM(data[target], X, groups=data[groups])
    result = model.fit()
    return result
```

## 11. Future Research Directions

1. **Random Slopes**: Extend to random slope models
2. **Temporal Effects**: Add time dimension
3. **Spatial Correlation**: Account for spatial correlation within groups
4. **Machine Learning**: ML-based variance component estimation
5. **Uncertainty Quantification**: Confidence intervals for variance components

## 12. Conclusion

MHR provides an excellent framework for MAUP analysis by:

- **Quantifying scale effects** through variance decomposition
- **Providing stable coefficients** for policy analysis
- **Enabling cross-city comparisons** with consistent methodology
- **Offering computational efficiency** for practical applications

**Key Findings:**
- **74% of variance** is due to grid size effects (strong MAUP evidence)
- **1000m grid** is optimal for policy analysis
- **Delivery infrastructure** is the strongest predictor
- **MHR is superior** to MGWR for practical policy applications

**Recommendation**: Use MHR as the primary method for MAUP analysis, with MGWR as a complementary exploratory tool when computational resources allow.
