import requests
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

# TOOL 1: Calculator
def add_numbers(a: float, b: float) -> float:
    """Add two numbers and return their sum."""
    return a + b

# TOOL 2: Live Weather
def get_weather(city: str) -> str:
    """Get live weather information for a city."""

    try:
        # Find city coordinates
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"

        geo_response = requests.get(
            geo_url,
            params={"name": city, "count": 1},
            timeout=10
        )
        geo_response.raise_for_status()

        geo_data = geo_response.json()

        if not geo_data.get("results"):
            return f"City not found: {city}"

        location = geo_data["results"][0]

        latitude = location["latitude"]
        longitude = location["longitude"]
        city_name = location["name"]

        # Get live weather data
        weather_url = "https://api.open-meteo.com/v1/forecast"

        weather_response = requests.get(
            weather_url,
            params={
                "latitude": latitude,
                "longitude": longitude,
                "current": [
                    "temperature_2m",
                    "relative_humidity_2m",
                    "apparent_temperature",
                    "precipitation",
                    "weather_code",
                    "wind_speed_10m"
                ],
                "timezone": "auto"
            },
            timeout=10
        )

        weather_response.raise_for_status()
        weather_data = weather_response.json()

        current = weather_data["current"]

        return (
            f"Weather in {city_name}:\n"
            f"Temperature: {current['temperature_2m']}°C\n"
            f"Feels like: {current['apparent_temperature']}°C\n"
            f"Humidity: {current['relative_humidity_2m']}%\n"
            f"Precipitation: {current['precipitation']} mm\n"
            f"Wind speed: {current['wind_speed_10m']} km/h\n"
            f"Weather code: {current['weather_code']}\n"
            f"Updated at: {current['time']}"
        )

    except requests.RequestException as e:
        return f"Weather API error: {e}"
    except (KeyError, TypeError, ValueError) as e:
        return f"Could not process weather data: {e}"

# AI Agent instructions
system_instruction = """
You are a friendly AI assistant.
Answer questions simply.

Use the calculator tool whenever
the user asks you to add two numbers.

Use the weather tool whenever
the user asks about weather in a city.

Remember the conversation.
"""

chat_history = []

print("Welcome to My AI Agent!")
print("Calculator tool is ready!")
print("Type 'exit' to stop.\n")

while True:
    question = input("You: ")

    if question.lower() == "exit":
        print("AI Agent: Goodbye!")
        break

    chat_history.append({
        "role": "user",
        "parts": [{"text": question}]
    })

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=chat_history,
           
config=types.GenerateContentConfig(
    system_instruction=system_instruction,
    tools=[add_numbers, get_weather],
    automatic_function_calling=types.AutomaticFunctionCallingConfig(
        maximum_remote_calls=8
    )
)

        )

        answer = response.text

        print("\nAI Agent:", answer, "\n")

        chat_history.append({
            "role": "model",
            "parts": [{"text": answer}]
        })

    except Exception as e:
        print("Error:", e)
        chat_history.pop()

