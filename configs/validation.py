"""
Data validation rules and configurations for Customer Segmentation.
"""

# Data Type Validation
DATA_TYPES = {
    'numerical': ['int64', 'float64', 'int32', 'float32'],
    'categorical': ['object', 'string', 'category'],
    'datetime': ['datetime64', 'datetime64[ns]']
}

# Column Name Patterns
COLUMN_PATTERNS = {
    'customer_id': ['customer_id', 'customerid', 'id', 'customer_id', 'customer'],
    'age': ['age', 'customer_age', 'age_group'],
    'income': ['income', 'annual_income', 'salary', 'revenue', 'earnings'],
    'spending': ['spending', 'spending_score', 'spend', 'expenditure'],
    'gender': ['gender', 'sex', 'customer_gender'],
    'region': ['region', 'location', 'area', 'zone', 'territory']
}

# Validation Rules
VALIDATION_RULES = {
    'min_age': 0,
    'max_age': 120,
    'min_income': 0,
    'max_income': 1000000,
    'min_spending_score': 0,
    'max_spending_score': 100,
    'required_columns': ['customer_id'],
    'optional_columns': ['age', 'income', 'spending_score', 'gender', 'region']
}

# Data Quality Checks
QUALITY_CHECKS = {
    'missing_threshold': 0.5,  # Maximum 50% missing values
    'duplicate_threshold': 0.1,  # Maximum 10% duplicates
    'outlier_method': 'iqr',  # IQR method for outlier detection
    'outlier_threshold': 1.5  # IQR multiplier
}

# Error Messages
ERROR_MESSAGES = {
    'invalid_file_type': "❌ Invalid file type. Please upload a CSV file.",
    'file_too_large': "❌ File size exceeds maximum limit of 200MB.",
    'empty_file': "❌ The uploaded file is empty.",
    'missing_required_columns': "❌ Missing required columns: {}",
    'invalid_data_types': "❌ Invalid data types for columns: {}",
    'too_many_missing_values': "❌ Too many missing values in columns: {}",
    'duplicate_records': "❌ Duplicate records detected.",
    'outliers_detected': "⚠️ Outliers detected in columns: {}"
}

# Warning Messages
WARNING_MESSAGES = {
    'data_quality_issues': "⚠️ Data quality issues detected. Please review your data.",
    'suggested_cleaning': "💡 Suggested data cleaning steps:",
    'missing_values': "⚠️ Missing values detected in columns: {}",
    'data_types_mixed': "⚠️ Mixed data types detected in columns: {}"
}

# Success Messages
SUCCESS_MESSAGES = {
    'validation_passed': "✅ Data validation passed successfully.",
    'file_uploaded': "✅ File uploaded successfully.",
    'data_loaded': "✅ Data loaded successfully with {} rows and {} columns.",
    'clustering_complete': "✅ Clustering completed successfully."
} 