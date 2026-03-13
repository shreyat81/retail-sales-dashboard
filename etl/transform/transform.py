"""
Transform module for ETL pipeline
Handles data cleaning, validation, and transformation
"""

import pandas as pd
import numpy as np
import logging
from datetime import datetime

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class DataTransformer:
    """Transform and clean sales data."""
    
    def __init__(self):
        """Initialize the data transformer."""
        self.cleaning_report = {
            'initial_rows': 0,
            'final_rows': 0,
            'removed_nulls': 0,
            'removed_invalid_dates': 0,
            'removed_invalid_prices': 0,
            'removed_invalid_quantities': 0,
            'removed_duplicates': 0
        }
    
    def clean_data(self, df):
        """
        Clean the sales data.
        
        Args:
            df (DataFrame): Raw sales data
            
        Returns:
            DataFrame: Cleaned sales data
        """
        logger.info("Starting data cleaning process...")
        self.cleaning_report['initial_rows'] = len(df)
        
        # Make a copy to avoid modifying original
        df_clean = df.copy()
        
        # Step 1: Remove duplicates
        df_clean = self._remove_duplicates(df_clean)
        
        # Step 2: Handle missing values
        df_clean = self._handle_missing_values(df_clean)
        
        # Step 3: Clean and validate order_id
        df_clean = self._clean_order_id(df_clean)
        
        # Step 4: Clean and validate dates
        df_clean = self._clean_dates(df_clean)
        
        # Step 5: Clean and validate product names
        df_clean = self._clean_product_names(df_clean)
        
        # Step 6: Clean and validate categories
        df_clean = self._clean_categories(df_clean)
        
        # Step 7: Clean and validate quantities
        df_clean = self._clean_quantities(df_clean)
        
        # Step 8: Clean and validate prices
        df_clean = self._clean_prices(df_clean)
        
        # Step 9: Calculate total amount
        df_clean = self._calculate_total_amount(df_clean)
        
        # Step 10: Clean customer names (if exists)
        if 'customer_name' in df_clean.columns:
            df_clean = self._clean_customer_names(df_clean)
        
        self.cleaning_report['final_rows'] = len(df_clean)
        
        logger.info(f"Cleaning complete: {self.cleaning_report['initial_rows']} → "
                   f"{self.cleaning_report['final_rows']} rows")
        
        return df_clean
    
    def _remove_duplicates(self, df):
        """Remove duplicate rows."""
        initial_count = len(df)
        df = df.drop_duplicates()
        removed = initial_count - len(df)
        
        self.cleaning_report['removed_duplicates'] = removed
        if removed > 0:
            logger.info(f"Removed {removed} duplicate rows")
        
        return df
    
    def _handle_missing_values(self, df):
        """Handle missing values in critical columns."""
        initial_count = len(df)
        
        # Critical columns that cannot be null
        critical_columns = ['order_id', 'order_date', 'product_name', 
                           'category', 'quantity', 'price']
        
        # Remove rows with null values in critical columns
        for col in critical_columns:
            if col in df.columns:
                null_count = df[col].isnull().sum()
                if null_count > 0:
                    logger.warning(f"Found {null_count} null values in '{col}'")
                    df = df[df[col].notna()]
        
        removed = initial_count - len(df)
        self.cleaning_report['removed_nulls'] = removed
        
        if removed > 0:
            logger.info(f"Removed {removed} rows with null values")
        
        return df
    
    def _clean_order_id(self, df):
        """Clean and validate order IDs."""
        if 'order_id' not in df.columns:
            return df
        
        # Convert to string and strip whitespace
        df['order_id'] = df['order_id'].astype(str).str.strip()
        
        # Remove empty order IDs
        df = df[df['order_id'] != '']
        df = df[df['order_id'] != 'nan']
        
        return df
    
    def _clean_dates(self, df):
        """Clean and validate order dates."""
        if 'order_date' not in df.columns:
            return df
        
        initial_count = len(df)
        
        # Convert to datetime
        df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')
        
        # Remove invalid dates
        df = df[df['order_date'].notna()]
        
        # Remove future dates
        today = pd.Timestamp.now()
        df = df[df['order_date'] <= today]
        
        # Remove dates before year 2000 (reasonable business rule)
        df = df[df['order_date'] >= '2000-01-01']
        
        removed = initial_count - len(df)
        self.cleaning_report['removed_invalid_dates'] = removed
        
        if removed > 0:
            logger.warning(f"Removed {removed} rows with invalid dates")
        
        return df
    
    def _clean_product_names(self, df):
        """Clean product names."""
        if 'product_name' not in df.columns:
            return df
        
        # Convert to string and strip whitespace
        df['product_name'] = df['product_name'].astype(str).str.strip()
        
        # Remove empty product names
        df = df[df['product_name'] != '']
        df = df[df['product_name'] != 'nan']
        
        # Capitalize first letter of each word
        df['product_name'] = df['product_name'].str.title()
        
        return df
    
    def _clean_categories(self, df):
        """Clean and standardize categories."""
        if 'category' not in df.columns:
            return df
        
        # Convert to string and strip whitespace
        df['category'] = df['category'].astype(str).str.strip()
        
        # Remove empty categories
        df = df[df['category'] != '']
        df = df[df['category'] != 'nan']
        
        # Capitalize first letter of each word
        df['category'] = df['category'].str.title()
        
        return df
    
    def _clean_quantities(self, df):
        """Clean and validate quantities."""
        if 'quantity' not in df.columns:
            return df
        
        initial_count = len(df)
        
        # Convert to numeric
        df['quantity'] = pd.to_numeric(df['quantity'], errors='coerce')
        
        # Remove null quantities
        df = df[df['quantity'].notna()]
        
        # Remove negative or zero quantities
        df = df[df['quantity'] > 0]
        
        # Convert to integer
        df['quantity'] = df['quantity'].astype(int)
        
        # Remove unrealistic quantities (> 10000)
        df = df[df['quantity'] <= 10000]
        
        removed = initial_count - len(df)
        self.cleaning_report['removed_invalid_quantities'] = removed
        
        if removed > 0:
            logger.warning(f"Removed {removed} rows with invalid quantities")
        
        return df
    
    def _clean_prices(self, df):
        """Clean and validate prices."""
        if 'price' not in df.columns:
            return df
        
        initial_count = len(df)
        
        # Convert to numeric
        df['price'] = pd.to_numeric(df['price'], errors='coerce')
        
        # Remove null prices
        df = df[df['price'].notna()]
        
        # Remove negative or zero prices
        df = df[df['price'] > 0]
        
        # Round to 2 decimal places
        df['price'] = df['price'].round(2)
        
        # Remove unrealistic prices (> $1,000,000)
        df = df[df['price'] <= 1000000]
        
        removed = initial_count - len(df)
        self.cleaning_report['removed_invalid_prices'] = removed
        
        if removed > 0:
            logger.warning(f"Removed {removed} rows with invalid prices")
        
        return df
    
    def _calculate_total_amount(self, df):
        """Calculate total amount for each sale."""
        if 'quantity' in df.columns and 'price' in df.columns:
            df['total_amount'] = (df['quantity'] * df['price']).round(2)
            logger.info("Calculated total_amount column")
        
        return df
    
    def _clean_customer_names(self, df):
        """Clean customer names."""
        # Convert to string and strip whitespace
        df['customer_name'] = df['customer_name'].astype(str).str.strip()
        
        # Replace 'nan' with None
        df.loc[df['customer_name'] == 'nan', 'customer_name'] = None
        
        # Capitalize names
        df.loc[df['customer_name'].notna(), 'customer_name'] = \
            df.loc[df['customer_name'].notna(), 'customer_name'].str.title()
        
        return df
    
    def get_cleaning_report(self):
        """Get cleaning report."""
        return self.cleaning_report
    
    def transform_for_aggregation(self, df):
        """
        Transform data for aggregation tables.
        
        Args:
            df (DataFrame): Cleaned sales data
            
        Returns:
            dict: Dictionary containing aggregated DataFrames
        """
        logger.info("Creating aggregated views...")
        
        aggregations = {}
        
        # Daily sales aggregation
        daily_sales = df.groupby('order_date').agg({
            'total_amount': 'sum',
            'order_id': 'count',
            'quantity': 'sum'
        }).reset_index()
        
        daily_sales.columns = ['sale_date', 'total_revenue', 'total_orders', 'total_quantity']
        aggregations['daily_sales'] = daily_sales
        logger.info(f"Created daily_sales aggregation: {len(daily_sales)} days")
        
        # Product sales aggregation
        product_sales = df.groupby(['product_name', 'category']).agg({
            'quantity': 'sum',
            'total_amount': 'sum',
            'order_id': 'count'
        }).reset_index()
        
        product_sales.columns = ['product_name', 'category', 'total_quantity', 
                                 'total_revenue', 'order_count']
        aggregations['product_sales'] = product_sales
        logger.info(f"Created product_sales aggregation: {len(product_sales)} products")
        
        return aggregations


def transform_sales_data(df):
    """
    Main function to transform sales data.
    
    Args:
        df (DataFrame): Raw sales data
        
    Returns:
        tuple: (cleaned_df, aggregations, report)
    """
    transformer = DataTransformer()
    
    # Clean data
    df_clean = transformer.clean_data(df)
    
    # Create aggregations
    aggregations = transformer.transform_for_aggregation(df_clean)
    
    # Get cleaning report
    report = transformer.get_cleaning_report()
    
    return df_clean, aggregations, report
