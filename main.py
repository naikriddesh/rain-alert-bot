import os
import requests
from twilio.rest import Client
from dotenv import load_dotenv

# Load environment variables from the .env file
load_dotenv()

OWM_Endpoint = "https://api.openweathermap.org/data/2.5/forecast"
api_key = os.environ.get("OWM_API_KEY")
account_sid = os.environ.get("TWILIO_ACCOUNT_SID")
auth_token = os.environ.get("TWILIO_AUTH_TOKEN")
virtual_number = os.environ.get("TWILIO_VIRTUAL_NUMBER")
verified_number = os.environ.get("TWILIO_VERIFIED_NUMBER")

weather_params = {
    "lat": 18.940239, # Replace with your Latitude
    "lon": 73.200209,  # Replace with your Longitude
    "appid": api_key,
    "cnt": 4,
}

response = requests.get(OWM_Endpoint, params=weather_params)
response.raise_for_status()
weather_data = response.json()

will_rain = False
for hour_data in weather_data["list"]:
    condition_code = hour_data["weather"][0]["id"]
    if int(condition_code) < 700:
        will_rain = True

if will_rain:
    client = Client(account_sid, auth_token)
    message = client.messages.create(
        body="It's going to rain today. Remember to bring an ☔️",
        from_=virtual_number,
        to=verified_number
    )
    print(f"Message sent! Status: {message.status}")
else:
    print("No rain expected today.")