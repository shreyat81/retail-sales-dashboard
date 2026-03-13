"""
Extract module for ETL pipeline
Handles reading data from CSV, JSON, and Excel files
"""

import pandas as pd
import json
import logging
import os
from datetime import datetime

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class DataExtractor:
    """Extract data from multiple file formats (CSV, JSON, Excel)."""
    
    def __init__(self):
        """Initialize the data extractor."""
        self.supported_formats = ['.csv', '.json', '.xlsx', '.xls']
    
    def detect_file_format(self, filepath):
        """
        Detect file format from extension.
        
        Args:
            filepath (str): Path to file
            
        Returns:
            str: File format (.csv, .json, .xlsx, .xls)
        """
        file_ext = os.path.splitext(filepath)[1].lower()
        if file_ext not in self.supported_formats:
            raise ValueError(f"Unsupported file format: {file_ext}. Supported: {self.supported_formats}")
        return file_ext
    
    def extract_from_file(self, filepath):
        """
        Extract data from any supported file format.
        
        Args:
            filepath (str): Path to file
            
        Returns:
            tuple: (DataFrame, dict) - Extracted data and metadata
        """
        try:
            logger.info(f"Starting extraction from: {filepath}")
            
            # Validate file exists
            if not os.path.exists(filepath):
                raise FileNotFoundError(f"File not found: {filepath}")
            
            # Detect format and extract
            file_format = self.detect_file_format(filepath)
            
            if file_format == '.csv':
                df = self._extract_csv(filepath)
            elif file_format == '.json':
                df = self._extract_json(filepath)
            elif file_format in ['.xlsx', '.xls']:
                df = self._extract_excel(filepath)
            else:
                raise ValueError(f"Unsupported format: {file_format}")
            
            # Get file metadata
            file_size = os.path.getsize(filepath)
            filename = os.path.basename(filepath)
            
            metadata = {
                'filename': filename,
                'filepath': filepath,
                'file_format': file_format,
                'file_size_bytes': file_size,
                'rows_extracted': len(df),
                'columns_extracted': len(df.columns),
                'column_names': list(df.columns),
                'extraction_time': datetime.now().isoformat()
            }
            
            logger.info(f"Successfully extracted {len(df)} rows and {len(df.columns)} columns from {file_format}")
            logger.info(f"Columns: {list(df.columns)}")
            
            return df, metadata
            
        except FileNotFoundError as e:
            logger.error(f"File not found error: {str(e)}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error during extraction: {str(e)}")
            raise
    
    def _extract_csv(self, filepath):
        """Extract data from CSV file."""
        try:
            df = pd.read_csv(filepath)
            if df.empty:
                raise ValueError("CSV file is empty")
            return df
        except pd.errors.EmptyDataError:
            logger.error(f"CSV file is empty: {filepath}")
            raise ValueError("CSV file is empty")
        except pd.errors.ParserError as e:
            logger.error(f"Error parsing CSV file: {str(e)}")
            raise ValueError(f"Invalid CSV format: {str(e)}")
    
    def _extract_json(self, filepath):
        """Extract data from JSON file."""
        try:
            # Try reading as JSON array
            with open(filepath, 'r') as f:
                data = json.load(f)
            
            # Convert to DataFrame
            if isinstance(data, list):
                df = pd.DataFrame(data)
            elif isinstance(data, dict):
                # Check if it's a single record or has nested data
                if 'data' in data and isinstance(data['data'], list):
                    df = pd.DataFrame(data['data'])
                elif 'records' in data and isinstance(data['records'], list):
                    df = pd.DataFrame(data['records'])
                else:
                    df = pd.DataFrame([data])
            else:
                raise ValueError("JSON must be array or object with 'data'/'records' key")
            
            if df.empty:
                raise ValueError("JSON file contains no data")
            
            return df
            
        except json.JSONDecodeError as e:
            logger.error(f"Error parsing JSON file: {str(e)}")
            raise ValueError(f"Invalid JSON format: {str(e)}")
        except Exception as e:
            logger.error(f"Error reading JSON file: {str(e)}")
            raise
    
    def _extract_excel(self, filepath):
        """Extract data from Excel file (.xlsx or .xls)."""
        try:
            # Read first sheet by default
            df = pd.read_excel(filepath, sheet_name=0, engine='openpyxl' if filepath.endswith('.xlsx') else None)
            
            if df.empty:
                raise ValueError("Excel file is empty")
            
            return df
            
        except Exception as e:
            logger.error(f"Error reading Excel file: {str(e)}")
            raise ValueError(f"Invalid Excel format: {str(e)}")
    
    # Keep the old method for backward compatibility
    def extract_from_csv(self, filepath):
        """
        Extract data from CSV file (backward compatibility).
        
        Args:
            filepath (str): Path to CSV file
            
        Returns:
            tuple: (DataFrame, dict) - Extracted data and metadata
        """
        return self.extract_from_file(filepath)
    
    def validate_required_columns(self, df, required_columns):
        """
        Validate that DataFrame contains required columns.
        
        Args:
            df (DataFrame): DataFrame to validate
            required_columns (list): List of required column names
            
        Returns:
            tuple: (bool, list) - Validation status and missing columns
        """
        missing_columns = [col for col in required_columns if col not in df.columns]
        
        if missing_columns:
            logger.warning(f"Missing required columns: {missing_columns}")
            return False, missing_columns
        
        logger.info("All required columns present")
        return True, []
    
    def get_data_summary(self, df):
        """
        Get summary statistics of the extracted data.
        
        Args:
            df (DataFrame): DataFrame to summarize
            
        Returns:
            dict: Summary statistics
        """
        summary = {
            'total_rows': len(df),
            'total_columns': len(df.columns),
            'null_counts': df.isnull().sum().to_dict(),
            'duplicate_rows': df.duplicated().sum(),
            'memory_usage_bytes': df.memory_usage(deep=True).sum()
        }
        
        logger.info(f"Data Summary: {summary['total_rows']} rows, "
                   f"{summary['total_columns']} columns, "
                   f"{summary['duplicate_rows']} duplicates")
        
        return summary


def extract_sales_data(filepath):
    """
    Main function to extract sales data from any supported format.
    
    Args:
        filepath (str): Path to file (CSV, JSON, or Excel)
        
    Returns:
        tuple: (DataFrame, dict) - Extracted data and metadata
    """
    extractor = DataExtractor()
    
    # Extract data (supports CSV, JSON, Excel)
    df, metadata = extractor.extract_from_file(filepath)
    
    # Define expected columns for sales data
    expected_columns = ['order_id', 'order_date', 'product_name', 
                       'category', 'quantity', 'price']
    
    # Validate columns (flexible - will work with additional columns)
    is_valid, missing = extractor.validate_required_columns(df, expected_columns)
    
    if not is_valid:
        logger.error(f"File is missing required sales columns: {missing}")
        logger.error(f"Available columns: {list(df.columns)}")
        raise ValueError(
            f"This ETL pipeline requires SALES data with columns: {expected_columns}. "
            f"Missing columns: {missing}. "
            f"Please upload a sales dataset (e.g., sample_dataset_sales_2024.csv or sample_sales.csv)"
        )
    
    # Get summary
    summary = extractor.get_data_summary(df)
    metadata['summary'] = summary
    
    return df, metadata
