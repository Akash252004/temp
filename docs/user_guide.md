# Customer Segmentation User Guide

## 📖 Overview

The Customer Segmentation application is a powerful tool for analyzing customer data using KMeans clustering. This guide will help you understand how to use the application effectively.

## 🚀 Getting Started

### 1. Upload Your Data
- Click on the file upload area in the center of the page
- Select a CSV file containing your customer data
- The application will automatically validate and load your data

### 2. Select Features for Clustering
- Use the sidebar to select numerical features for clustering
- You can select any number of features (minimum 1)
- Common features include: Age, Annual Income, Spending Score

### 3. Choose Number of Clusters
- Use the slider to select the number of clusters (2-10)
- Start with 3-5 clusters for most datasets
- The application will suggest optimal clustering parameters

### 4. Run Clustering
- Click the "Start Clustering" button
- Wait for the analysis to complete
- Review the results in the navigation panel

## 📊 Understanding the Results

### Cluster Distribution
- Bar chart showing how many customers are in each cluster
- Helps identify the most common customer segments

### Scatter Plot Visualization
- 2D visualization of your selected features
- Points are colored by cluster assignment
- Centroids (cluster centers) are marked with diamond symbols

### Cluster Details
- Detailed information about each cluster
- Average values for each feature
- Customer count and percentage
- Expandable sections for detailed customer lists

### Performance Metrics
- **Silhouette Score**: Measures cluster quality (higher is better)
- **Inertia**: Within-cluster sum of squares (lower is better)
- **Cluster Sizes**: Distribution of customers across clusters

## 🔍 Advanced Analysis

### Data Analysis
- **Distribution Analysis**: Histograms and box plots for each feature
- **Correlation Analysis**: Heatmap showing relationships between features

### Cluster Analysis
- **Feature Comparison**: Box plots showing feature distributions by cluster
- **Statistical Summary**: Mean, standard deviation, min, max for each cluster

### Cluster Report
- **Comprehensive Report**: Complete analysis summary
- **Cluster Profiles**: Detailed characteristics of each segment
- **Customer Distribution**: Percentage breakdown of segments

## 📋 Data Requirements

### Required Format
- CSV file with headers
- At least one numerical column
- Maximum file size: 200MB

### Recommended Columns
- **Customer ID**: Unique identifier for each customer
- **Age**: Customer age in years
- **Annual Income**: Customer income in currency
- **Spending Score**: Spending behavior score (1-100)
- **Gender**: Customer gender (Male/Female)
- **Region**: Geographic region

### Data Quality Tips
- Ensure numerical columns contain only numbers
- Remove or handle missing values appropriately
- Check for duplicate customer IDs
- Verify data ranges are reasonable

## 🎯 Best Practices

### Feature Selection
- Choose 2-4 features for best visualization
- Include both demographic and behavioral features
- Avoid highly correlated features

### Cluster Count Selection
- Start with 3-5 clusters
- Use silhouette score to evaluate quality
- Consider business context when choosing cluster count

### Interpretation
- Focus on cluster characteristics, not just size
- Look for meaningful patterns in feature averages
- Consider practical business applications

## 🛠️ Troubleshooting

### Common Issues

**"No numerical columns found"**
- Ensure your CSV has numerical data
- Check that columns contain numbers, not text

**"Please select at least 1 feature"**
- Select numerical columns from the feature dropdown
- Make sure you've uploaded data first

**"Clustering data is incomplete"**
- Re-run the clustering process
- Check that all required data is loaded

**"File upload error"**
- Verify file is in CSV format
- Check file size (max 200MB)
- Ensure file is not corrupted

### Performance Tips
- Use smaller datasets for faster processing
- Limit feature selection to 2-4 features
- Close other applications to free up memory

## 📈 Interpreting Results

### Cluster Quality
- **Silhouette Score > 0.5**: Good clustering
- **Silhouette Score 0.3-0.5**: Fair clustering
- **Silhouette Score < 0.3**: Poor clustering

### Business Insights
- **High-Value Customers**: High income, high spending
- **Budget Conscious**: Low income, low spending
- **Potential Customers**: High income, low spending
- **At-Risk Customers**: Low income, high spending

## 🔄 Export and Save

### Saving Results
- Take screenshots of important visualizations
- Note down cluster characteristics
- Record key metrics for reporting

### Data Export
- Use the cluster details to export customer lists
- Save visualizations for presentations
- Document insights for business decisions

## 📞 Support

If you encounter issues:
1. Check this user guide
2. Verify your data format
3. Try with the sample data first
4. Contact support with specific error messages

---

**Happy Analyzing! 🎯** 