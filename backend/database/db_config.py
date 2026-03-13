import sqlite3
import os
from contextlib import contextmanager


class DatabaseConfig:
    """Database configuration and connection manager."""
    
    # Get absolute path to database file
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    DB_PATH = os.path.join(BASE_DIR, 'backend', 'database', 'sales.db')
    
    @staticmethod
    @contextmanager
    def get_connection():
        """
        Context manager for database connections.
        
        Usage:
            with DatabaseConfig.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM clean_sales")
        """
        conn = sqlite3.connect(DatabaseConfig.DB_PATH)
        conn.row_factory = sqlite3.Row  # Enable column access by name
        try:
            yield conn
            conn.commit()
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
    
    @staticmethod
    def execute_query(query, params=None):
        """
        Execute a query and return results.
        
        Args:
            query: SQL query string
            params: Query parameters (optional)
            
        Returns:
            List of rows as dictionaries
        """
        with DatabaseConfig.get_connection() as conn:
            cursor = conn.cursor()
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            
            # Convert rows to dictionaries
            columns = [description[0] for description in cursor.description]
            results = []
            for row in cursor.fetchall():
                results.append(dict(zip(columns, row)))
            
            return results
    
    @staticmethod
    def execute_insert(query, params=None):
        """
        Execute an insert query and return the last row id.
        
        Args:
            query: SQL insert query string
            params: Query parameters (optional)
            
        Returns:
            Last inserted row id
        """
        with DatabaseConfig.get_connection() as conn:
            cursor = conn.cursor()
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            return cursor.lastrowid
    
    @staticmethod
    def execute_many(query, params_list):
        """
        Execute a query multiple times with different parameters.
        
        Args:
            query: SQL query string
            params_list: List of parameter tuples
            
        Returns:
            Number of rows affected
        """
        with DatabaseConfig.get_connection() as conn:
            cursor = conn.cursor()
            cursor.executemany(query, params_list)
            return cursor.rowcount
