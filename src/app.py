"""
Customer Segmentation using KMeans Clustering
A Streamlit application for customer segmentation analysis with interactive clustering.
"""

import streamlit as st
import pandas as pd
from typing import Optional

# Import our modular components
from config import PAGE_CONFIG, SUCCESS_MESSAGES, INFO_MESSAGES
from utils import load_data
from clustering import perform_clustering
from visualizations import (
    create_cluster_distribution_plot,
    create_scatter_plot,
    display_cluster_interpretations,
    create_metrics_dashboard
)
from analysis import (
    analyze_data_distribution,
    analyze_correlations,
    analyze_cluster_characteristics,
    generate_cluster_report,
    display_cluster_report
)
from ui_components import (
    create_session_state,
    reset_session_state,
    validate_clustering_session_state,
    create_file_upload_section,
    create_sidebar_controls,
    create_data_preview_section,
    create_clustering_button,
    create_results_navigation
)

# Set page configuration
st.set_page_config(**PAGE_CONFIG)

def main():
    """
    Main function to run the Streamlit application.
    """
    # Initialize session state
    create_session_state()
    
    # Application title
    st.title("🎯 Customer Segmentation using KMeans Clustering")
    st.markdown("---")
    
    # Create file upload section
    uploaded_file = create_file_upload_section()
    
    # Main content area
    if uploaded_file is not None:
        # Load data
        df = load_data(uploaded_file)
        
        if df is not None:
            # Create data preview section
            create_data_preview_section(df)
            
            # Create sidebar controls
            selected_features, n_clusters = create_sidebar_controls(df)
            
            # Update session state
            st.session_state.n_clusters = n_clusters
            st.session_state.selected_features = selected_features
            
            # Create clustering button
            if create_clustering_button(selected_features, n_clusters):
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
                    
                    st.success(SUCCESS_MESSAGES['clustering_complete'].format(n_clusters))
            
            # Show results if clustering is done
            if st.session_state.clustering_done and st.session_state.df_clustered is not None:
                # Validate that we have the required data
                if validate_clustering_session_state():
                    # Create results navigation
                    result_view = create_results_navigation()
                    
                    # Display appropriate visualization based on selection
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
                        
                    elif result_view == "Performance Metrics":
                        create_metrics_dashboard(
                            st.session_state.df_clustered,
                            st.session_state.selected_features,
                            st.session_state.kmeans_model,
                            st.session_state.scaler
                        )
                        
                    elif result_view == "Data Analysis":
                        analyze_data_distribution(df, st.session_state.selected_features)
                        analyze_correlations(df, st.session_state.selected_features)
                        
                    elif result_view == "Cluster Analysis":
                        analyze_cluster_characteristics(
                            st.session_state.df_clustered, 
                            st.session_state.selected_features
                        )
                        
                    elif result_view == "Cluster Report":
                        report = generate_cluster_report(
                            st.session_state.df_clustered, 
                            st.session_state.selected_features
                        )
                        display_cluster_report(report)
                
    else:
        # Reset session state when no file is uploaded
        reset_session_state()

if __name__ == "__main__":
    main() 