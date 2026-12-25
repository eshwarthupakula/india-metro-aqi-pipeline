import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path("lambda_function").resolve()))
from config import CITIES

def test_four_cities():
    assert len(CITIES) == 4
    assert {c["city"] for c in CITIES} == {
        "hyderabad", "bengaluru", "mumbai", "delhi"
    }

def test_coordinates_valid():
    for city in CITIES:
        assert -90 <= city["latitude"] <= 90
        assert -180 <= city["longitude"] <= 180

def test_parquet_data():
    df = pd.read_parquet("data/aqi")
    assert len(df) == 96
    assert df.isna().sum().sum() == 0
    assert df.duplicated(subset=["city", "time"]).sum() == 0

def test_no_negative_values():
    df = pd.read_parquet("data/aqi")
    assert (df[["pm2_5", "pm10", "nitrogen_dioxide"]] >= 0).all().all()