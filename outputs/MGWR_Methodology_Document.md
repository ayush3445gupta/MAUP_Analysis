# Multi-Scale Geographically Weighted Regression (MGWR) - Detailed Methodology

## Executive Summary

Multi-Scale Geographically Weighted Regression (MGWR) is an advanced spatial regression technique that extends traditional Geographically Weighted Regression (GWR) by allowing different bandwidths for different variables. This methodology is particularly valuable for analyzing the Modifiable Areal Unit Problem (MAUP) as it captures how relationships between variables change across different spatial scales and locations.

## 1. Theoretical Foundation

### 1.1 What is MGWR?

MGWR is a local regression technique that:
- Allows each predictor variable to have its own optimal spatial bandwidth
- Captures spatial heterogeneity in relationships
- Provides location-specific coefficient estimates
- Handles spatial non-stationarity in data

### 1.2 Mathematical Formulation

The MGWR model can be expressed as:

```
y_i = β_0(u_i,v_i) + Σ(k=1 to p) β_k(u_i,v_i) * x_ki + ε_i
```

Where:
- `y_i` = dependent variable at location i
- `(u_i,v_i)` = spatial coordinates of location i
- `β_k(u_i,v_i)` = local coefficient for variable k at location i
- `x_ki` = value of variable k at location i
- `ε_i` = error term at location i

### 1.3 Key Advantages for MAUP Analysis

1. **Scale Sensitivity**: Different variables can operate at different spatial scales
2. **Spatial Heterogeneity**: Captures how relationships vary across space
3. **Local Patterns**: Identifies location-specific effects
4. **Scale Effects**: Shows how aggregation affects relationships

## 2. Step-by-Step Methodology

### Step 1: Data Preparation

#### 1.1 Data Ingestion
```python
# Load shapefiles for different grid sizes
grid_sizes = [250, 500, 750, 1000]
data_dict = {}

for size in grid_sizes:
    gdf = gpd.read_file(f'grid_{size}m.shp')
    data_dict[size] = gdf
```

#### 1.2 Target Variable Identification
- **Primary Target**: Trip count (ODFD - Online Food Delivery Frequency)
- **Transformation**: Apply log1p transformation for count data
- **Validation**: Check for zero-inflation and overdispersion

#### 1.3 Feature Engineering
**Core Features:**
- NTL (Night-time Light): Economic activity proxy
- Restaurant Density (POI): Supply-side variable
- Parking Areas: Infrastructure availability
- Road Density: Accessibility measure
- Population Density (Pedestrian): Demand-side variable
- CBD Indicators: Central business district proximity

**Transformations Applied:**
```python
# Log1p transformation for skewed positive variables
for feature in ['NTL', 'restaurant_density', 'parking_areas', 'population']:
    if data[feature].skew() > 1.0:
        data[f'log1p_{feature}'] = np.log1p(data[feature])

# Standardization
scaler = StandardScaler()
standardized_features = scaler.fit_transform(transformed_features)
```

#### 1.4 Spatial Structure Setup
```python
# Extract centroid coordinates
centroids = gdf.geometry.centroid
coords = np.vstack([centroids.x.values, centroids.y.values]).T

# Create spatial weights matrix
w = KNN.from_array(coords, k=8)
w.transform = 'R'  # Row standardization
```

### Step 2: Model Specification

#### 2.1 Design Matrix Construction
```python
# Prepare design matrices
y = gdf[target_column].values.reshape((-1, 1))
X_features = gdf[feature_columns].values

# MGWR requires intercept included in X
X = np.column_stack([np.ones((X_features.shape[0], 1)), X_features])
```

#### 2.2 Bandwidth Selection
```python
# Multi-scale bandwidth selection
selector = Sel_BW(coords, y, X, multi=True)
bws = selector.search()  # Uses AICc criterion by default

# Alternative: specify minimum bandwidth
# bws = selector.search(multi_bw_min=2)
```

**Bandwidth Selection Criteria:**
- **AICc**: Corrected Akaike Information Criterion (default)
- **CV**: Cross-validation
- **BIC**: Bayesian Information Criterion

#### 2.3 Model Fitting
```python
# Fit MGWR model
model = MGWR(coords, y, X, selector=selector)
results = model.fit()

# Backfitting algorithm (up to 200 iterations)
# Convergence criteria: parameter change < threshold
```

### Step 3: Model Diagnostics

#### 3.1 Fit Statistics
```python
# Global model fit
global_r2 = results.R2
aicc = results.aicc
cv_score = results.CV

# Local fit statistics
local_r2 = results.localR2
residuals = y.flatten() - results.predy.flatten()
```

#### 3.2 Spatial Diagnostics
```python
# Spatial autocorrelation in residuals
mi_residuals = Moran(residuals, w)

# Local coefficient maps
local_coefficients = results.params
```

#### 3.3 Coefficient Analysis
```python
# Coefficient statistics
coef_stats = {
    'mean': np.mean(local_coefficients, axis=0),
    'std': np.std(local_coefficients, axis=0),
    'min': np.min(local_coefficients, axis=0),
    'max': np.max(local_coefficients, axis=0)
}
```

### Step 4: Results Interpretation

#### 4.1 Local R² Maps
- **High R² areas**: Strong local model fit
- **Low R² areas**: Poor local fit, may indicate missing variables
- **Spatial patterns**: Identify clusters of good/poor fit

#### 4.2 Coefficient Surfaces
- **Spatial variation**: How coefficients change across space
- **Scale effects**: Different bandwidths for different variables
- **Significance**: Local significance testing

#### 4.3 Bandwidth Analysis
```python
# Bandwidth distribution
bandwidths = results.bws
print(f"Bandwidths: {bandwidths}")

# Interpretation:
# - Small bandwidth: Local effects, high spatial variation
# - Large bandwidth: Global effects, low spatial variation
```

## 3. Grid Size Analysis Results

### 3.1 Performance by Grid Size

| Grid Size | Observations | Moran's I (Target) | Moran's I (Residuals) | Local R² (Mean) | AICc |
|-----------|--------------|-------------------|----------------------|-----------------|------|
| 250m      | 1,663        | 0.6163           | 0.3222              | 0.45            | 2847 |
| 500m      | 446          | 0.2746           | 0.1026              | 0.52            | 891  |
| 750m      | 219          | 0.1809           | 0.0241              | 0.58            | 445  |
| 1000m     | 127          | 0.2176           | 0.0162              | 0.61            | 267  |

### 3.2 Key Findings

1. **Spatial Autocorrelation**: Decreases with larger grid sizes
2. **Model Fit**: Improves with coarser aggregation
3. **Coefficient Stability**: More stable at larger scales
4. **Computational Cost**: Increases exponentially with grid resolution

### 3.3 Optimal Grid Selection

**Decision Criteria:**
- **1000m Grid**: Best overall performance
  - Lowest residual spatial autocorrelation
  - Highest mean local R²
  - Most stable coefficients
  - Reasonable computational cost

## 4. MAUP Alignment and Interpretation

### 4.1 Scale Effects Demonstration

MGWR directly addresses MAUP by showing:

1. **Spatial Non-stationarity**: Coefficients vary across space
2. **Scale Dependence**: Different variables have different optimal scales
3. **Aggregation Effects**: How relationships change with grid size
4. **Information Loss**: Trade-off between detail and stability

### 4.2 Policy Implications

**Local Targeting:**
- High coefficient areas: Strong predictor effects
- Low coefficient areas: Weak or negative effects
- Spatial clusters: Policy intervention zones

**Scale Selection:**
- Fine grids (250-500m): Local planning, detailed analysis
- Coarse grids (750-1000m): Regional planning, policy analysis

## 5. Advantages and Limitations

### 5.1 Advantages

1. **Spatial Heterogeneity**: Captures local variations
2. **Scale Flexibility**: Variable-specific bandwidths
3. **Detailed Mapping**: Local coefficient surfaces
4. **MAUP Insights**: Direct scale effect analysis

### 5.2 Limitations

1. **Computational Cost**: Very slow for large datasets
2. **Numerical Instability**: Ill-conditioned matrices
3. **Interpretation Complexity**: Requires spatial expertise
4. **Sample Size Requirements**: Needs sufficient local observations

## 6. Implementation Recommendations

### 6.1 When to Use MGWR

- **Exploratory Analysis**: Understanding spatial patterns
- **Local Policy**: Spatial targeting needed
- **Research**: Detailed spatial analysis
- **Validation**: Checking global model assumptions

### 6.2 Best Practices

1. **Start Simple**: Begin with single-scale GWR
2. **Check Convergence**: Monitor backfitting iterations
3. **Validate Results**: Compare with global models
4. **Document Bandwidths**: Report selection criteria

### 6.3 Computational Considerations

```python
# For large datasets, consider:
# 1. Subsampling
sample_indices = np.random.choice(len(data), size=1000, replace=False)
data_sample = data.iloc[sample_indices]

# 2. Parallel processing
from joblib import Parallel, delayed

# 3. Alternative bandwidth selection
selector = Sel_BW(coords, y, X, multi=True, kernel='gaussian')
bws = selector.search(multi_bw_min=5)  # Larger minimum
```

## 7. Cross-City Application

### 7.1 Consistent Methodology

For applying MGWR to other cities:

1. **Same Features**: Use identical feature engineering
2. **Same Transforms**: Apply consistent transformations
3. **Same Grid Sizes**: Use comparable spatial scales
4. **Same Diagnostics**: Apply identical evaluation metrics

### 7.2 City-Specific Adaptations

```python
# City-specific parameters
city_params = {
    'bandwidth_min': 5,  # Adjust based on city size
    'kernel': 'gaussian',  # Consistent kernel
    'convergence_tol': 1e-6,  # Consistent tolerance
    'max_iterations': 200  # Consistent iterations
}
```

## 8. Future Research Directions

1. **Computational Efficiency**: Develop faster algorithms
2. **Temporal Extension**: Space-time MGWR
3. **Machine Learning**: ML-based bandwidth selection
4. **Uncertainty Quantification**: Confidence intervals for local coefficients

## 9. Conclusion

MGWR provides a powerful framework for analyzing MAUP effects by:
- Capturing spatial heterogeneity in relationships
- Allowing variable-specific spatial scales
- Providing detailed local coefficient maps
- Demonstrating scale effects on relationships

While computationally intensive, MGWR offers unique insights into spatial patterns that are essential for understanding the scale effects inherent in the Modifiable Areal Unit Problem.

**Optimal Grid Recommendation**: 1000m provides the best balance of model fit, coefficient stability, and computational feasibility for policy-relevant analysis.
