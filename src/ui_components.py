"""
UI Components for Customer Segmentation application.
"""

import streamlit as st
import pandas as pd
from typing import List, Optional
from utils import get_numerical_columns, validate_clustering_data

def create_file_upload_section() -> Optional[pd.DataFrame]:
    """
    Create the centered file upload section.
    
    Returns:
        Uploaded file object or None
    """
    # Center the file upload in the main area
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("### 📁 Upload Your Data")
        uploaded_file = st.file_uploader(
            "Choose a CSV file",
            type=['csv'],
            help="Upload a CSV file with customer data"
        )
        
        if uploaded_file is None:
            st.info("ℹ️ Please upload a CSV file to begin customer segmentation analysis.")
            return None
    
    return uploaded_file

def create_sidebar_controls(df: pd.DataFrame) -> tuple:
    """
    Create sidebar controls for clustering parameters.
    
    Args:
        df: pandas DataFrame
        
    Returns:
        Tuple of (selected_features, n_clusters)
    """
    st.sidebar.header("⚙️ Clustering Parameters")
    
    # Get numerical columns for feature selection
    numerical_cols = get_numerical_columns(df)
    
    if len(numerical_cols) >= 1:
        # Feature selection - no limit on number of features
        st.sidebar.subheader("🔍 Feature Selection")
        selected_features = st.sidebar.multiselect(
            "Select features for clustering:",
            options=numerical_cols,
            default=numerical_cols[:2] if len(numerical_cols) >= 2 else numerical_cols,
            help="Choose numerical features for clustering analysis"
        )
        
        # Number of clusters selection
        n_clusters = st.sidebar.slider(
            "Number of Clusters (K):",
            min_value=2,
            max_value=10,
            value=3,
            help="Select the number of clusters for KMeans algorithm"
        )
        
        return selected_features, n_clusters
    else:
        st.error("❌ No numerical columns found. Please upload a file with at least 1 numerical column.")
        return [], 3

def create_data_preview_section(df: pd.DataFrame) -> None:
    """
    Create the data preview section.
    
    Args:
        df: pandas DataFrame
    """
    st.success(f"✅ Successfully loaded data with {df.shape[0]} rows and {df.shape[1]} columns!")
    
    # Display uploaded data preview
    st.subheader("📋 Uploaded Data Preview")
    st.dataframe(df.head(), use_container_width=True)

def create_clustering_button(selected_features: List[str], n_clusters: int) -> bool:
    """
    Create the clustering button and handle validation.
    
    Args:
        selected_features: List of selected features
        n_clusters: Number of clusters
        
    Returns:
        True if clustering should proceed, False otherwise
    """
    if st.sidebar.button("🚀 Start Clustering", type="primary"):
        if len(selected_features) >= 1:
            return True
        else:
            st.error("❌ Please select at least 1 feature for clustering.")
            return False
    return False

def create_results_navigation() -> str:
    """
    Create the results navigation section in sidebar.
    
    Returns:
        Selected view option
    """
    st.sidebar.subheader("📊 Results Navigation")
    result_view = st.sidebar.selectbox(
        "Choose visualization:",
        ["Cluster Distribution", "Scatter Plot", "Cluster Details", "Performance Metrics", 
         "Data Analysis", "Cluster Analysis", "Cluster Report"]
    )
    return result_view

def create_session_state():
    """
    Initialize session state variables.
    """
    if 'clustering_done' not in st.session_state:
        st.session_state.clustering_done = False
    if 'df_clustered' not in st.session_state:
        st.session_state.df_clustered = None
    if 'kmeans_model' not in st.session_state:
        st.session_state.kmeans_model = None
    if 'scaler' not in st.session_state:
        st.session_state.scaler = None
    if 'selected_features' not in st.session_state:
        st.session_state.selected_features = None
    if 'n_clusters' not in st.session_state:
        st.session_state.n_clusters = 3

def reset_session_state():
    """
    Reset session state when no file is uploaded.
    """
    st.session_state.clustering_done = False
    st.session_state.df_clustered = None
    st.session_state.kmeans_model = None
    st.session_state.scaler = None
    st.session_state.selected_features = None

def validate_clustering_session_state() -> bool:
    """
    Validate that all required clustering data is present in session state.
    
    Returns:
        True if valid, False otherwise
    """
    if (st.session_state.selected_features is None or 
        len(st.session_state.selected_features) < 1 or
        st.session_state.kmeans_model is None or
        st.session_state.scaler is None):
        st.error("❌ Clustering data is incomplete. Please re-run the clustering.")
        st.session_state.clustering_done = False
        return False
    return True 