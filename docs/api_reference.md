# API Reference

## 📚 Module Documentation

### Core Modules

#### `src/app.py`
Main application entry point.

**Functions:**
- `main()`: Main application function

#### `src/utils.py`
Utility functions for data handling.

**Functions:**
- `load_data(uploaded_file)`: Load CSV data with error handling
- `get_numerical_columns(df)`: Extract numerical columns from DataFrame
- `validate_clustering_data(df, features, n_clusters)`: Validate clustering parameters

#### `src/clustering.py`
KMeans clustering functionality.

**Functions:**
- `perform_clustering(df, features, n_clusters)`: Perform KMeans clustering
- `calculate_cluster_metrics(df, features, kmeans_model, scaler)`: Calculate clustering metrics
- `get_cluster_interpretations(df, features)`: Generate cluster interpretations

#### `src/visualizations.py`
Plotting and visualization functions.

**Functions:**
- `create_cluster_distribution_plot(df)`: Create cluster distribution bar chart
- `create_scatter_plot(df, features, kmeans_model, scaler)`: Create 2D scatter plot
- `display_cluster_interpretations(df, features)`: Display cluster details
- `create_metrics_dashboard(df, features, kmeans_model, scaler)`: Create metrics dashboard

#### `src/analysis.py`
Advanced data analysis functions.

**Functions:**
- `analyze_data_distribution(df, features)`: Analyze feature distributions
- `analyze_correlations(df, features)`: Analyze feature correlations
- `analyze_cluster_characteristics(df, features)`: Analyze cluster characteristics
- `generate_cluster_report(df, features)`: Generate comprehensive report
- `display_cluster_report(report)`: Display cluster analysis report

#### `src/ui_components.py`
User interface components.

**Functions:**
- `create_file_upload_section()`: Create centered file upload
- `create_sidebar_controls(df)`: Create sidebar controls
- `create_data_preview_section(df)`: Create data preview
- `create_clustering_button(selected_features, n_clusters)`: Create clustering button
- `create_results_navigation()`: Create results navigation
- `create_session_state()`: Initialize session state
- `reset_session_state()`: Reset session state
- `validate_clustering_session_state()`: Validate session state

### Configuration Modules

#### `src/config.py`
Application configuration settings.

**Constants:**
- `PAGE_CONFIG`: Page configuration
- `COLOR_PALETTES`: Color schemes
- `CLUSTERING_CONFIG`: Clustering settings
- `VISUALIZATION_CONFIG`: Visualization settings
- `LAYOUT_CONFIG`: Layout settings
- `BACKGROUND_COLORS`: Background colors
- `BORDER_COLORS`: Border colors
- `TEXT_COLORS`: Text colors
- `FONTS`: Font families
- `SESSION_KEYS`: Session state keys
- `ERROR_MESSAGES`: Error messages
- `SUCCESS_MESSAGES`: Success messages
- `INFO_MESSAGES`: Info messages

#### `configs/settings.py`
Application settings and configuration.

**Constants:**
- `APP_NAME`: Application name
- `APP_VERSION`: Application version
- `UPLOAD_CONFIG`: File upload settings
- `KMEANS_CONFIG`: KMeans algorithm settings
- `FEATURE_CONFIG`: Feature selection settings
- `PLOT_CONFIG`: Plotting settings
- `COLOR_SCHEMES`: Color schemes
- `LAYOUT_SETTINGS`: Layout settings
- `PERFORMANCE_CONFIG`: Performance settings
- `EXPORT_CONFIG`: Export settings

#### `configs/validation.py`
Data validation rules and configurations.

**Constants:**
- `DATA_TYPES`: Data type definitions
- `COLUMN_PATTERNS`: Column name patterns
- `VALIDATION_RULES`: Validation rules
- `QUALITY_CHECKS`: Data quality checks
- `ERROR_MESSAGES`: Error messages
- `WARNING_MESSAGES`: Warning messages
- `SUCCESS_MESSAGES`: Success messages

## 🔧 Function Parameters

### Data Loading
```python
def load_data(uploaded_file) -> Optional[pd.DataFrame]:
    """
    Args:
        uploaded_file: Streamlit uploaded file object
        
    Returns:
        pandas DataFrame if successful, None if failed
    """
```

### Clustering
```python
def perform_clustering(df: pd.DataFrame, features: List[str], n_clusters: int) -> Tuple[pd.DataFrame, KMeans, StandardScaler]:
    """
    Args:
        df: pandas DataFrame
        features: List of feature column names
        n_clusters: Number of clusters
        
    Returns:
        Tuple of (DataFrame with cluster labels, KMeans model, StandardScaler)
    """
```

### Visualization
```python
def create_scatter_plot(df: pd.DataFrame, features: List[str], kmeans_model: KMeans, scaler: StandardScaler) -> None:
    """
    Args:
        df: pandas DataFrame with cluster labels
        features: List of feature names
        kmeans_model: Fitted KMeans model
        scaler: Fitted StandardScaler
    """
```

## 📊 Data Structures

### Session State
```python
session_state = {
    'clustering_done': bool,
    'df_clustered': pd.DataFrame,
    'kmeans_model': KMeans,
    'scaler': StandardScaler,
    'selected_features': List[str],
    'n_clusters': int
}
```

### Cluster Metrics
```python
metrics = {
    'silhouette_score': float,
    'inertia': float,
    'cluster_sizes': dict,
    'cluster_means': dict,
    'n_clusters': int
}
```

### Cluster Report
```python
report = {
    'total_customers': int,
    'num_clusters': int,
    'cluster_sizes': dict,
    'feature_analysis': dict,
    'cluster_profiles': dict
}
```

## 🎨 Customization

### Colors
```python
# Primary color scheme
COLOR_SCHEMES['primary'] = ['#2E86AB', '#A23B72', '#F18F01', '#C73E1D', '#6A994E']

# Secondary color scheme
COLOR_SCHEMES['secondary'] = ['#636EFA', '#EF553B', '#00CC96', '#AB63FA', '#FFA15A']
```

### Layout
```python
# Page configuration
PAGE_CONFIG = {
    'page_title': "Customer Segmentation using KMeans Clustering",
    'page_icon': "🎯",
    'layout': "wide",
    'initial_sidebar_state': "expanded"
}
```

### Validation Rules
```python
# Clustering parameters
VALIDATION_RULES = {
    'min_age': 0,
    'max_age': 120,
    'min_income': 0,
    'max_income': 1000000,
    'min_spending_score': 0,
    'max_spending_score': 100
}
```

## 🔄 Extending the Application

### Adding New Visualizations
1. Create function in `src/visualizations.py`
2. Add to navigation in `src/ui_components.py`
3. Import and call in `src/app.py`

### Adding New Analysis
1. Create function in `src/analysis.py`
2. Add to navigation options
3. Update main application logic

### Customizing Validation
1. Modify rules in `configs/validation.py`
2. Update validation functions in `src/utils.py`
3. Test with sample data

## 🐛 Error Handling

### Common Error Types
- **FileUploadError**: Invalid file format or size
- **DataValidationError**: Invalid data structure or content
- **ClusteringError**: Invalid clustering parameters
- **VisualizationError**: Invalid visualization parameters

### Error Messages
```python
ERROR_MESSAGES = {
    'invalid_file_type': "❌ Invalid file type. Please upload a CSV file.",
    'file_too_large': "❌ File size exceeds maximum limit of 200MB.",
    'empty_file': "❌ The uploaded file is empty.",
    'missing_required_columns': "❌ Missing required columns: {}",
    'invalid_data_types': "❌ Invalid data types for columns: {}"
}
```

## 📈 Performance Optimization

### Caching
```python
PERFORMANCE_CONFIG = {
    'max_data_size': 10000,
    'cache_timeout': 3600,
    'enable_caching': True
}
```

### Memory Management
- Use `@st.cache_data` for expensive computations
- Clear session state when appropriate
- Limit data size for large datasets

## 🔒 Security Considerations

### File Upload
- Validate file type and size
- Sanitize file names
- Handle malicious files

### Data Privacy
- Don't log sensitive data
- Clear session state on logout
- Validate user inputs

---

**For more information, see the user guide and troubleshooting sections.** 