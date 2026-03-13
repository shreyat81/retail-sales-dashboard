"""
Flask API for Retail Sales Dashboard
Handles file uploads, ETL triggers, and data retrieval
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from werkzeug.utils import secure_filename
import os
import sys
from datetime import datetime
import traceback

# Add parent directory to path for imports
project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, project_root)
sys.path.insert(0, os.path.join(project_root, 'backend'))

from database.db_config import DatabaseConfig
from config import Config

# Import ETL pipeline
try:
    from etl.pipeline import ETLPipeline
except ImportError as e:
    print(f"Warning: Could not import ETLPipeline: {e}")
    ETLPipeline = None

# Initialize Flask app
app = Flask(__name__)
app.config.from_object(Config)
CORS(app)  # Enable CORS for frontend communication

# Ensure upload directories exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['PROCESSED_FOLDER'], exist_ok=True)


def allowed_file(filename):
    """Check if uploaded file has allowed extension."""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint."""
    return jsonify({
        'status': 'success',
        'message': 'API is running',
        'timestamp': datetime.now().isoformat()
    }), 200


@app.route('/api/upload', methods=['POST'])
def upload_file():
    """
    Upload CSV file endpoint.
    
    Returns:
        JSON response with upload status and file details
    """
    try:
        # Check if file is in request
        if 'file' not in request.files:
            return jsonify({
                'status': 'error',
                'message': 'No file part in the request'
            }), 400
        
        file = request.files['file']
        
        # Check if file is selected
        if file.filename == '':
            return jsonify({
                'status': 'error',
                'message': 'No file selected'
            }), 400
        
        # Validate file type
        if not allowed_file(file.filename):
            return jsonify({
                'status': 'error',
                'message': 'Invalid file type. Only CSV files are allowed'
            }), 400
        
        # Secure filename and save
        filename = secure_filename(file.filename)
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        unique_filename = f"{timestamp}_{filename}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
        
        file.save(filepath)
        
        # Get file size
        file_size = os.path.getsize(filepath)
        
        return jsonify({
            'status': 'success',
            'message': 'File uploaded successfully',
            'data': {
                'filename': unique_filename,
                'original_filename': filename,
                'filepath': filepath,
                'size_bytes': file_size,
                'uploaded_at': datetime.now().isoformat()
            }
        }), 200
        
    except Exception as e:
        app.logger.error(f"Error uploading file: {str(e)}")
        app.logger.error(traceback.format_exc())
        return jsonify({
            'status': 'error',
            'message': f'Error uploading file: {str(e)}'
        }), 500


@app.route('/api/etl/trigger', methods=['POST'])
def trigger_etl():
    """
    Trigger ETL pipeline for uploaded file.
    
    Expected JSON body:
        {
            "filename": "uploaded_file.csv"
        }
    
    Returns:
        JSON response with ETL execution status
    """
    try:
        data = request.get_json()
        
        if not data or 'filename' not in data:
            return jsonify({
                'status': 'error',
                'message': 'Filename is required in request body'
            }), 400
        
        filename = data['filename']
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        
        # Check if file exists
        if not os.path.exists(filepath):
            return jsonify({
                'status': 'error',
                'message': f'File not found: {filename}'
            }), 404
        
        # Check if ETL pipeline is available
        if ETLPipeline is None:
            return jsonify({
                'status': 'error',
                'message': 'ETL pipeline not configured'
            }), 500
        
        # Run ETL pipeline
        pipeline = ETLPipeline()
        result = pipeline.run(filepath)
        
        if result['status'] == 'success':
            return jsonify({
                'status': 'success',
                'message': 'ETL pipeline completed successfully',
                'data': result
            }), 200
        else:
            return jsonify({
                'status': 'error',
                'message': 'ETL pipeline failed',
                'data': result
            }), 500
        
    except Exception as e:
        app.logger.error(f"Error triggering ETL: {str(e)}")
        app.logger.error(traceback.format_exc())
        return jsonify({
            'status': 'error',
            'message': f'Error triggering ETL: {str(e)}'
        }), 500


@app.route('/api/dashboard/summary', methods=['GET'])
def get_dashboard_summary():
    """
    Get overall dashboard summary statistics.
    
    Returns:
        JSON with total revenue, orders, products, date range
    """
    try:
        # Get total revenue and orders
        summary_query = """
            SELECT 
                COUNT(*) as total_orders,
                SUM(total_amount) as total_revenue,
                COUNT(DISTINCT product_name) as total_products,
                MIN(order_date) as first_order_date,
                MAX(order_date) as last_order_date
            FROM clean_sales
        """
        summary = DatabaseConfig.execute_query(summary_query)
        
        # Get top category
        category_query = """
            SELECT category, SUM(total_amount) as revenue
            FROM clean_sales
            GROUP BY category
            ORDER BY revenue DESC
            LIMIT 1
        """
        top_category = DatabaseConfig.execute_query(category_query)
        
        return jsonify({
            'status': 'success',
            'data': {
                'total_orders': summary[0]['total_orders'] or 0,
                'total_revenue': float(summary[0]['total_revenue'] or 0),
                'total_products': summary[0]['total_products'] or 0,
                'first_order_date': summary[0]['first_order_date'],
                'last_order_date': summary[0]['last_order_date'],
                'top_category': top_category[0]['category'] if top_category else None,
                'top_category_revenue': float(top_category[0]['revenue']) if top_category else 0
            }
        }), 200
        
    except Exception as e:
        app.logger.error(f"Error fetching dashboard summary: {str(e)}")
        app.logger.error(traceback.format_exc())
        return jsonify({
            'status': 'error',
            'message': f'Error fetching summary: {str(e)}'
        }), 500


@app.route('/api/dashboard/daily-sales', methods=['GET'])
def get_daily_sales():
    """
    Get daily sales data for time-series charts.
    
    Query params:
        limit: Number of days to return (default: 30)
    
    Returns:
        JSON array of daily sales data
    """
    try:
        limit = request.args.get('limit', 30, type=int)
        
        query = """
            SELECT 
                sale_date,
                total_revenue,
                total_orders,
                total_quantity
            FROM daily_sales
            ORDER BY sale_date DESC
            LIMIT ?
        """
        
        results = DatabaseConfig.execute_query(query, (limit,))
        
        # Reverse to get chronological order
        results.reverse()
        
        return jsonify({
            'status': 'success',
            'data': results
        }), 200
        
    except Exception as e:
        app.logger.error(f"Error fetching daily sales: {str(e)}")
        app.logger.error(traceback.format_exc())
        return jsonify({
            'status': 'error',
            'message': f'Error fetching daily sales: {str(e)}'
        }), 500


@app.route('/api/dashboard/top-products', methods=['GET'])
def get_top_products():
    """
    Get top selling products.
    
    Query params:
        limit: Number of products to return (default: 10)
        sort_by: 'revenue' or 'quantity' (default: 'revenue')
    
    Returns:
        JSON array of top products
    """
    try:
        limit = request.args.get('limit', 10, type=int)
        sort_by = request.args.get('sort_by', 'revenue', type=str)
        
        if sort_by == 'quantity':
            order_column = 'total_quantity'
        else:
            order_column = 'total_revenue'
        
        query = f"""
            SELECT 
                product_name,
                category,
                total_quantity,
                total_revenue,
                order_count
            FROM product_sales
            ORDER BY {order_column} DESC
            LIMIT ?
        """
        
        results = DatabaseConfig.execute_query(query, (limit,))
        
        return jsonify({
            'status': 'success',
            'data': results
        }), 200
        
    except Exception as e:
        app.logger.error(f"Error fetching top products: {str(e)}")
        app.logger.error(traceback.format_exc())
        return jsonify({
            'status': 'error',
            'message': f'Error fetching top products: {str(e)}'
        }), 500


@app.route('/api/dashboard/category-breakdown', methods=['GET'])
def get_category_breakdown():
    """
    Get sales breakdown by category.
    
    Returns:
        JSON array of category-wise sales
    """
    try:
        query = """
            SELECT 
                category,
                COUNT(*) as order_count,
                SUM(quantity) as total_quantity,
                SUM(total_amount) as total_revenue
            FROM clean_sales
            GROUP BY category
            ORDER BY total_revenue DESC
        """
        
        results = DatabaseConfig.execute_query(query)
        
        return jsonify({
            'status': 'success',
            'data': results
        }), 200
        
    except Exception as e:
        app.logger.error(f"Error fetching category breakdown: {str(e)}")
        app.logger.error(traceback.format_exc())
        return jsonify({
            'status': 'error',
            'message': f'Error fetching category breakdown: {str(e)}'
        }), 500


@app.route('/api/etl/logs', methods=['GET'])
def get_etl_logs():
    """
    Get ETL execution logs.
    
    Query params:
        limit: Number of logs to return (default: 20)
    
    Returns:
        JSON array of ETL logs
    """
    try:
        limit = request.args.get('limit', 20, type=int)
        
        query = """
            SELECT 
                id,
                run_id,
                start_time,
                end_time,
                status,
                records_processed,
                records_cleaned,
                error_message,
                file_name
            FROM etl_logs
            ORDER BY start_time DESC
            LIMIT ?
        """
        
        results = DatabaseConfig.execute_query(query, (limit,))
        
        return jsonify({
            'status': 'success',
            'data': results
        }), 200
        
    except Exception as e:
        app.logger.error(f"Error fetching ETL logs: {str(e)}")
        app.logger.error(traceback.format_exc())
        return jsonify({
            'status': 'error',
            'message': f'Error fetching ETL logs: {str(e)}'
        }), 500


@app.route('/api/sales/recent', methods=['GET'])
def get_recent_sales():
    """
    Get recent sales records.
    
    Query params:
        limit: Number of records to return (default: 50)
    
    Returns:
        JSON array of recent sales
    """
    try:
        limit = request.args.get('limit', 50, type=int)
        
        query = """
            SELECT 
                order_id,
                order_date,
                product_name,
                category,
                quantity,
                price,
                total_amount,
                customer_name
            FROM clean_sales
            ORDER BY order_date DESC, id DESC
            LIMIT ?
        """
        
        results = DatabaseConfig.execute_query(query, (limit,))
        
        return jsonify({
            'status': 'success',
            'data': results
        }), 200
        
    except Exception as e:
        app.logger.error(f"Error fetching recent sales: {str(e)}")
        app.logger.error(traceback.format_exc())
        return jsonify({
            'status': 'error',
            'message': f'Error fetching recent sales: {str(e)}'
        }), 500


@app.route('/api/files/list', methods=['GET'])
def list_uploaded_files():
    """
    Get list of all uploaded files.
    
    Returns:
        JSON array of uploaded files with metadata
    """
    try:
        upload_folder = app.config['UPLOAD_FOLDER']
        
        if not os.path.exists(upload_folder):
            return jsonify({
                'status': 'success',
                'files': []
            }), 200
        
        files_data = []
        
        for filename in os.listdir(upload_folder):
            filepath = os.path.join(upload_folder, filename)
            
            # Skip directories and hidden files
            if os.path.isdir(filepath) or filename.startswith('.'):
                continue
            
            # Get file metadata
            file_stats = os.stat(filepath)
            file_info = {
                'name': filename,
                'size': file_stats.st_size,
                'uploadDate': datetime.fromtimestamp(file_stats.st_mtime).isoformat(),
                'type': filename.rsplit('.', 1)[1].upper() if '.' in filename else 'UNKNOWN'
            }
            
            files_data.append(file_info)
        
        # Sort by upload date (newest first)
        files_data.sort(key=lambda x: x['uploadDate'], reverse=True)
        
        return jsonify({
            'status': 'success',
            'files': files_data
        }), 200
        
    except Exception as e:
        app.logger.error(f"Error listing files: {str(e)}")
        app.logger.error(traceback.format_exc())
        return jsonify({
            'status': 'error',
            'message': f'Error listing files: {str(e)}'
        }), 500


@app.route('/api/files/delete/<filename>', methods=['DELETE'])
def delete_file(filename):
    """
    Delete an uploaded file.
    
    Args:
        filename: Name of the file to delete
    
    Returns:
        JSON response with deletion status
    """
    try:
        # Secure the filename to prevent directory traversal
        filename = secure_filename(filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        
        # Check if file exists
        if not os.path.exists(filepath):
            return jsonify({
                'status': 'error',
                'message': f'File not found: {filename}'
            }), 404
        
        # Delete the file
        os.remove(filepath)
        
        return jsonify({
            'status': 'success',
            'message': f'File deleted successfully: {filename}'
        }), 200
        
    except Exception as e:
        app.logger.error(f"Error deleting file: {str(e)}")
        app.logger.error(traceback.format_exc())
        return jsonify({
            'status': 'error',
            'message': f'Error deleting file: {str(e)}'
        }), 500


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return jsonify({
        'status': 'error',
        'message': 'Endpoint not found'
    }), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors."""
    return jsonify({
        'status': 'error',
        'message': 'Internal server error'
    }), 500


if __name__ == '__main__':
    app.run(
        host=app.config['HOST'],
        port=app.config['PORT'],
        debug=app.config['DEBUG']
    )