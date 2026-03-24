import os
import sys
import requests
from dotenv import load_dotenv


load_dotenv()

API_KEY = os.getenv("API_KEY")
if not API_KEY:
	print("Error: API key not found. Create a .env file with API_KEY=your_key. See README.md.")
	sys.exit(1)


def get_weather(city: str):
	url = "https://api.openweathermap.org/data/2.5/weather"
	params = {"q": city, "appid": API_KEY, "units": "metric"}
	try:
		resp = requests.get(url, params=params, timeout=10)
	except requests.RequestException as e:
		print(f"Network error: {e}")
		return None


	if resp.status_code == 200:
		return resp.json()
	if resp.status_code == 429:
		print("Rate limit exceeded (429 Too Many Requests). Please wait and try again.")
		return None

	print(f"API error: HTTP {resp.status_code}. Response: {resp.text}")
	return None


def main():
	if len(sys.argv) < 2:
		print("Usage: python weather.py <city>")
		sys.exit(1)

	city = sys.argv[1]

	data = get_weather(city)
	if not data:
		sys.exit(1)

	weather_desc = data.get("weather", [{}])[0].get("description", "N/A")
	temp = data.get("main", {}).get("temp")
	if temp is None:
		print("Could not retrieve temperature from API response.")
		sys.exit(1)

	print(f"Weather: {weather_desc}. Temperature: {temp}°C")


if __name__ == "__main__":
	main()
