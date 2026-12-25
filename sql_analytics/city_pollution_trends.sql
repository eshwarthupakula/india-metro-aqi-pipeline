SELECT
  city,
  ROUND(AVG(pm2_5), 2) AS avg_pm2_5,
  ROUND(AVG(pm10), 2) AS avg_pm10,
  ROUND(AVG(nitrogen_dioxide), 2) AS avg_no2,
  ROUND(MAX(pm2_5), 2) AS max_pm2_5
FROM aqi_data
GROUP BY city
ORDER BY avg_pm2_5 DESC;