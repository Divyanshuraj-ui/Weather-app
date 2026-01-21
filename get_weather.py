import requests
import pandas as pd
import os
from datetime import timedelta,datetime
import matplotlib.pyplot as plt

#get weather data
today = datetime.now()
week_ago = today - timedelta(days = 7)
start_date = week_ago.strftime("%Y-%m-%d")
end_date = today.strftime("%Y-%m-%d")

url = f"https://api.open-meteo.com/v1/forecast?latitude=26.84&longitude=80.94&start_date={start_date}&end_date={end_date}&daily=temperature_2m_max,temperature_2m_min"
response = requests.get(url)
data = response.json()

#process with pandas
df = pd.DataFrame({
    'date' : pd.to_datetime(data['daily']['time']),
    'max_temp' : data['daily']['temperature_2m_max'],
    'min_temp' : data['daily']['temperature_2m_min']

})

#calculate average
df['avg_temp'] = (df['max_temp'] + df['min_temp']) / 2

#create visualization
plt.figure(figsize=(10,6))
plt.plot(df['date'], df['max_temp'], 'r-o', label="max")
plt.plot(df['date'], df['min_temp'], 'b-o', label="min")
plt.plot(df['date'], df['avg_temp'], 'g--', label="avg")

plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
plt.title('Lucknow Weather - Past Week')
plt.legend()
plt.grid(True, alpha=0.3)
plt.xticks(rotation=45)
plt.tight_layout()


#saveing the data
if not os.path.exists('data'):
    os.makedirs('data')

plt.savefig('data/weather_chart.png')
df.to_csv('data/Lucknow_weather.csv',index=False)

print(f"Average temperature: {df['avg_temp'].mean():.1f}°C")
print("Files saved in 'data' folder")


