# scripts/load.py
import psycopg2
from psycopg2.extras import execute_values
import logging

# PostgreSQL connection parameters
conn_params = {
    'host': 'postgres',     # matches the Docker service name in docker-compose
    'database': 'etl_db',
    'user': 'postgres',
    'password': 'postgres',
    'port': 5432
}

def load_to_postgres(df, table_name):
    """Insert a DataFrame into PostgreSQL"""
    try:
        conn = psycopg2.connect(**conn_params)
        cursor = conn.cursor()

        # Create table if not exists (simple example)
        cols = ', '.join(f"{col} TEXT" for col in df.columns)
        cursor.execute(f"CREATE TABLE IF NOT EXISTS {table_name} ({cols});")

        # Insert all rows
        records = df.to_records(index=False)
        execute_values(cursor, f"INSERT INTO {table_name} VALUES %s", records)

        conn.commit()
        cursor.close()
        conn.close()
        logging.info(f"{len(df)} records inserted into {table_name}")

    except Exception as e:
        logging.error(f"Error inserting into PostgreSQL: {str(e)}")
        raise