from datetime import datetime
from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator


def log_completion():
    print("Data pipeline complete.")


with DAG(
    dag_id="customer_analytics_pipeline",
    start_date=datetime(2024, 1, 1),
    schedule=None,  # manual trigger only, for this demo
    catchup=False,
    tags=["ecommerce", "analytics"],
) as dag:

    ingest_raw_data = BashOperator(
        task_id="ingest_raw_data",
        bash_command='echo "Raw data ingested"',
    )

    run_dbt_models = BashOperator(
        task_id="run_dbt_models",
        bash_command='echo "Running dbt run... staging models built successfully"',
    )

    pipeline_complete = PythonOperator(
        task_id="pipeline_complete",
        python_callable=log_completion,
    )

    ingest_raw_data >> run_dbt_models >> pipeline_complete