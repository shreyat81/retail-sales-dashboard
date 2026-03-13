def load_data_to_db(data, db_connection):
    """
    Load the cleaned data into the SQLite database.
    
    Parameters:
    data (DataFrame): The cleaned data to be loaded.
    db_connection (sqlite3.Connection): The SQLite database connection.
    """
    # Example implementation
    data.to_sql('sales_data', db_connection, if_exists='replace', index=False)

def main():
    """
    Main function to execute the data loading process.
    """
    import sqlite3
    import pandas as pd

    # Connect to the SQLite database
    db_connection = sqlite3.connect('path_to_your_database.db')

    # Load cleaned data (this should be replaced with actual cleaned data)
    cleaned_data = pd.DataFrame()  # Placeholder for cleaned data

    # Load data into the database
    load_data_to_db(cleaned_data, db_connection)

    # Close the database connection
    db_connection.close()

if __name__ == "__main__":
    main()