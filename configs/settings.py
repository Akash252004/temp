"""
Application settings and configuration for Customer Segmentation.
"""

# Application Settings
APP_NAME = "Customer Segmentation using KMeans Clustering"
APP_VERSION = "1.0.0"
APP_DESCRIPTION = "Interactive customer segmentation analysis with KMeans clustering"

# File Upload Settings
UPLOAD_CONFIG = {
    'allowed_types': ['csv'],
    'max_file_size': 200,  # MB
    'help_text': "Upload a CSV file with customer data"
}

# Clustering Algorithm Settings
KMEANS_CONFIG = {
    'random_state': 42,
    'n_init': 10,
    'max_iter': 300,
    'tol': 1e-4
}

# Feature Selection Settings
FEATURE_CONFIG = {
    'min_features': 1,
    'max_features': None,  # No limit
    'default_features': 2
}

# Visualization Settings
PLOT_CONFIG = {
    'figure_width': 800,
    'figure_height': 600,
    'dpi': 100,
    'theme': 'plotly_white'
}

# Color Schemes
COLOR_SCHEMES = {
    'primary': ['#2E86AB', '#A23B72', '#F18F01', '#C73E1D', '#6A994E'],
    'secondary': ['#636EFA', '#EF553B', '#00CC96', '#AB63FA', '#FFA15A'],
    'accent': ['#1A1A1A', '#495057', '#6C757D', '#ADB5BD', '#E9ECEF']
}

# Layout Settings
LAYOUT_SETTINGS = {
    'sidebar_width': 300,
    'main_width': 800,
    'column_gap': 20,
    'row_gap': 20
}

# Performance Settings
PERFORMANCE_CONFIG = {
    'max_data_size': 10000,  # Maximum rows for processing
    'cache_timeout': 3600,   # Cache timeout in seconds
    'enable_caching': True
}

# Export Settings
EXPORT_CONFIG = {
    'formats': ['csv', 'xlsx', 'json'],
    'include_clusters': True,
    'include_metrics': True
} 