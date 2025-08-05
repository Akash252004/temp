"""
Visualization functions for Customer Segmentation application.
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from typing import List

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
        # Add a subtle border around the entire plot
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
            nticks=8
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
            nticks=8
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
    
    # Add a subtle border around the entire figure
    fig.update_layout(
        # Add a container with border
        plot_bgcolor='white',
        paper_bgcolor='white',
        # Add subtle shadow effect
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
            # Add border styling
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
            # Add border styling
            mirror=True,
            showspikes=True,
            spikecolor='#6C757D',
            spikethickness=1
        )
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

def create_metrics_dashboard(df: pd.DataFrame, features: List[str], kmeans_model: KMeans, scaler: StandardScaler) -> None:
    """
    Create a metrics dashboard showing clustering performance.
    
    Args:
        df: pandas DataFrame with cluster labels
        features: List of feature names
        kmeans_model: Fitted KMeans model
        scaler: Fitted StandardScaler
    """
    st.subheader("📈 Clustering Performance Metrics")
    
    from clustering import calculate_cluster_metrics
    
    metrics = calculate_cluster_metrics(df, features, kmeans_model, scaler)
    
    # Display metrics in columns
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Silhouette Score", f"{metrics['silhouette_score']:.3f}")
    
    with col2:
        st.metric("Inertia", f"{metrics['inertia']:.2f}")
    
    with col3:
        st.metric("Number of Clusters", metrics['n_clusters'])
    
    # Display cluster sizes
    st.subheader("📊 Cluster Sizes")
    cluster_sizes_df = pd.DataFrame(list(metrics['cluster_sizes'].items()), 
                                   columns=['Cluster', 'Size'])
    st.dataframe(cluster_sizes_df, use_container_width=True) 