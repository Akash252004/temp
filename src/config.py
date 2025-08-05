"""
Configuration settings for Customer Segmentation application.
"""

# Page Configuration
PAGE_CONFIG = {
    'page_title': "Customer Segmentation using KMeans Clustering",
    'page_icon': "🎯",
    'layout': "wide",
    'initial_sidebar_state': "expanded"
}

# Color Palettes
COLOR_PALETTES = {
    'scatter': ['#2E86AB', '#A23B72', '#F18F01', '#C73E1D', '#6A994E'],
    'bar': 'viridis',
    'centroids': '#1A1A1A'
}

# Clustering Settings
CLUSTERING_CONFIG = {
    'min_clusters': 2,
    'max_clusters': 10,
    'default_clusters': 3,
    'random_state': 42,
    'n_init': 10
}

# Visualization Settings
VISUALIZATION_CONFIG = {
    'scatter_point_size': 10,
    'centroid_size': 18,
    'opacity': 0.85,
    'border_width': 1.5,
    'title_font_size': 20,
    'axis_font_size': 16,
    'tick_font_size': 12
}

# Layout Settings
LAYOUT_CONFIG = {
    'margin_left': 60,
    'margin_right': 60,
    'margin_top': 100,
    'margin_bottom': 60,
    'title_y_position': 0.95,
    'legend_x_position': 0.02,
    'legend_y_position': 0.98
}

# Background Colors
BACKGROUND_COLORS = {
    'plot': '#F8F9FA',
    'paper': 'white',
    'legend': 'rgba(255,255,255,0.95)',
    'grid': '#E9ECEF'
}

# Border Colors
BORDER_COLORS = {
    'axis': '#495057',
    'legend': '#E9ECEF',
    'zero_line': '#6C757D'
}

# Text Colors
TEXT_COLORS = {
    'title': '#2C3E50',
    'axis': '#2C3E50',
    'ticks': '#495057',
    'centroid_text': 'white'
}

# Font Families
FONTS = {
    'title': 'Arial Black',
    'axis': 'Arial',
    'centroid': 'Arial Black'
}

# Session State Keys
SESSION_KEYS = {
    'clustering_done': 'clustering_done',
    'df_clustered': 'df_clustered',
    'kmeans_model': 'kmeans_model',
    'scaler': 'scaler',
    'selected_features': 'selected_features',
    'n_clusters': 'n_clusters'
}

# Error Messages
ERROR_MESSAGES = {
    'no_file': "❌ The uploaded file is empty. Please upload a file with data.",
    'file_error': "❌ Error loading file: {}",
    'no_numerical': "❌ No numerical columns found. Please upload a file with at least 1 numerical column.",
    'no_features': "❌ Please select at least 1 feature for clustering.",
    'invalid_features': "❌ Please select at least 2 features for 2D visualization.",
    'incomplete_data': "❌ Clustering data is incomplete. Please re-run the clustering."
}

# Success Messages
SUCCESS_MESSAGES = {
    'data_loaded': "✅ Successfully loaded data with {} rows and {} columns!",
    'clustering_complete': "✅ Clustering completed! Data segmented into {} clusters."
}

# Info Messages
INFO_MESSAGES = {
    'upload_prompt': "ℹ️ Please upload a CSV file to begin customer segmentation analysis."
} 