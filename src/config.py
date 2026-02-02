"""Configuration and environment variables."""

import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
FLIGHT_API_KEY = os.getenv("FLIGHT_API_KEY")
API_BASE_URL = os.getenv(
    "API_BASE_URL",
    "https://fde-interview-flight-booking.voice-staging.cresta.ai",
)

MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1")
