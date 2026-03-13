from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
from etl.pipeline import run_etl_pipeline

default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'start_date': datetime(2023, 10, 1),
    'retries': 1,
}

dag = DAG(
    'retail_sales_etl',
    default_args=default_args,
    description='A simple ETL DAG for retail sales data',
    schedule_interval='@daily',
)

etl_task = PythonOperator(
    task_id='run_etl',
    python_callable=run_etl_pipeline,
    dag=dag,
)

etl_task