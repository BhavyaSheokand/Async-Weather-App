import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("raw_weather_data.csv")

print("HEAD:\n", df.head())
print("INFO:\n", df.info())
print("DESCRIBE:\n", df.describe())


df['date'] = pd.to_datetime(df['date'])


df = df.fillna(method='ffill')   


df = df[['date', 'temperature', 'rainfall', 'humidity']]


daily_mean = np.mean(df['temperature'])
daily_std = np.std(df['temperature'])

print("Daily Mean Temp:", daily_mean)
print("Daily Std Dev:", daily_std)


df['month'] = df['date'].dt.month
monthly_stats = df.groupby('month').agg({
    'temperature': ['mean', 'min', 'max'],
    'rainfall': 'sum'
})
print(monthly_stats)


plt.figure(figsize=(10,5))
plt.plot(df['date'], df['temperature'])
plt.title("Daily Temperature Trend")
plt.xlabel("Date")
plt.ylabel("Temperature (°C)")
plt.close()


plt.figure(figsize=(10,5))
plt.bar(monthly_stats.index, monthly_stats[('rainfall','sum')])
plt.title("Monthly Rainfall Total")
plt.xlabel("Month")
plt.ylabel("Rainfall (mm)")
plt.savefig("monthly_rainfall.png")
plt.close()


plt.figure(figsize=(8,5))
plt.scatter(df['temperature'], df['humidity'])
plt.title("Humidity vs Temperature")
plt.xlabel("Temperature (°C)")
plt.ylabel("Humidity (%)")
plt.savefig("humidity_vs_temperature.png")
plt.close()


fig, ax = plt.subplots(1, 2, figsize=(12,5))

ax[0].plot(df['date'], df['temperature'], label="Temp")
ax[0].set_title("Daily Temperature")

ax[1].scatter(df['temperature'], df['humidity'])
ax[1].set_title("Temp vs Humidity")


df.to_csv("raw_weather_data.csv", index=False)
