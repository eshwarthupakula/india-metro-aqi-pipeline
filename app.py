import streamlit as st
import pandas as pd
from pathlib import Path
import re

st.set_page_config(page_title="India Metro AQI Pipeline", layout="wide")
st.title("India Metro AQI Pipeline")
st.write("Live dashboard | Open-Meteo API -> AWS Lambda -> S3 Parquet -> Athena")

files = list(Path(".").rglob("*.parquet"))
frames = []
for f in files:
    df = pd.read_parquet(f)
    if "city" not in df.columns:
        m = re.search(r"city=([^/]+)", str(f))
        df["city"] = m.group(1) if m else "unknown"
    frames.append(df)

data = pd.concat(frames, ignore_index=True)
data["time"] = pd.to_datetime(data["time"])
data = data.sort_values("time")

city = st.selectbox("Select City", sorted(data["city"].unique()))
city_data = data[data["city"] == city]

col1, col2, col3 = st.columns(3)
col1.metric("Avg PM2.5", round(city_data["pm2_5"].mean(), 1))
col2.metric("Avg PM10", round(city_data["pm10"].mean(), 1))
col3.metric("Avg NO2", round(city_data["nitrogen_dioxide"].mean(), 1))

st.subheader(f"{city.title()} - Hourly Pollution Trend")
st.line_chart(city_data.set_index("time")[["pm2_5", "pm10", "nitrogen_dioxide"]])

st.subheader("Average PM2.5 by City")
st.bar_chart(data.groupby("city")["pm2_5"].mean())

st.subheader("Raw Data")
st.dataframe(city_data, use_container_width=True)
