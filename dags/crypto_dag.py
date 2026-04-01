# Fichier DAG 

from datetime import datetime
from airflow import DAG
from airflow.operators.python import PythonOperator  #affiche une erreur sur python mais pas sur airflow

import sys
sys.path.append("/opt/airflow")
# Importer le script crypto_pipeline
from scripts.crypto_pipeline import run_pipeline

# DAG
with DAG(
    dag_id="crypto_pipeline",
    start_date=datetime(2026, 3, 29),
    schedule_interval="@hourly", # exécution toute les minutes : schedule_interval="* * * * *",
    catchup=False
) as dag:

    pipeline_task = PythonOperator(
        task_id="run_crypto_pipeline",
        python_callable=run_pipeline
    )

    pipeline_task