import time

import os

from dotenv import load_dotenv
from google import genai


# Load API key and model settings from .env
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")

if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY is missing. Check your .env file."
    )

# Connect to Gemini
client = genai.Client(api_key=API_KEY)


# Generate an AI response
def generate_answer(prompt):

    for attempt in range(4):

        try:
            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt
            )

            return response.text

        except Exception as error:

            print("GEMINI ERROR:", repr(error))

            if "503" in str(error) and attempt < 3:

                wait_time = 2 ** (attempt + 1)

                print(
                    f"Gemini overloaded. Retrying in {wait_time} seconds..."
                )

                time.sleep(wait_time)

            else:
                raise