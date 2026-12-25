# Weather & Air Quality Tracker

A beginner Python project that fetches live weather data using an API and processes it using Pandas.

---

## What I Learned

### 1. Calling an API with `requests`
- Used the **OpenWeatherMap API** to get real-time weather data for a location using latitude and longitude.
- Learned how to send a GET request with parameters like API key, coordinates, and units.
- Used `timeout` to avoid the program hanging forever if the API is slow.
- Used `raise_for_status()` to automatically catch bad responses (like 404 or 401 errors).

### 2. Error Handling with `try/except`
- Wrapped the API call in a `try/except` block so the program doesn't crash silently.
- If something goes wrong (no internet, wrong API key, etc.), it prints a clear error and exits.

### 3. Parsing JSON Data
- The API returns data in **JSON format** (like a Python dictionary).
- Used `.get()` to safely pull out values like temperature, humidity, wind speed, etc.

### 4. Working with Pandas
- Converted the extracted data into a **Pandas DataFrame** — like a table with rows and columns.
- Learned that even a single record can be put into a DataFrame using `pd.DataFrame([record])`.

### 5. Data Preprocessing
- **Timestamp conversion** — The API gives time as a Unix number (seconds since 1970). Converted it to a readable date/time using `pd.to_datetime()`.
- **Handling missing values** — Filled any missing numbers with the median value so the data stays clean.
- **Removing duplicates** — Used `drop_duplicates()` to avoid repeated rows.
- **Rounding numbers** — Rounded all numeric values to 2 decimal places for cleaner output.

### 6. Keeping Secrets Safe
- Learned to **never hardcode API keys** directly in the main file.
- Moved the API key and coordinates to a separate `config.py` file.
- Added `config.py` to `.gitignore` so it never gets pushed to GitHub.

### 7. Streamlit Basics (`dashboard.py`, `sales.py`)
- Learned how to build simple **interactive web dashboards** using Streamlit.
- Used `st.metric()`, `st.dataframe()`, `st.line_chart()`, `st.bar_chart()` to display data visually.
- Used `st.selectbox()` for dropdowns and `st.sidebar.slider()` for sidebar controls.

---

## Files

| File | Purpose |
|---|---|
| `weather_api.py` | Fetches and processes live weather data |
| `dashboard.py` | Simple expense tracker dashboard (Streamlit) |
| `sales.py` | Charts and interactive widgets demo (Streamlit) |
| `config.py` | Stores API key and location (**not pushed to GitHub**) |

---

## How to Run

```bash
# Install dependencies
pip install requests pandas streamlit

# Run weather script
python weather_api.py

# Run dashboard
streamlit run dashboard.py
```
---

## API to MySQL with Airflow — Setup Guide

### 1. Prepare WSL Ubuntu Environment

WSL (Windows Subsystem for Linux) lets you run Linux on Windows. This step sets up the Ubuntu environment with Python and the tools needed to run the project.

Open Ubuntu WSL and run:

```bash
sudo apt-get update
sudo apt-get upgrade -y
sudo apt-get install python3 python3-pip -y
sudo apt-get install python3-venv python3-full -y
```

### 2. Activate Airflow Environment

Activates the existing Airflow virtual environment and tells Airflow where its home directory is.

```bash
source ~/airflow_venv/bin/activate
export AIRFLOW_HOME=~/airflow
```

### 3. Prepare Weather Project Directory

Copies the Windows project folder into the WSL Linux environment so it can be run from there.

```bash
cp -r "/mnt/c/Weather & Air Quality Tracker" ~/weather-air-quality-tracker
cd ~/weather-air-quality-tracker
ls -la
```

### 4. Install Required Python Libraries

Installs the Python packages needed for fetching weather data, processing it, and storing it in MySQL.

```bash
pip install requests
pip install pandas
pip install mysql-connector-python

# Verify installations
python -c "import requests, pandas, mysql.connector; print('Libraries installed successfully')"
```

### 5. Install and Configure MySQL

Starts MySQL and creates the database and table that will store the weather data collected by the pipeline.

```bash
sudo service mysql start
sudo service mysql status
sudo mysql
```

Inside MySQL shell:

```sql
CREATE DATABASE weather_db;
USE weather_db;

CREATE TABLE weather_observations (
    weather_timestamp DATETIME PRIMARY KEY,
    city VARCHAR(100),
    temperature FLOAT,
    feels_like FLOAT,
    min_temperature FLOAT,
    max_temperature FLOAT,
    humidity INT,
    pressure INT,
    wind_speed FLOAT,
    wind_direction INT,
    cloudiness INT,
    weather_description VARCHAR(100),
    visibility INT,
    collected_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

SHOW TABLES;
EXIT;
```

### 6. Configure Weather API and MySQL Credentials

Stores the API key and MySQL connection details in `config.py` so they are not hardcoded in the main script.

```bash
cd ~/weather-air-quality-tracker
nano config.py
```

Add your OpenWeatherMap API key, latitude, longitude, MySQL host, port, username, password, and database name.

### 7. Create the Weather Data Pipeline

Creates the Python script that fetches weather data from the API and inserts it into the MySQL database.

```bash
nano weather_pipeline.py
```

### 8. Test Python and MySQL Integration

Runs the pipeline manually to verify that data is being fetched from the API and inserted into MySQL correctly before automating it.

```bash
cd ~/weather-air-quality-tracker
source ~/airflow_venv/bin/activate
sudo mysql
```

Inside MySQL shell:

```sql
USE weather_db;
SELECT * FROM weather_observations;
SELECT COUNT(*) FROM weather_observations;
```

### 9. Configure Apache Airflow DAG

Creates an Airflow DAG (Directed Acyclic Graph) — a scheduled workflow that automatically runs the weather pipeline every 10 minutes.

```bash
mkdir -p ~/airflow/dags
nano ~/airflow/dags/weather_to_mysql_dag.py
```

- Add the Airflow DAG code
- Set execution schedule: `schedule=timedelta(minutes=10)`
- Save the file

### 10. Verify Airflow DAG

Confirms that Airflow has detected and registered the DAG file correctly.

```bash
airflow dags list
```

### 11. Start and Execute Airflow

Starts Airflow and triggers the DAG for the first time. The web dashboard lets you monitor each run and check logs.

```bash
sudo service mysql start
source ~/airflow_venv/bin/activate
export AIRFLOW_HOME=~/airflow
airflow standalone
```

- Open the Airflow dashboard: http://localhost:8080
- Enable the `weather_to_mysql` DAG
- Trigger the DAG manually for the first execution
- Monitor the `collect_weather` task logs

### 12. Verify Automatic MySQL Data Collection

Checks that the DAG is running on schedule and weather records are being automatically inserted into MySQL every 10 minutes.

```sql
USE weather_db;
SELECT * FROM weather_observations ORDER BY id DESC;
SELECT COUNT(*) FROM weather_observations;
```
