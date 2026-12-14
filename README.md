# weather-scraping-capstone
CTD Python Data Analysis Web Scraping Capstone


## Project Overview

This project uses Selenium to collect weather data from Time and Date's Weather Around the World website and Pandas to clean and transform the data.

## Data Collected

- City
- Country
- Temperature (°F)
- Wind Speed (mph)

## Setup

This project uses Python 3.13 and the following packages:

```bash
pip install -r requirements.txt
```

## How to Run

Run the scraping script:

```bash
python get_weather.py
```

This creates a raw CSV file named `weather_raw.csv`.

Run the data cleaning script:

```bash
python clean_weather.py
```

## Data Cleaning

- Check for missing values and duplicates.
- Remove measurement units.
- Convert temperature and wind speed to numeric values.
- Remove malformed entries.
- Display data before and after cleaning.

## Current Progress

The initial scrape collected 141 records. All 141 records were retained after cleaning.

The raw CSV is generated locally and is not currently included in the repository pending clarification of data redistribution permissions.

## Data Source

https://www.timeanddate.com/weather/

## SQLite Database

The cleaning script saves the cleaned and transformed weather
data to a SQLite database named `weather.db`.

The database contains a table named `weather` with 141 records.
Running the script again replaces the existing table to prevent
duplicate records.

The database is generated locally and is not included in the
repository pending clarification of data redistribution permissions.

## Raw and Cleaned Database Tables

The weather.db SQLite database contains two tables:

- weather_raw: Original weather data imported from the CSV file.
- weather: Cleaned and transformed weather data.

Both tables contain 141 records. No missing values or duplicate
records were found. Temperature and Wind Speed were converted
from strings to integers after removing their measurement units.

## Interactive Streamlit Dashboard

The Worldwide Weather Explorer dashboard uses Streamlit and Plotly to visualize cleaned weather data stored in the SQLite database.

### How to Run the Dashboard

After running the scraping and data cleaning scripts, launch the dashboard:

```bash
streamlit run streamlit_app.py
```

### Dashboard Features

- Interactive country filter
- Interactive temperature range slider
- Total cities, average temperature, and average wind speed
- Bar chart displaying the top 10 warmest cities
- Scatter plot comparing temperature and wind speed
- Histogram displaying temperature distribution
- Filtered weather data table

All visualizations and summary metrics update based on the selected filters.

The dashboard displays previously collected weather data rather than live weather conditions.

### Dashboard Screenshot

![Worldwide Weather Explorer Dashboard](dashboard.png)

