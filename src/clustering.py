"""
Clustering functionality for Customer Segmentation application.
"""

import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score
from typing import Tuple, List
import streamlit as st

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

def calculate_cluster_metrics(df: pd.DataFrame, features: List[str], kmeans_model: KMeans, scaler: StandardScaler) -> dict:
    """
    Calculate various metrics for clustering quality.
    
    Args:
        df: pandas DataFrame with cluster labels
        features: List of feature names
        kmeans_model: Fitted KMeans model
        scaler: Fitted StandardScaler
        
    Returns:
        Dictionary containing clustering metrics
    """
    X = df[features].copy()
    X_scaled = scaler.transform(X)
    
    # Calculate silhouette score
    silhouette_avg = silhouette_score(X_scaled, df['Cluster'])
    
    # Calculate inertia (within-cluster sum of squares)
    inertia = kmeans_model.inertia_
    
    # Calculate cluster sizes
    cluster_sizes = df['Cluster'].value_counts().sort_index().to_dict()
    
    # Calculate feature means for each cluster
    cluster_means = {}
    for cluster_id in sorted(df['Cluster'].unique()):
        cluster_data = df[df['Cluster'] == cluster_id]
        cluster_means[cluster_id] = {}
        for feature in features:
            cluster_means[cluster_id][feature] = cluster_data[feature].mean()
    
    return {
        'silhouette_score': silhouette_avg,
        'inertia': inertia,
        'cluster_sizes': cluster_sizes,
        'cluster_means': cluster_means,
        'n_clusters': len(cluster_sizes)
    }

def get_cluster_interpretations(df: pd.DataFrame, features: List[str]) -> dict:
    """
    Generate interpretations for each cluster.
    
    Args:
        df: pandas DataFrame with cluster labels
        features: List of feature names
        
    Returns:
        Dictionary with cluster interpretations
    """
    interpretations = {
        0: "Low Income, Low Spending",
        1: "High Income, High Spending", 
        2: "Medium Income, Medium Spending",
        3: "Low Income, High Spending",
        4: "High Income, Low Spending",
        5: "Premium Customers",
        6: "Budget Conscious",
        7: "Moderate Spenders",
        8: "High Value Customers",
        9: "Occasional Buyers"
    }
    
    cluster_interpretations = {}
    for cluster_id in sorted(df['Cluster'].unique()):
        cluster_data = df[df['Cluster'] == cluster_id]
        
        # Get interpretation (cycle through available interpretations)
        interpretation_key = cluster_id % len(interpretations)
        interpretation = interpretations[interpretation_key]
        
        # Calculate cluster characteristics
        feature_means = {}
        for feature in features:
            feature_means[feature] = cluster_data[feature].mean()
        
        cluster_interpretations[cluster_id] = {
            'interpretation': interpretation,
            'feature_means': feature_means,
            'size': len(cluster_data)
        }
    
    return cluster_interpretations 