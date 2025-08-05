# Customer Segmentation using KMeans Clustering

A comprehensive Streamlit web application for customer segmentation analysis using KMeans clustering algorithm with interactive visualizations.

## 📊 Features

- **File Upload**: Upload CSV files containing customer data
- **Interactive Clustering**: Select features and number of clusters for KMeans analysis
- **Data Visualization**: Interactive scatter plots with cluster visualization
- **Cluster Analysis**: Detailed cluster interpretations and customer distribution
- **Responsive Design**: Clean, user-friendly interface with sidebar navigation

## 🚀 Quick Start

### Prerequisites

Make sure you have Python 3.7+ installed on your system.

### Installation

1. **Clone or download this repository**
2. **Install required dependencies**:
   ```bash
   pip install streamlit pandas plotly matplotlib seaborn numpy scikit-learn
   ```

### Running the Application

1. **Navigate to the project directory**:
   ```bash
   cd /path/to/your/project
   ```

2. **Run the Streamlit application**:
   ```bash
   streamlit run src/app.py
   ```

3. **Open your browser** and go to `http://localhost:8501`

## 📁 Project Structure

```
├── archive/          # Archived files
├── assets/           # Static assets (images, CSS, etc.)
├── configs/          # Configuration files
├── data/             # Data files
│   └── customer_data.csv  # Sample customer data
├── docs/             # Documentation
├── logs/             # Log files
├── src/              # Source code
│   └── app.py        # Main Streamlit application
└── README.md         # This file
```

## 📋 Expected Data Format

The application expects a CSV file with the following columns:

| Column | Type | Description |
|--------|------|-------------|
| customer_id | Integer | Unique customer identifier |
| gender | String | Customer gender (Male/Female) |
| age | Integer | Customer age in years |
| annual_income | Integer/Float | Annual income in currency |
| spending_score | Integer | Spending score (1-100) |
| Other columns | Various | Additional customer attributes |

### Sample Data

The application includes sample data in `data/customer_data.csv` for testing purposes.

## 🔧 Functionality

### 1. File Upload
- Accepts CSV files only
- Provides clear feedback for successful/failed uploads
- Handles various file formats and data types

### 2. Feature Selection
- Interactive multiselect for choosing exactly 2 numerical features
- Automatic detection of numerical columns
- Validation to ensure exactly 2 features are selected

### 3. Clustering Parameters
- Slider to select number of clusters (K) from 2 to 10
- Default value of 3 clusters
- Real-time parameter adjustment

### 4. KMeans Clustering
- StandardScaler preprocessing for feature normalization
- KMeans algorithm with configurable number of clusters
- Automatic cluster label assignment
- Error handling for invalid parameters

### 5. Data Visualizations
- **Cluster Distribution**: Bar chart showing customer distribution across clusters
- **Scatter Plot**: 2D visualization with color-coded clusters and centroids
- **Cluster Details**: Detailed interpretations and customer tables for each cluster

### 6. Interactive Features
- Sidebar navigation for different visualization views
- Expandable sections for cluster details
- Responsive layout for different screen sizes

## 🛠️ Technical Details

### Dependencies

- **streamlit**: Web application framework
- **pandas**: Data manipulation and analysis
- **plotly**: Interactive visualizations
- **matplotlib**: Static plotting
- **seaborn**: Statistical data visualization
- **numpy**: Numerical computing
- **scikit-learn**: Machine learning algorithms (KMeans, StandardScaler)

### Clustering Algorithm

- **KMeans**: Unsupervised learning algorithm for customer segmentation
- **StandardScaler**: Feature scaling for optimal clustering performance
- **Silhouette Score**: Optional metric for cluster quality assessment

### Error Handling

The application includes robust error handling for:
- File upload failures
- Invalid file formats
- Missing or corrupted data
- Feature selection validation
- Clustering parameter validation

### Performance

- Optimized for datasets up to 10,000+ rows
- Efficient memory usage
- Responsive UI with loading indicators

## 📈 Usage Examples

### Basic Clustering
1. Upload your CSV file using the sidebar
2. Select exactly 2 numerical features for clustering
3. Choose the number of clusters (K)
4. Click "Start Clustering" button
5. Navigate through different visualization views

### Advanced Analysis
1. Use the sidebar to switch between visualization types
2. Analyze cluster distributions and characteristics
3. View detailed customer tables for each cluster
4. Export insights for further analysis

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📝 License

This project is open source and available under the MIT License.

## 🆘 Support

If you encounter any issues:
1. Check the console for error messages
2. Verify your CSV file format
3. Ensure all dependencies are installed
4. Create an issue with detailed information

## 🔄 Updates

- **v1.0.0**: Initial release with KMeans clustering functionality
- Future updates will include additional clustering algorithms and analysis tools

---

**Happy Clustering! 🎯** 