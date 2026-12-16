
import requests
import pandas as pd
from datetime import datetime, timezone

# 1. API CONFIGURATION

API_KEY = "YOUR_API_KEY"

LAT = 11.0168
LON = 76.9558

URL = "https://api.openweathermap.org/data/2.5/weather"

params = {
    "lat": LAT,
    "lon": LON,
    "appid": API_KEY,
    "units": "metric"
}

# 2. FETCH WEATHER DATA

try:
    response = requests.get(
        URL,
        params=params,
        timeout=15
    )

    response.raise_for_status()

    data = response.json()

    print("Weather Data Fetched Successfully!")

except requests.exceptions.RequestException as e:
    print("API Error:", e)
    raise SystemExit(1)

# 3. EXTRACT REQUIRED DATA

weather_record = {
    "City": data.get("name"),
    "Temperature": data.get("main", {}).get("temp"),
    "Feels Like": data.get("main", {}).get("feels_like"),
    "Min Temperature": data.get("main", {}).get("temp_min"),
    "Max Temperature": data.get("main", {}).get("temp_max"),
    "Humidity": data.get("main", {}).get("humidity"),
    "Pressure": data.get("main", {}).get("pressure"),
    "Wind Speed": data.get("wind", {}).get("speed"),
    "Wind Direction": data.get("wind", {}).get("deg"),
    "Cloudiness": data.get("clouds", {}).get("all"),
    "Weather": data.get("weather", [{}])[0].get("description"),
    "Visibility": data.get("visibility"),
    "Timestamp": data.get("dt")
}

# 4. CREATE PANDAS DATAFRAME

df = pd.DataFrame([weather_record])

# 5. DATA PREPROCESSING

# Convert Unix timestamp to readable UTC datetime
df["Timestamp"] = pd.to_datetime(
    df["Timestamp"],
    unit="s",
    utc=True
)

# Handle missing values
numeric_columns = df.select_dtypes(
    include="number"
).columns

df[numeric_columns] = df[numeric_columns].fillna(
    df[numeric_columns].median()
)

# Remove duplicate records
df = df.drop_duplicates()

# Round numerical values
df[numeric_columns] = df[numeric_columns].round(2)

# Add collection timestamp
df["Collected At"] = datetime.now(timezone.utc)

# 6. DISPLAY FINAL RESULTS

print("\n========== WEATHER DATA ==========")

print(df.T.to_string())

print("\n========== DATA SUMMARY ==========")

print("Total Records:", len(df))
print("Total Columns:", len(df.columns))
print("Missing Values:", df.isnull().sum().sum())

print("\nData Types:")
print(df.dtypes)

print("\nWeather data fetching and preprocessing completed!")
