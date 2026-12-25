import pandas as pd

df = pd.read_parquet("data/aqi")

print("rows:", len(df))
print("cities:", sorted(df["city"].unique()))

nulls = df.isna().sum()
print("\nNulls:")
print(nulls)

numeric_cols = ["pm2_5", "pm10", "nitrogen_dioxide"]
negatives = (df[numeric_cols] < 0).sum()
print("\nNegatives:")
print(negatives)

duplicates = df.duplicated(subset=["city", "time"]).sum()
print("\nDuplicates:", duplicates)

assert len(df) > 0, "No rows found"
assert nulls.sum() == 0, "Null values found"
assert negatives.sum() == 0, "Negative values found"
assert duplicates == 0, "Duplicate city/time found"
assert set(df["city"]) == {"hyderabad", "bengaluru", "mumbai", "delhi"}

print("\nAll data quality checks PASSED")