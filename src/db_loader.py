import sqlite3
import pandas as pd

DB_PATH = 'database/customer_data.db'

def get_connection():
    """Create and return database connection"""
    return sqlite3.connect(DB_PATH)

def create_tables():
    """Create database tables from schema"""
    conn = get_connection()
    with open('database/schema.sql', 'r') as f:
        conn.executescript(f.read())
    conn.commit()
    conn.close()

def load_dataframe_to_db(df, table_name='transactions'):
    """Load cleaned DataFrame into SQLite database"""
    conn = get_connection()
    df.to_sql(table_name, conn, if_exists='replace', index=False)
    conn.close()
    print(f"Loaded {len(df)} records into {table_name} table")

def execute_query(query):
    """Execute SQL query and return DataFrame"""
    conn = get_connection()
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df
