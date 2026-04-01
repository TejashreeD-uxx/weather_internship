import requests
import matplotlib.pyplot as plt

# API key
api_key = "56bd3acc48f38e6cf81af4003008de2e"

# City name
city = "Hyderabad"

# API URL
url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

# Fetch data
response = requests.get(url)
data = response.json()

# Extract data
temperature = data["main"]["temp"]
humidity = data["main"]["humidity"]
pressure = data["main"]["pressure"]

labels = ["Temperature", "Humidity", "Pressure"]
values = [temperature, humidity, pressure]

# Create graph
plt.bar(labels, values)
plt.title("Weather Data Visualization")
plt.ylabel("Values")
plt.show()