"""
Utility functions for Customer Segmentation application.
"""

import streamlit as st
import pandas as pd
import numpy as np
from typing import Optional, List
import warnings

warnings.filterwarnings('ignore')

def load_data(uploaded_file) -> Optional[pd.DataFrame]:
    """
    Load CSV data from uploaded file with error handling.
    
    Args:
        uploaded_file: Streamlit uploaded file object
        
    Returns:
        pandas DataFrame if successful, None if failed
    """
    try:
        if uploaded_file is not None:
            # Read CSV file
            df = pd.read_csv(uploaded_file)
            
            # Basic validation
            if df.empty:
                st.error("❌ The uploaded file is empty. Please upload a file with data.")
                return None
                
            return df
        else:
            return None
    except Exception as e:
        st.error(f"❌ Error loading file: {str(e)}")
        return None

def get_numerical_columns(df: pd.DataFrame) -> List[str]:
    """
    Get list of numerical columns from DataFrame.
    
    Args:
        df: pandas DataFrame
        
    Returns:
        List of numerical column names
    """
    return df.select_dtypes(include=[np.number]).columns.tolist()

def validate_clustering_data(df: pd.DataFrame, features: List[str], n_clusters: int) -> bool:
    """
    Validate clustering parameters.
    
    Args:
        df: pandas DataFrame
        features: List of selected features
        n_clusters: Number of clusters
        
    Returns:
        True if valid, False otherwise
    """
    if df is None or df.empty:
        st.error("❌ No data available for clustering.")
        return False
    
    if not features or len(features) < 1:
        st.error("❌ Please select at least 1 feature for clustering.")
        return False
    
    if n_clusters < 2 or n_clusters > 10:
        st.error("❌ Number of clusters must be between 2 and 10.")
        return False
    
    # Check if selected features exist in DataFrame
    missing_features = [f for f in features if f not in df.columns]
    if missing_features:
        st.error(f"❌ Features not found in data: {missing_features}")
        return False
    
    return True 