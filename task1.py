import requests
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


api_key = "dd88e8f7497be8513d077ec5fe2bc822"  # <-- Paste your API key here
city = "London"           # <-- Change to any city
url = f"http://api.openweathermap.org/data/2.5/forecast?q={city}&appid={api_key}&units=metric"

# -----------------------------
# Step 2: Fetch Data from API
# -----------------------------
response = requests.get(url)
data = response.json()

# Check if API call was successful
if response.status_code != 200:
    print("Error fetching data:", data.get("message"))
    exit()

# -----------------------------
# Step 3: Parse Data
# -----------------------------
weather_list = []
for entry in data['list']:
    weather_list.append({
        "datetime": entry['dt_txt'],
        "temperature": entry['main']['temp'],
        "humidity": entry['main']['humidity'],
        "description": entry['weather'][0]['description']
    })

# Convert to DataFrame
df = pd.DataFrame(weather_list)
df['datetime'] = pd.to_datetime(df['datetime'])

# -----------------------------
# Step 4: Visualization
# -----------------------------

# 4a: Temperature Trend
plt.figure(figsize=(12,6))
sns.lineplot(data=df, x='datetime', y='temperature', marker='o', color='blue')
plt.title(f"Temperature Trend in {city} (Next 5 Days)")
plt.xlabel("Date & Time")
plt.ylabel("Temperature (°C)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("temperature_trend.png")
plt.show()

# 4b: Humidity Trend
plt.figure(figsize=(12,6))
sns.lineplot(data=df, x='datetime', y='humidity', marker='o', color='green')
plt.title(f"Humidity Trend in {city} (Next 5 Days)")
plt.xlabel("Date & Time")
plt.ylabel("Humidity (%)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("humidity_trend.png")
plt.show()

# 4c: Weather Description Frequency (Warning-free version)
plt.figure(figsize=(10,5))
sns.countplot(
    data=df, 
    x='description', 
    order=df['description'].value_counts().index, 
    color="skyblue"  # Use single color instead of palette to remove FutureWarning
)
plt.title(f"Weather Conditions Frequency in {city}")
plt.xlabel("Weather Description")
plt.ylabel("Frequency")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("weather_description_frequency.png")
plt.show()

# -----------------------------
# Done
# -----------------------------
print("✅ Charts created and saved!")
