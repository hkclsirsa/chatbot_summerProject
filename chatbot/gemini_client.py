import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai


load_dotenv(dotenv_path=Path(__file__).resolve().parents[1] / ".env")

api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key) if api_key else None


def get_response(prompt):
    if client is None:
        raise RuntimeError("Gemini API key is missing. Set GOOGLE_API_KEY or GEMINI_API_KEY in your environment.")

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )
    return response.text