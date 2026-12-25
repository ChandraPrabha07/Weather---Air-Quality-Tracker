
import requests
import pandas as pd
import mysql.connector

from datetime import datetime, timezone

from config import (
    API_KEY,
    LAT,
    LON,
    DB_HOST,
    DB_PORT,
    DB_USER,
    DB_PASSWORD,
    DB_NAME
)


def fetch_and_store_weather():

    # 1. API CONFIGURATION

    URL = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "lat": LAT,
        "lon": LON,
        "appid": API_KEY,
        "units": "metric"
    }

    # 2. FETCH WEATHER DATA

    response = requests.get(
        URL,
        params=params,
        timeout=15
    )

    response.raise_for_status()

    data = response.json()

    print("Weather API data fetched successfully!")

    # 3. EXTRACT REQUIRED DATA

    weather_record = {
        "city": data.get("name"),

        "temperature": data.get("main", {}).get("temp"),
        "feels_like": data.get("main", {}).get("feels_like"),

        "min_temperature": data.get("main", {}).get("temp_min"),
        "max_temperature": data.get("main", {}).get("temp_max"),

        "humidity": data.get("main", {}).get("humidity"),
        "pressure": data.get("main", {}).get("pressure"),

        "wind_speed": data.get("wind", {}).get("speed"),
        "wind_direction": data.get("wind", {}).get("deg"),

        "cloudiness": data.get("clouds", {}).get("all"),

        "weather_description": data.get("weather", [{}])[0].get("description"),

        "visibility": data.get("visibility"),

        "weather_timestamp": data.get("dt"),

        "collected_at": datetime.now(timezone.utc)
    }

    # 4. CREATE PANDAS DATAFRAME

    df = pd.DataFrame([weather_record])

    # 5. PREPROCESS DATA

    # Convert Unix timestamp into UTC datetime
    df["weather_timestamp"] = pd.to_datetime(
        df["weather_timestamp"],
        unit="s",
        utc=True
    ).dt.tz_localize(None)

    # Convert collection timestamp into MySQL-compatible UTC datetime
    df["collected_at"] = (
        pd.to_datetime(df["collected_at"], utc=True)
        .dt.tz_localize(None)
    )

    # Convert numerical columns
    numeric_columns = [
        "temperature",
        "feels_like",
        "min_temperature",
        "max_temperature",
        "humidity",
        "pressure",
        "wind_speed",
        "wind_direction",
        "cloudiness",
        "visibility"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    # Round temperature and wind speed
    df["temperature"] = df["temperature"].round(2)
    df["feels_like"] = df["feels_like"].round(2)
    df["wind_speed"] = df["wind_speed"].round(2)

    # Preserve missing measurements instead of inventing values
    df = df.astype(object).where(pd.notna(df), None)

    print("\nProcessed Weather Data:")
    print(df.to_string(index=False))

    # 6. CONNECT TO MYSQL

    connection = mysql.connector.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME
    )

    cursor = connection.cursor()

    # 7. INSERT DATA INTO MYSQL

    insert_query = """
        INSERT INTO weather_observations (
            city,
            temperature,
            feels_like,
            min_temperature,
            max_temperature,
            humidity,
            pressure,
            wind_speed,
            wind_direction,
            cloudiness,
            weather_description,
            visibility,
            weather_timestamp,
            collected_at
        )
        VALUES (
            %s, %s, %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s, %s, %s
        )
    """

    record = df.iloc[0].tolist()

    cursor.execute(insert_query, record)

    connection.commit()

    print("\nWeather data inserted into MySQL successfully!")

    # 8. DISPLAY INSERTION DETAILS

    print("Inserted Record ID:", cursor.lastrowid)

    cursor.close()
    connection.close()

    print("MySQL connection closed.")

    return "Weather collection and MySQL insertion completed."

