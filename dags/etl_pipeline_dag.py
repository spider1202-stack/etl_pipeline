from airflow import DAG
from airflow.operators.python_operator import PythonOperator
from datetime import datetime
from scripts.extract import extract_csv, extract_json, extract_api
from scripts.transform import clean_data, normalize_data, aggregate_data
from scripts.load import load_to_postgres
from scripts.utils import logging

conn_params = {
    'host': 'postgres',
    'database': 'etl_db',
    'user': 'postgres',
    'password': 'postgres',
    'port': 5432
}

def etl_task():
    try:
        # Extract
        csv_df = extract_csv('/opt/airflow/data_sources/sample_data.csv')
        json_df = extract_json('/opt/airflow/data_sources/sample_data.json')
        api_df = extract_api('https://jsonplaceholder.typicode.com/users')

        # Combine all data
        df = pd.concat([csv_df, json_df, api_df], ignore_index=True)
        
        # Transform
        df = clean_data(df)
        df = normalize_data(df)
        df = aggregate_data(df, group_by_col='id', agg_col='id')
        
        # Load
        load_to_postgres(df, 'final_table', conn_params)
        logging.info("ETL task completed successfully")
    except Exception as e:
        logging.error(f"ETL task failed: {str(e)}")
        raise

dag = DAG(
    'etl_pipeline',
    description='Full ETL pipeline DAG',
    schedule_interval='@daily',
    start_date=datetime(2026, 1, 1),
    catchup=False
)

run_etl = PythonOperator(task_id='run_etl', python_callable=etl_task, dag=dag)