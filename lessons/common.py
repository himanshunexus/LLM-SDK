"""Small shared helpers used by the standalone lesson examples."""

import os

from dotenv import load_dotenv
from google import genai

load_dotenv()

MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")


def create_client() -> genai.Client:
    """Create a Gemini API client using GEMINI_API_KEY from the environment."""
    if not os.getenv("GEMINI_API_KEY"):
        raise RuntimeError("Set GEMINI_API_KEY in .env or your shell before running this lesson.")
    return genai.Client(api_key=os.environ["GEMINI_API_KEY"])
