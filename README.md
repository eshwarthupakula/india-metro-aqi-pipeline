## Live Demo
**Dashboard:** https://india-metro-aqi-pipeline.streamlit.app
# India Metro AQI Pipeline

[![CI](https://github.com/eshwarthupakula/india-metro-aqi-pipeline/actions/workflows/ci.yml/badge.svg)](https://github.com/eshwarthupakula/india-metro-aqi-pipeline/actions/workflows/ci.yml)

An end-to-end data pipeline that ingests hourly air quality data for
Hyderabad, Bengaluru, Mumbai and Delhi, transforms it to partitioned
Parquet, and validates it with automated data quality checks and tests.

## Architecture

Open-Meteo Air Quality API -> Python ingestion -> CSV (raw)
-> Parquet partitioned by city -> Data quality checks -> SQL analytics (Athena)

## Tech Stack

- Python, Pandas, PyArrow, Requests
- Parquet (partitioned by city)
- Pytest for unit tests
- GitHub Actions for CI
- SQL for Athena analytics

## Project Structure

- lambda_function/ - ingestion and Parquet transformation
- data/aqi/ - Parquet data, partitioned by city
- data_quality/ - null, negative and duplicate checks
- sql_analytics/ - Athena table and trend queries
- tests/ - Pytest test suite

## How to Run

    pip install -r requirements.txt
    python lambda_function/ingest_aqi.py
    python lambda_function/transform_to_parquet.py
    python data_quality/checks.py
    pytest tests/ -v

## Data Quality

- 96 hourly records (24 hours x 4 cities)
- 0 null values
- 0 negative pollutant values
- 0 duplicate city + time records
## AWS Deployment
- Parquet data uploaded to Amazon S3, partitioned by city/year/month/day
- External table created in Amazon Athena (aqi_db.aqi)
- Partitions loaded with MSCK REPAIR TABLE

## Key Findings (23 Dec 2026)
- Delhi avg PM2.5: 306.1 (worst, peak 412.6 at 07:00)
- Mumbai avg PM2.5: 64.75
- Hyderabad avg PM2.5: 53.12
- Bengaluru avg PM2.5: 33.7 (cleanest)
- Partition pruning cut data scanned from 1.78 KB to 0.50 KB
