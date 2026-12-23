import csv
import requests
from config import CITIES
def fetch_city(city):
    url = "https://air-quality-api.open-meteo.com/v1/air-quality"
    params = {
        "latitude": city["latitude"],
        "longitude": city["longitude"],
        "hourly": "pm2_5,pm10,nitrogen_dioxide",
        "timezone": "Asia/Kolkata",
        "forecast_days": 1,
    }
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    return response.json()

if __name__ == "__main__":
    records = []
    for city in CITIES:
        data = fetch_city(city)
        hourly = data["hourly"]
        for i in range(len(hourly["time"])):
            records.append({
                "city": city["city"],
                "time": hourly["time"][i],
                "pm2_5": hourly["pm2_5"][i],
                "pm10": hourly["pm10"][i],
                "nitrogen_dioxide": hourly["nitrogen_dioxide"][i],
             })
    with open("aqi.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=records[0].keys())
        writer.writeheader()
        writer.writerows(records)

    print("saved", len(records))
          