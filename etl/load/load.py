"""
Load module for ETL pipeline
Handles loading data into SQLite database and saving to files
"""

import pandas as pd
import sqlite3
import logging
import os
from datetime import datetime
import sys

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from backend.database.db_config import DatabaseConfig

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class DataLoader:
    """Load data into database and files."""
    
    def __init__(self, db_path=None):
        """
        Initialize the data loader.
        
        Args:
            db_path (str): Path to SQLite database (defaults to DatabaseConfig.DB_PATH)
        """
        if db_path is None:
            self.db_path = DatabaseConfig.DB_PATH
        else:
            self.db_path = db_path
        self.load_report = {
            'raw_sales_loaded': 0,
            'clean_sales_loaded': 0,
            'daily_sales_loaded': 0,
            'product_sales_loaded': 0,
            'files_saved': []
        }
    
    def load_raw_sales(self, df, filename):
        """
        Load raw sales data into database.
        
        Args:
            df (DataFrame): Raw sales data
            filename (str): Original filename
            
        Returns:
            int: Number of rows inserted
        """
        try:
            logger.info(f"Loading {len(df)} raw sales records to database...")
            
            with DatabaseConfig.get_connection() as conn:
                # Add metadata column
                df_with_meta = df.copy()
                df_with_meta['uploaded_at'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                
                # Convert any datetime columns to strings
                for col in df_with_meta.columns:
                    if df_with_meta[col].dtype == 'datetime64[ns]':
                        df_with_meta[col] = df_with_meta[col].dt.strftime('%Y-%m-%d')
                
                # Insert into raw_sales table
                rows_inserted = df_with_meta.to_sql(
                    'raw_sales',
                    conn,
                    if_exists='append',
                    index=False
                )
                
                self.load_report['raw_sales_loaded'] = len(df)
                logger.info(f"Successfully loaded {len(df)} raw sales records")
                
                return len(df)
                
        except Exception as e:
            logger.error(f"Error loading raw sales: {str(e)}")
            raise
    
    def load_clean_sales(self, df):
        """
        Load cleaned sales data into database.
        
        Args:
            df (DataFrame): Cleaned sales data
            
        Returns:
            int: Number of rows inserted
        """
        try:
            logger.info(f"Loading {len(df)} clean sales records to database...")
            
            with DatabaseConfig.get_connection() as conn:
                # Add processed timestamp
                df_with_meta = df.copy()
                df_with_meta['processed_at'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                
                # Ensure correct column order and types
                columns_order = ['order_id', 'order_date', 'product_name', 'category',
                               'quantity', 'price', 'total_amount', 'customer_name',
                               'processed_at']
                
                # Add customer_name if not exists
                if 'customer_name' not in df_with_meta.columns:
                    df_with_meta['customer_name'] = None
                
                # Convert datetime columns to strings
                for col in df_with_meta.columns:
                    if df_with_meta[col].dtype == 'datetime64[ns]':
                        df_with_meta[col] = df_with_meta[col].dt.strftime('%Y-%m-%d')
                
                # Select only needed columns
                df_to_insert = df_with_meta[columns_order]
                
                # Insert into clean_sales table
                rows_inserted = df_to_insert.to_sql(
                    'clean_sales',
                    conn,
                    if_exists='append',
                    index=False
                )
                
                self.load_report['clean_sales_loaded'] = len(df)
                logger.info(f"Successfully loaded {len(df)} clean sales records")
                
                return len(df)
                
        except Exception as e:
            logger.error(f"Error loading clean sales: {str(e)}")
            raise
    
    def load_daily_sales(self, df):
        """
        Load daily sales aggregation into database.
        
        Args:
            df (DataFrame): Daily sales aggregation
            
        Returns:
            int: Number of rows inserted
        """
        try:
            logger.info(f"Loading {len(df)} daily sales records to database...")
            
            with DatabaseConfig.get_connection() as conn:
                # Add created_at timestamp
                df_with_meta = df.copy()
                df_with_meta['created_at'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                
                # Convert datetime columns to strings
                for col in df_with_meta.columns:
                    if df_with_meta[col].dtype == 'datetime64[ns]':
                        df_with_meta[col] = df_with_meta[col].dt.strftime('%Y-%m-%d')
                
                # Delete existing records for these dates (update)
                dates = df['sale_date'].tolist()
                if dates:
                    dates_str = [str(d) if not isinstance(d, str) else d for d in dates]
                    date_placeholders = ','.join(['?' for _ in dates_str])
                    delete_query = f"DELETE FROM daily_sales WHERE sale_date IN ({date_placeholders})"
                    conn.execute(delete_query, dates_str)
                
                # Insert new records
                rows_inserted = df_with_meta.to_sql(
                    'daily_sales',
                    conn,
                    if_exists='append',
                    index=False
                )
                
                self.load_report['daily_sales_loaded'] = len(df)
                logger.info(f"Successfully loaded {len(df)} daily sales records")
                
                return len(df)
                
        except Exception as e:
            logger.error(f"Error loading daily sales: {str(e)}")
            raise
    
    def load_product_sales(self, df):
        """
        Load product sales aggregation into database.
        
        Args:
            df (DataFrame): Product sales aggregation
            
        Returns:
            int: Number of rows inserted
        """
        try:
            logger.info(f"Loading {len(df)} product sales records to database...") 
            
            with DatabaseConfig.get_connection() as conn:
                # Add last_updated timestamp
                df_with_meta = df.copy()
                df_with_meta['last_updated'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                
                # Convert datetime columns to strings
                for col in df_with_meta.columns:
                    if df_with_meta[col].dtype == 'datetime64[ns]':
                        df_with_meta[col] = df_with_meta[col].dt.strftime('%Y-%m-%d')
                
                # Delete existing records for these products (update)
                products = df['product_name'].tolist()
                product_placeholders = ','.join(['?' for _ in products])
                delete_query = f"DELETE FROM product_sales WHERE product_name IN ({product_placeholders})"
                conn.execute(delete_query, products)
                
                # Insert new records
                rows_inserted = df_with_meta.to_sql(
                    'product_sales',
                    conn,
                    if_exists='append',
                    index=False
                )
                
                self.load_report['product_sales_loaded'] = len(df)
                logger.info(f"Successfully loaded {len(df)} product sales records")
                
                return len(df)
                
        except Exception as e:
            logger.error(f"Error loading product sales: {str(e)}")
            raise
    
    def save_to_csv(self, df, filename, folder='data/processed'):
        """
        Save DataFrame to CSV file.
        
        Args:
            df (DataFrame): Data to save
            filename (str): Output filename
            folder (str): Output folder path
            
        Returns:
            str: Path to saved file
        """
        try:
            # Ensure folder exists
            os.makedirs(folder, exist_ok=True)
            
            # Create timestamped filename
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            output_filename = f"{timestamp}_{filename}"
            output_path = os.path.join(folder, output_filename)
            
            # Save to CSV
            df.to_csv(output_path, index=False)
            
            self.load_report['files_saved'].append(output_path)
            logger.info(f"Saved data to: {output_path}")
            
            return output_path
            
        except Exception as e:
            logger.error(f"Error saving to CSV: {str(e)}")
            raise
    
    def log_etl_run(self, run_id, status, metadata):
        """
        Log ETL run to database.
        
        Args:
            run_id (str): Unique run identifier
            status (str): Status of the run (SUCCESS/FAILED)
            metadata (dict): ETL run metadata
            
        Returns:
            int: Log entry ID
        """
        try:
            logger.info(f"Logging ETL run: {run_id} - {status}")
            
            insert_query = """
                INSERT INTO etl_logs (
                    run_id, start_time, end_time, status,
                    records_processed, records_cleaned, error_message, file_name
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """
            
            params = (
                run_id,
                metadata.get('start_time'),
                metadata.get('end_time'),
                status,
                metadata.get('records_processed', 0),
                metadata.get('records_cleaned', 0),
                metadata.get('error_message'),
                metadata.get('filename')
            )
            
            log_id = DatabaseConfig.execute_insert(insert_query, params)
            logger.info(f"ETL run logged with ID: {log_id}")
            
            return log_id
            
        except Exception as e:
            logger.error(f"Error logging ETL run: {str(e)}")
            raise
    
    def get_load_report(self):
        """Get load report."""
        return self.load_report


def load_all_data(raw_df, clean_df, aggregations, filename, run_id, start_time):
    """
    Main function to load all data.
    
    Args:
        raw_df (DataFrame): Raw sales data
        clean_df (DataFrame): Cleaned sales data
        aggregations (dict): Aggregated data
        filename (str): Original filename
        run_id (str): ETL run ID
        start_time (datetime): ETL start time
        
    Returns:
        dict: Load report
    """
    loader = DataLoader()
    
    try:
        # Load raw data
        loader.load_raw_sales(raw_df, filename)
        
        # Load clean data
        loader.load_clean_sales(clean_df)
        
        # Load aggregations
        loader.load_daily_sales(aggregations['daily_sales'])
        loader.load_product_sales(aggregations['product_sales'])
        
        # Save cleaned data to CSV
        loader.save_to_csv(clean_df, 'cleaned_sales.csv')
        loader.save_to_csv(aggregations['daily_sales'], 'daily_sales.csv')
        loader.save_to_csv(aggregations['product_sales'], 'product_sales.csv')
        
        # Log successful ETL run
        metadata = {
            'start_time': start_time,
            'end_time': datetime.now(),
            'records_processed': len(raw_df),
            'records_cleaned': len(clean_df),
            'filename': filename,
            'error_message': None
        }
        
        loader.log_etl_run(run_id, 'SUCCESS', metadata)
        
        logger.info("All data loaded successfully!")
        
        return loader.get_load_report()
        
    except Exception as e:
        # Log failed ETL run
        metadata = {
            'start_time': start_time,
            'end_time': datetime.now(),
            'records_processed': len(raw_df) if raw_df is not None else 0,
            'records_cleaned': 0,
            'filename': filename,
            'error_message': str(e)
        }
        
        loader.log_etl_run(run_id, 'FAILED', metadata)
        
        logger.error(f"Data loading failed: {str(e)}")
        raise
