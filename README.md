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
