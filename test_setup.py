import os
import time
from dotenv import load_dotenv
from google import genai

# Load API key from .env file
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("API Key not found! Check your .env file.")
    exit()

# Connect to Gemini
client = genai.Client(api_key=api_key)

# Test Gemini API
for attempt in range(3):
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents="Say hello in one short sentence."
        )

        print("\nGemini Response:")
        print(response.text)
        break

    except Exception as e:
        print("\nError:", e)

        if attempt < 2:
            print("Retrying...")
            time.sleep(5 * (attempt + 1))
        else:
            print("Please try again later.")