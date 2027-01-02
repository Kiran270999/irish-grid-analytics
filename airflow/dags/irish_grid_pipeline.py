from datetime import datetime, timedelta

from airflow.providers.standard.operators.bash import BashOperator
from airflow.sdk import DAG

PROJECT = "/opt/airflow/project"
VENV = "/home/airflow/project-venv/bin"

default_args = {
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="irish_grid_pipeline",
    description="Load new EirGrid data, rebuild the dbt warehouse and retrain the demand forecast",
    schedule="0 6 * * *",
    start_date=datetime(2027, 1, 1),
    catchup=False,
    default_args=default_args,
    tags=["irish-grid"],
) as dag:

    load_eirgrid = BashOperator(
        task_id="load_eirgrid",
        bash_command=f"cd {PROJECT} && {VENV}/python ingestion/run_eirgrid.py",
    )

    dbt_build = BashOperator(
        task_id="dbt_build",
        bash_command=(
            f"cd {PROJECT}/dbt && {VENV}/dbt build "
            "--target-path /tmp/dbt_target --log-path /tmp/dbt_logs"
        ),
    )

    train_forecast = BashOperator(
        task_id="train_forecast",
        bash_command=f"cd {PROJECT} && {VENV}/python ml/train_forecast.py",
    )

    load_eirgrid >> dbt_build >> train_forecast