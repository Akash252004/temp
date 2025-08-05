"""
ARCHIVED: Original monolithic app.py file
This file contains the original single-file implementation for reference.
Replaced by modular structure in src/ directory.

Date: 2024-01-15
Reason: Refactored into modular components for better maintainability
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score
import warnings
from typing import Optional, Tuple, List

# Configure warnings
warnings.filterwarnings('ignore')

# Set page configuration
st.set_page_config(
    page_title="Customer Segmentation using KMeans Clustering",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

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

def perform_clustering(df: pd.DataFrame, features: List[str], n_clusters: int) -> Tuple[pd.DataFrame, KMeans, StandardScaler]:
    """
    Perform KMeans clustering on selected features.
    
    Args:
        df: pandas DataFrame
        features: List of feature column names
        n_clusters: Number of clusters
        
    Returns:
        Tuple of (DataFrame with cluster labels, KMeans model, StandardScaler)
    """
    # Select features for clustering
    X = df[features].copy()
    
    # Scale the features
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    # Perform KMeans clustering
    kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
    cluster_labels = kmeans.fit_predict(X_scaled)
    
    # Add cluster labels to DataFrame
    df_with_clusters = df.copy()
    df_with_clusters['Cluster'] = cluster_labels
    
    return df_with_clusters, kmeans, scaler

def create_cluster_distribution_plot(df: pd.DataFrame) -> None:
    """
    Create bar chart showing distribution of customers across clusters.
    
    Args:
        df: pandas DataFrame with cluster labels
    """
    st.subheader("📊 Cluster Distribution")
    
    cluster_counts = df['Cluster'].value_counts().sort_index()
    
    # Create a more visually appealing bar chart
    fig = px.bar(
        x=[f"Cluster {i}" for i in cluster_counts.index],
        y=cluster_counts.values,
        title="Distribution of Customers Across Clusters",
        labels={'x': 'Cluster', 'y': 'Number of Customers'},
        color=cluster_counts.values,  # Color bars by count
        color_continuous_scale='viridis',  # Use viridis color scale
        text=cluster_counts.values  # Show count values on bars
    )
    
    # Update layout for better appearance
    fig.update_layout(
        title_font_size=20,
        title_x=0.5,
        xaxis_title_font_size=14,
        yaxis_title_font_size=14,
        showlegend=False,
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)'
    )
    
    # Update bar appearance
    fig.update_traces(
        textposition='outside',
        textfont_size=12,
        marker_line_color='white',
        marker_line_width=1
    )
    
    st.plotly_chart(fig, use_container_width=True)

def create_scatter_plot(df: pd.DataFrame, features: List[str], kmeans_model: KMeans, scaler: StandardScaler) -> None:
    """
    Create 2D scatter plot with cluster visualization.
    
    Args:
        df: pandas DataFrame with cluster labels
        features: List of feature names
        kmeans_model: Fitted KMeans model
        scaler: Fitted StandardScaler
    """
    st.subheader("🎯 Cluster Visualization (2D)")
    
    # Validate features list
    if not features or len(features) < 2:
        st.error("❌ Please select at least 2 features for 2D visualization.")
        return
    
    # Create scatter plot with modern design
    fig = px.scatter(
        df,
        x=features[0],
        y=features[1],
        color='Cluster',
        title="Customer Segmentation Analysis",
        labels={features[0]: features[0], features[1]: features[1]},
        color_discrete_sequence=['#2E86AB', '#A23B72', '#F18F01', '#C73E1D', '#6A994E'],  # Modern color palette
        opacity=0.85
    )
    
    # Add centroids with elegant styling
    centroids_scaled = kmeans_model.cluster_centers_
    centroids_original = scaler.inverse_transform(centroids_scaled)
    
    fig.add_trace(
        go.Scatter(
            x=centroids_original[:, 0],
            y=centroids_original[:, 1],
            mode='markers+text',
            marker=dict(
                symbol='diamond',
                size=18,
                color='#1A1A1A',
                line=dict(width=3, color='white')
            ),
            text=[f'C{i}' for i in range(len(centroids_original))],
            textposition='middle center',
            textfont=dict(size=14, color='white', family='Arial Black'),
            name='Centroids',
            showlegend=True
        )
    )
    
    # Modern layout design
    fig.update_layout(
        title=dict(
            text="Customer Segmentation Analysis",
            x=0.5,
            font=dict(size=20, color='#2C3E50', family='Arial Black'),
            y=0.95
        ),
        plot_bgcolor='#F8F9FA',  # Light modern background
        paper_bgcolor='white',
        legend_title_font_size=16,
        legend_font_size=12,
        legend=dict(
            bgcolor='rgba(255,255,255,0.95)',
            bordercolor='#E9ECEF',
            borderwidth=2,
            x=0.02,
            y=0.98,
            yanchor='top'
        ),
        margin=dict(l=60, r=60, t=100, b=60),
        xaxis=dict(
            showgrid=True,
            gridwidth=1,
            gridcolor='#E9ECEF',
            zeroline=True,
            zerolinecolor='#6C757D',
            zerolinewidth=2,
            showline=True,
            linewidth=2,
            linecolor='#495057',
            title_font=dict(size=16, color='#2C3E50', family='Arial'),
            tickfont=dict(size=12, color='#495057'),
            tickmode='auto',
            nticks=8,
            mirror=True,
            showspikes=True,
            spikecolor='#6C757D',
            spikethickness=1
        ),
        yaxis=dict(
            showgrid=True,
            gridwidth=1,
            gridcolor='#E9ECEF',
            zeroline=True,
            zerolinecolor='#6C757D',
            zerolinewidth=2,
            showline=True,
            linewidth=2,
            linecolor='#495057',
            title_font=dict(size=16, color='#2C3E50', family='Arial'),
            tickfont=dict(size=12, color='#495057'),
            tickmode='auto',
            nticks=8,
            mirror=True,
            showspikes=True,
            spikethickness=1
        )
    )
    
    # Update scatter points for neat appearance
    fig.update_traces(
        marker=dict(
            size=10,  # Slightly larger for better visibility
            line=dict(width=1.5, color='white'),
            opacity=0.9
        ),
        selector=dict(type='scatter')
    )
    
    st.plotly_chart(fig, use_container_width=True)

def display_cluster_interpretations(df: pd.DataFrame, features: List[str]) -> None:
    """
    Display cluster interpretations and details.
    
    Args:
        df: pandas DataFrame with cluster labels
        features: List of feature names
    """
    st.subheader("📋 Cluster Interpretations and Details")
    
    # Validate features list
    if not features:
        st.error("❌ No features selected. Please select features for clustering.")
        return
    
    # Calculate cluster statistics
    cluster_stats = df.groupby('Cluster')[features].agg(['mean', 'count']).round(2)
    
    # Create interpretations
    interpretations = {
        0: "Low Income, Low Spending",
        1: "High Income, High Spending", 
        2: "Medium Income, Medium Spending",
        3: "Low Income, High Spending",
        4: "High Income, Low Spending"
    }
    
    for cluster_id in sorted(df['Cluster'].unique()):
        cluster_data = df[df['Cluster'] == cluster_id]
        
        # Get interpretation (cycle through available interpretations)
        interpretation_key = cluster_id % len(interpretations)
        interpretation = interpretations[interpretation_key]
        
        # Calculate cluster characteristics for all features
        feature_means = {}
        for feature in features:
            feature_means[feature] = cluster_data[feature].mean()
        
        st.write(f"**Cluster {cluster_id}** - {interpretation}")
        for feature in features:
            st.write(f"Average {feature}: {feature_means[feature]:.2f}")
        st.write(f"Number of customers: {len(cluster_data)}")
        
        with st.expander(f"View Cluster {cluster_id} Details"):
            st.dataframe(cluster_data, use_container_width=True)
        
        st.markdown("---")

def main():
    """
    Main function to run the Streamlit application.
    """
    # Initialize session state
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
    
    # Application title
    st.title("🎯 Customer Segmentation using KMeans Clustering")
    st.markdown("---")
    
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
    
    # Main content area
    if uploaded_file is not None:
        # Load data
        df = load_data(uploaded_file)
        
        if df is not None:
            st.success(f"✅ Successfully loaded data with {df.shape[0]} rows and {df.shape[1]} columns!")
            
            # Display uploaded data preview
            st.subheader("📋 Uploaded Data Preview")
            st.dataframe(df.head(), use_container_width=True)
            
            # Sidebar for controls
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
                    value=st.session_state.n_clusters,
                    help="Select the number of clusters for KMeans algorithm"
                )
                
                # Update session state
                st.session_state.n_clusters = n_clusters
                st.session_state.selected_features = selected_features
                
                # Clustering button
                if st.sidebar.button("🚀 Start Clustering", type="primary"):
                    if len(selected_features) >= 1:
                        with st.spinner("Performing clustering analysis..."):
                            # Perform clustering
                            df_clustered, kmeans_model, scaler = perform_clustering(
                                df, selected_features, n_clusters
                            )
                            
                            # Store results in session state
                            st.session_state.df_clustered = df_clustered
                            st.session_state.kmeans_model = kmeans_model
                            st.session_state.scaler = scaler
                            st.session_state.clustering_done = True
                            
                            st.success(f"✅ Clustering completed! Data segmented into {n_clusters} clusters.")
                            
                    else:
                        st.error("❌ Please select at least 1 feature for clustering.")
                
                # Show results if clustering is done
                if st.session_state.clustering_done and st.session_state.df_clustered is not None:
                    # Validate that we have the required data
                    if (st.session_state.selected_features is None or 
                        len(st.session_state.selected_features) < 1 or
                        st.session_state.kmeans_model is None or
                        st.session_state.scaler is None):
                        st.error("❌ Clustering data is incomplete. Please re-run the clustering.")
                        st.session_state.clustering_done = False
                    else:
                        st.sidebar.subheader("📊 Results Navigation")
                        result_view = st.sidebar.selectbox(
                            "Choose visualization:",
                            ["Cluster Distribution", "Scatter Plot", "Cluster Details"]
                        )
                        
                        if result_view == "Cluster Distribution":
                            create_cluster_distribution_plot(st.session_state.df_clustered)
                            
                        elif result_view == "Scatter Plot":
                            create_scatter_plot(
                                st.session_state.df_clustered, 
                                st.session_state.selected_features, 
                                st.session_state.kmeans_model, 
                                st.session_state.scaler
                            )
                            
                        elif result_view == "Cluster Details":
                            display_cluster_interpretations(
                                st.session_state.df_clustered, 
                                st.session_state.selected_features
                            )
                            
            else:
                st.error("❌ No numerical columns found. Please upload a file with at least 1 numerical column.")
                
    else:
        # Reset session state when no file is uploaded
        st.session_state.clustering_done = False
        st.session_state.df_clustered = None
        st.session_state.kmeans_model = None
        st.session_state.scaler = None
        st.session_state.selected_features = None

if __name__ == "__main__":
    main() 