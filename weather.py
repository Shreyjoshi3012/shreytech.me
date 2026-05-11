import requests
import datetime
import matplotlib.pyplot as plt
import seaborn as sns

API_KEY = 'cc7356a831d409c40f7d8a65576f1cad'
CITY = 'pune'
UNITS = 'metric'

API_URL = f'https://api.openweathermap.org/data/2.5/forecast?q={CITY}&appid={API_KEY}&units={UNITS}'
response = requests.get(API_URL)
data = response.json()

# Debugging: print if error
if response.status_code != 200:
    print("Error from API:", data.get("message", "Unknown error"))
    exit()

# Confirm structure
if 'list' not in data:
    print("Unexpected API response structure:")
    print(data)
    exit()

dates, temps = [], []
for forecast in data['list']:
    dt = datetime.datetime.fromtimestamp(forecast['dt'])
    temp = forecast['main']['temp']
    dates.append(dt)
    temps.append(temp)

sns.set(style='darkgrid')
plt.figure(figsize=(12, 6))
sns.lineplot(x=dates, y=temps, marker='o', label='Temperature (°C)')
plt.title(f'5-Day Temperature Forecast for {CITY}')
plt.xlabel('Date & Time')
plt.ylabel('Temperature (°C)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.legend()
plt.show()
