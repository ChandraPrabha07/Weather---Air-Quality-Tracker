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
API to Mysql with cron and dashboard- 1
1. Prepare WSL Ubuntu Environment
Open Ubuntu WSL.
Update Ubuntu packages:
 sudo apt-get update
Upgrade installed packages: 
sudo apt-get upgrade -y
Install Python and pip: 
sudo apt-get install python3 python3-pip -y
Install Python virtual environment: 
sudo apt-get install python3-venv python3-full -y
2. Activate Airflow Environment
Activate the existing Airflow virtual environment: 
source ~/airflow_venv/bin/activate
Set Airflow home directory: 
export AIRFLOW_HOME=~/airflow
3. Prepare Weather Project Directory
Copy the Windows project into WSL: 
cp -r "/mnt/c/Weather & Air Quality Tracker" ~/weather-air-quality-tracker
Navigate to the project directory: 
cd ~/weather-air-quality-tracker
List project files: 
ls -la
4. Install Required Python Libraries
Install Requests: 
pip install requests
Install Pandas: 
pip install pandas
Install MySQL Connector: 
pip install mysql-connector-python
Verify library installations:
 python -c "import requests, pandas, mysql.connector; print('Libraries installed successfully')"
5. Install and Configure MySQL
Start MySQL: 
sudo service mysql start
Check MySQL status: 
sudo service mysql status
Open MySQL: 
sudo mysql
Create the weather database: 
CREATE DATABASE weather_db;
Select the database: 
USE weather_db;
Create the weather_observations table using the SQL schema.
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
Check the created table: SHOW TABLES;
Exit MySQL: EXIT;
6. Configure Weather API and MySQL Credentials
Navigate to the project directory: 
cd ~/weather-air-quality-tracker
Open the configuration file: 
nano config.py
Configure the OpenWeatherMap API key, latitude, longitude, MySQL host, port, username, password and database name.
7. Create the Weather Data Pipeline
Create the pipeline file: 
nano weather_pipeline.py
8. Test Python and MySQL Integration
Navigate to the project directory: 
cd ~/weather-air-quality-tracker
Activate the Airflow environment: 
source ~/airflow_venv/bin/activate
Open MySQL: 
sudo mysql
Select the database: 
USE weather_db;
Verify inserted weather records: 
SELECT * FROM weather_observations;
Check the total number of records: 
SELECT COUNT(*) FROM weather_observations;
9. Configure Apache Airflow DAG
Create the Airflow DAG directory: 
mkdir -p ~/airflow/dags
Create the DAG Python file:
 nano ~/airflow/dags/weather_to_mysql_dag.py
Add the Airflow DAG code.
Configure the execution schedule: schedule=timedelta(minutes=10)
Save the DAG file.
10. Verify Airflow DAG
List available DAGs: 
airflow dags list
11. Start and Execute Airflow
Start MySQL: 
sudo service mysql start
Activate the Airflow environment: 
source ~/airflow_venv/bin/activate
Set Airflow home: 
export AIRFLOW_HOME=~/airflow
Start Airflow standalone if it is not already running: 
airflow standalone
Open the Airflow dashboard: http://localhost:8080
Enable the weather_to_mysql DAG.
Trigger the DAG manually for the first execution.
Monitor the collect_weather task logs.
12. Verify Automatic MySQL Data Collection
Open MySQL: 
sudo mysql
Select the database: 
USE weather_db;
Display the latest weather records: 
SELECT * FROM weather_observations ORDER BY id DESC;
Count the collected records: 
SELECT COUNT(*) FROM weather_observations;
