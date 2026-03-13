"""
Main ETL Pipeline
Orchestrates Extract, Transform, and Load operations
"""

import os
import sys
from datetime import datetime
import uuid
import logging

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from etl.extract.extract import extract_sales_data
from etl.transform.transform import transform_sales_data
from etl.load.load import load_all_data

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class ETLPipeline:
    """Main ETL Pipeline orchestrator."""
    
    def __init__(self):
        """Initialize the ETL pipeline."""
        self.run_id = None
        self.start_time = None
        self.end_time = None
        
    def run(self, filepath):
        """
        Run the complete ETL pipeline.
        
        Args:
            filepath (str): Path to input CSV file
            
        Returns:
            dict: Pipeline execution result
        """
        self.run_id = str(uuid.uuid4())
        self.start_time = datetime.now()
        
        logger.info("=" * 70)
        logger.info(f"ETL Pipeline Started - Run ID: {self.run_id}")
        logger.info("=" * 70)
        
        try:
            # EXTRACT
            logger.info("\n[1/3] EXTRACT PHASE")
            logger.info("-" * 70)
            raw_df, extract_metadata = extract_sales_data(filepath)
            logger.info(f"✓ Extracted {len(raw_df)} records from {extract_metadata['filename']}")
            
            # TRANSFORM
            logger.info("\n[2/3] TRANSFORM PHASE")
            logger.info("-" * 70)
            clean_df, aggregations, cleaning_report = transform_sales_data(raw_df)
            logger.info(f"✓ Cleaned data: {cleaning_report['initial_rows']} → {cleaning_report['final_rows']} rows")
            logger.info(f"✓ Created aggregations: daily_sales ({len(aggregations['daily_sales'])} days), "
                       f"product_sales ({len(aggregations['product_sales'])} products)")
            
            # LOAD
            logger.info("\n[3/3] LOAD PHASE")
            logger.info("-" * 70)
            load_report = load_all_data(
                raw_df=raw_df,
                clean_df=clean_df,
                aggregations=aggregations,
                filename=extract_metadata['filename'],
                run_id=self.run_id,
                start_time=self.start_time
            )
            logger.info(f"✓ Loaded {load_report['clean_sales_loaded']} clean records to database")
            logger.info(f"✓ Saved {len(load_report['files_saved'])} files")
            
            self.end_time = datetime.now()
            duration = (self.end_time - self.start_time).total_seconds()
            
            logger.info("\n" + "=" * 70)
            logger.info(f"✓ ETL Pipeline Completed Successfully!")
            logger.info(f"Duration: {duration:.2f} seconds")
            logger.info("=" * 70)
            
            return {
                'status': 'success',
                'run_id': self.run_id,
                'duration_seconds': duration,
                'records_processed': len(raw_df),
                'records_cleaned': len(clean_df),
                'cleaning_report': cleaning_report,
                'load_report': load_report,
                'start_time': self.start_time.isoformat(),
                'end_time': self.end_time.isoformat()
            }
            
        except Exception as e:
            self.end_time = datetime.now()
            duration = (self.end_time - self.start_time).total_seconds()
            
            logger.error("\n" + "=" * 70)
            logger.error(f"✗ ETL Pipeline Failed!")
            logger.error(f"Error: {str(e)}")
            logger.error(f"Duration: {duration:.2f} seconds")
            logger.error("=" * 70)
            
            return {
                'status': 'failed',
                'run_id': self.run_id,
                'duration_seconds': duration,
                'error': str(e),
                'start_time': self.start_time.isoformat(),
                'end_time': self.end_time.isoformat()
            }


def main():
    """Main function for testing the pipeline."""
    import argparse
    
    parser = argparse.ArgumentParser(description='Run ETL Pipeline')
    parser.add_argument('filepath', help='Path to CSV file')
    args = parser.parse_args()
    
    pipeline = ETLPipeline()
    result = pipeline.run(args.filepath)
    
    print(f"\nPipeline Result: {result['status'].upper()}")
    if result['status'] == 'success':
        print(f"Records Processed: {result['records_processed']}")
        print(f"Records Cleaned: {result['records_cleaned']}")
    else:
        print(f"Error: {result['error']}")


if __name__ == "__main__":
    main()
