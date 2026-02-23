"""
Retail Sales Data Pipeline DAG
Orchestrates: Ingest → Clean → Validate → Load → Transform
"""
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta
import sys

sys.path.insert(0, '/opt/airflow/src')

from ingest.ingest_sales import ingest_sales_data
from transform.clean_sales import transform_sales_data
from quality.validate_sales import validate_sales_data
from load.load_to_postgres import load_to_postgres


default_args = {
    'owner': 'data-engineering',
    'depends_on_past': False,
    'start_date': datetime(2024, 1, 1),
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

dag = DAG(
    'sales_pipeline',
    default_args=default_args,
    description='End-to-end retail sales data pipeline',
    schedule_interval='@daily',
    catchup=False,
    tags=['sales', 'etl', 'data-lake'],
)

# Task 1: Ingest raw data to MinIO (RAW layer)
ingest_task = PythonOperator(
    task_id='ingest_raw_data',
    python_callable=ingest_sales_data,
    dag=dag,
)

# Task 2: Transform data (RAW → CLEAN → CURATED)
transform_task = PythonOperator(
    task_id='transform_data',
    python_callable=transform_sales_data,
    dag=dag,
)

# Task 3: Validate data quality
validate_task = PythonOperator(
    task_id='validate_data_quality',
    python_callable=validate_sales_data,
    dag=dag,
)

# Task 4: Load to Postgres warehouse
load_task = PythonOperator(
    task_id='load_to_warehouse',
    python_callable=load_to_postgres,
    dag=dag,
)

# Task 5: Run dbt models
dbt_run_task = BashOperator(
    task_id='dbt_run_models',
    bash_command='cd /opt/airflow/dbt && dbt run --profiles-dir .',
    dag=dag,
)

# Task 6: Run dbt tests
dbt_test_task = BashOperator(
    task_id='dbt_test_models',
    bash_command='cd /opt/airflow/dbt && dbt test --profiles-dir .',
    dag=dag,
)

# Define task dependencies
ingest_task >> transform_task >> validate_task >> load_task >> dbt_run_task >> dbt_test_task
