from airflow import DAG
from airflow.operators.bash_operator import BashOperator
from datetime import datetime

default_args = {"start_date": datetime(2025, 11, 18)}

with DAG("pan_data_quality_dag", schedule_interval="@daily", default_args=default_args) as dag:

    run_pyspark = BashOperator(
        task_id="run_pyspark_script",
        bash_command="spark-submit /path/to/project/src/pan_cleaner.py"
    )

    run_pyspark
