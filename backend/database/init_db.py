import sqlite3
import os
from datetime import datetime


class DatabaseInitializer:
    """Initialize and manage SQLite database for the retail sales dashboard."""
    
    def __init__(self, db_path=None):
        """
        Initialize database connection.
        
        Args:
            db_path: Path to SQLite database file (defaults to backend/database/sales.db)
        """
        if db_path is None:
            base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
            self.db_path = os.path.join(base_dir, 'backend', 'database', 'sales.db')
            self.schema_path = os.path.join(base_dir, 'backend', 'database', 'schema.sql')
        else:
            self.db_path = db_path
            self.schema_path = os.path.join(os.path.dirname(db_path), 'schema.sql')
        
    def create_database(self):
        """Create database and all tables from schema file."""
        try:
            # Ensure database directory exists
            db_dir = os.path.dirname(self.db_path)
            if db_dir and not os.path.exists(db_dir):
                os.makedirs(db_dir)
                print(f"✓ Created directory: {db_dir}")
            
            # Read schema file
            if not os.path.exists(self.schema_path):
                raise FileNotFoundError(f"Schema file not found: {self.schema_path}")
            
            with open(self.schema_path, 'r') as f:
                schema_sql = f.read()
            
            # Connect and execute schema
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Execute schema (split by semicolon to handle multiple statements)
            cursor.executescript(schema_sql)
            
            conn.commit()
            print(f"✓ Database created successfully at: {self.db_path}")
            
            # Verify tables were created
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
            tables = cursor.fetchall()
            print(f"\n✓ Tables created: {len(tables)}")
            for table in tables:
                print(f"  - {table[0]}")
            
            conn.close()
            return True
            
        except Exception as e:
            print(f"✗ Error creating database: {str(e)}")
            return False
    
    def reset_database(self):
        """Drop all tables and recreate from schema."""
        try:
            if os.path.exists(self.db_path):
                os.remove(self.db_path)
                print(f"✓ Removed existing database: {self.db_path}")
            
            return self.create_database()
            
        except Exception as e:
            print(f"✗ Error resetting database: {str(e)}")
            return False
    
    def check_connection(self):
        """Test database connection and print basic info."""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Get table count
            cursor.execute("SELECT COUNT(*) FROM sqlite_master WHERE type='table';")
            table_count = cursor.fetchone()[0]
            
            print(f"\n✓ Database connection successful")
            print(f"✓ Total tables: {table_count}")
            
            # Get row counts for each table
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
            tables = cursor.fetchall()
            
            print("\nTable row counts:")
            for table in tables:
                table_name = table[0]
                cursor.execute(f"SELECT COUNT(*) FROM {table_name};")
                count = cursor.fetchone()[0]
                print(f"  - {table_name}: {count} rows")
            
            conn.close()
            return True
            
        except Exception as e:
            print(f"✗ Database connection failed: {str(e)}")
            return False


def main():
    """Main function to initialize database."""
    print("=" * 60)
    print("Retail Sales Dashboard - Database Initialization")
    print("=" * 60)
    
    db_init = DatabaseInitializer()
    
    # Create database
    print("\n[1] Creating database...")
    success = db_init.create_database()
    
    if success:
        # Check connection
        print("\n[2] Verifying database...")
        db_init.check_connection()
        
        print("\n" + "=" * 60)
        print("✓ Database initialization complete!")
        print("=" * 60)
    else:
        print("\n✗ Database initialization failed!")


if __name__ == "__main__":
    main()
