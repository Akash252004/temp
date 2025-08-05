"""
Data analysis functionality for Customer Segmentation application.
"""

import streamlit as st
import pandas as pd
import numpy as np
from typing import List, Dict, Any
import plotly.express as px
import plotly.graph_objects as go

def analyze_data_distribution(df: pd.DataFrame, features: List[str]) -> None:
    """
    Analyze and display data distribution for selected features.
    
    Args:
        df: pandas DataFrame
        features: List of feature names
    """
    st.subheader("📊 Data Distribution Analysis")
    
    if not features:
        st.warning("⚠️ No features selected for analysis.")
        return
    
    # Create distribution plots for each feature
    for feature in features:
        with st.expander(f"Distribution of {feature}"):
            col1, col2 = st.columns(2)
            
            with col1:
                # Histogram
                fig_hist = px.histogram(
                    df, 
                    x=feature,
                    title=f"Histogram of {feature}",
                    nbins=20,
                    color_discrete_sequence=['#2E86AB']
                )
                fig_hist.update_layout(
                    title_font_size=16,
                    plot_bgcolor='white',
                    paper_bgcolor='white'
                )
                st.plotly_chart(fig_hist, use_container_width=True)
            
            with col2:
                # Box plot
                fig_box = px.box(
                    df, 
                    y=feature,
                    title=f"Box Plot of {feature}",
                    color_discrete_sequence=['#A23B72']
                )
                fig_box.update_layout(
                    title_font_size=16,
                    plot_bgcolor='white',
                    paper_bgcolor='white'
                )
                st.plotly_chart(fig_box, use_container_width=True)
            
            # Summary statistics
            st.write(f"**Summary Statistics for {feature}:**")
            stats = df[feature].describe()
            st.dataframe(stats.to_frame(), use_container_width=True)

def analyze_correlations(df: pd.DataFrame, features: List[str]) -> None:
    """
    Analyze correlations between numerical features.
    
    Args:
        df: pandas DataFrame
        features: List of feature names
    """
    st.subheader("🔗 Correlation Analysis")
    
    if len(features) < 2:
        st.warning("⚠️ Need at least 2 features for correlation analysis.")
        return
    
    # Calculate correlation matrix
    correlation_matrix = df[features].corr()
    
    # Create correlation heatmap
    fig = px.imshow(
        correlation_matrix,
        title="Feature Correlation Matrix",
        color_continuous_scale='RdBu',
        aspect='auto'
    )
    
    fig.update_layout(
        title_font_size=16,
        plot_bgcolor='white',
        paper_bgcolor='white'
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Display correlation table
    st.write("**Correlation Values:**")
    st.dataframe(correlation_matrix.round(3), use_container_width=True)

def analyze_cluster_characteristics(df: pd.DataFrame, features: List[str]) -> None:
    """
    Analyze characteristics of each cluster.
    
    Args:
        df: pandas DataFrame with cluster labels
        features: List of feature names
    """
    st.subheader("🎯 Cluster Characteristics Analysis")
    
    if 'Cluster' not in df.columns:
        st.warning("⚠️ No clustering has been performed yet.")
        return
    
    # Create cluster comparison plots
    for feature in features:
        with st.expander(f"Cluster Comparison - {feature}"):
            # Box plot by cluster
            fig = px.box(
                df,
                x='Cluster',
                y=feature,
                title=f"{feature} Distribution by Cluster",
                color='Cluster',
                color_discrete_sequence=['#2E86AB', '#A23B72', '#F18F01', '#C73E1D', '#6A994E']
            )
            
            fig.update_layout(
                title_font_size=16,
                plot_bgcolor='white',
                paper_bgcolor='white'
            )
            
            st.plotly_chart(fig, use_container_width=True)
            
            # Summary statistics by cluster
            cluster_stats = df.groupby('Cluster')[feature].agg(['mean', 'std', 'min', 'max']).round(2)
            st.write(f"**{feature} Statistics by Cluster:**")
            st.dataframe(cluster_stats, use_container_width=True)

def generate_cluster_report(df: pd.DataFrame, features: List[str]) -> Dict[str, Any]:
    """
    Generate a comprehensive cluster analysis report.
    
    Args:
        df: pandas DataFrame with cluster labels
        features: List of feature names
        
    Returns:
        Dictionary containing report data
    """
    if 'Cluster' not in df.columns:
        return {}
    
    report = {
        'total_customers': len(df),
        'num_clusters': df['Cluster'].nunique(),
        'cluster_sizes': df['Cluster'].value_counts().sort_index().to_dict(),
        'feature_analysis': {},
        'cluster_profiles': {}
    }
    
    # Analyze each feature
    for feature in features:
        feature_stats = df.groupby('Cluster')[feature].agg(['mean', 'std', 'min', 'max']).round(2)
        report['feature_analysis'][feature] = feature_stats.to_dict()
    
    # Create cluster profiles
    for cluster_id in sorted(df['Cluster'].unique()):
        cluster_data = df[df['Cluster'] == cluster_id]
        profile = {
            'size': len(cluster_data),
            'percentage': round(len(cluster_data) / len(df) * 100, 2),
            'feature_means': {}
        }
        
        for feature in features:
            profile['feature_means'][feature] = cluster_data[feature].mean()
        
        report['cluster_profiles'][f'Cluster_{cluster_id}'] = profile
    
    return report

def display_cluster_report(report: Dict[str, Any]) -> None:
    """
    Display the cluster analysis report.
    
    Args:
        report: Dictionary containing report data
    """
    if not report:
        st.warning("⚠️ No clustering data available for report generation.")
        return
    
    st.subheader("📋 Cluster Analysis Report")
    
    # Overview
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Customers", report['total_customers'])
    with col2:
        st.metric("Number of Clusters", report['num_clusters'])
    with col3:
        avg_cluster_size = report['total_customers'] / report['num_clusters']
        st.metric("Average Cluster Size", f"{avg_cluster_size:.1f}")
    
    # Cluster sizes
    st.write("**Cluster Distribution:**")
    cluster_sizes_df = pd.DataFrame(list(report['cluster_sizes'].items()), 
                                   columns=['Cluster', 'Size'])
    st.dataframe(cluster_sizes_df, use_container_width=True)
    
    # Cluster profiles
    st.write("**Cluster Profiles:**")
    for cluster_name, profile in report['cluster_profiles'].items():
        with st.expander(f"{cluster_name} - {profile['size']} customers ({profile['percentage']}%)"):
            st.write(f"**Size:** {profile['size']} customers")
            st.write(f"**Percentage:** {profile['percentage']}%")
            st.write("**Feature Averages:**")
            for feature, mean_value in profile['feature_means'].items():
                st.write(f"- {feature}: {mean_value:.2f}") 