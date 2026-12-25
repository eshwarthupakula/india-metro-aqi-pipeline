import pandas as pd

df = pd.read_csv("lambda_function/aqi.csv", parse_dates=["time"])

df["year"] = df["time"].dt.year
df["month"] = df["time"].dt.month
df["day"] = df["time"].dt.day

df.to_parquet(
    "data/aqi",
    partition_cols=["city", "year", "month", "day"],
    index=False,
)

print("rows:", len(df))
print(df.head())