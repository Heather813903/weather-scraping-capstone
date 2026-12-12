import streamlit as st
import pandas as pd
import plotly.express as px
import sqlite3

# Configure dashboard layout
st.set_page_config(
    page_title="Worldwide Weather Explorer",
    layout="wide"
)

# Load cleaned weather data from SQLite
with sqlite3.connect("weather.db") as conn:
    df = pd.read_sql_query("SELECT * FROM weather", conn)

conn.close()

# Dashboard title and description
st.title("Worldwide Weather Explorer")

st.write(
    "Explore temperatures and wind speeds across cities "
    "around the world using collected weather data."
)

# Sidebar filters
st.sidebar.header("Filter Options")

countries = ["All Countries"] + sorted(df["Country"].unique().tolist())

selected_country = st.sidebar.selectbox(
    "Select Country", countries
)

# Filter data by country
if selected_country == "All Countries":
    filtered_df = df.copy()
else:
    filtered_df = df[df["Country"] == selected_country]

# Temperature range slider
min_temp = int(df["Temperature"].min())
max_temp = int(df["Temperature"].max())

temperature_range = st.sidebar.slider(
    "Temperature Range (°F)",
    min_temp,
    max_temp,
    (min_temp, max_temp)
)

# Filter data by temperature
filtered_df = filtered_df[
    (filtered_df["Temperature"] >= temperature_range[0]) &
    (filtered_df["Temperature"] <= temperature_range[1])
]

# Display summary metrics
st.subheader("Weather Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Cities", len(filtered_df))

with col2:
    st.metric(
        "Average Temperature",
        f"{filtered_df['Temperature'].mean():.1f} °F"
        if not filtered_df.empty else "N/A"
    )

with col3:
    st.metric(
        "Average Wind Speed",
        f"{filtered_df['Wind Speed'].mean():.1f} mph"
        if not filtered_df.empty else "N/A"
    )

# Display filtered weather data
st.subheader("Worldwide Weather Data")
st.dataframe(filtered_df)