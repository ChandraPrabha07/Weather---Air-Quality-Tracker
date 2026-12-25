
from datetime import timedelta
import pendulum

from airflow.sdk import DAG, task

import sys
from pathlib import Path

# Add project folder to Python path
PROJECT_DIR = Path.home() / "weather-air-quality-tracker"

sys.path.insert(0, str(PROJECT_DIR))


# Define Airflow DAG
with DAG(
    dag_id="weather_to_mysql",
    description="Fetch weather data and store it in MySQL every 10 minutes",

    schedule=timedelta(minutes=10),

    start_date=pendulum.datetime(
        2026, 12, 22,
        tz="Asia/Kolkata"
    ),

    catchup=False,

    max_active_runs=1,

    tags=["weather", "mysql", "api"]
) as dag:

    # Define Python task
    @task
    def collect_weather():

        from weather_pipeline import fetch_and_store_weather

        result = fetch_and_store_weather()

        print(result)

    # Execute task
    collect_weather()

