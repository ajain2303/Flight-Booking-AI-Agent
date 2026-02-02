"""Flight booking API client."""

import requests

from src.config import API_BASE_URL, FLIGHT_API_KEY


def execute_function(function_name: str, arguments: dict) -> dict:
    """Execute API calls based on tool/function name."""
    headers = {
        "X-API-Key": FLIGHT_API_KEY,
        "Content-Type": "application/json",
    }

    try:
        if function_name == "create_passenger":
            response = requests.post(
                f"{API_BASE_URL}/api/save_passenger_information",
                headers=headers,
                json=arguments,
            )
        elif function_name == "search_flights":
            response = requests.post(
                f"{API_BASE_URL}/api/search_flight",
                headers=headers,
                json=arguments,
            )
        elif function_name == "book_flight":
            response = requests.post(
                f"{API_BASE_URL}/api/book_flight",
                headers=headers,
                json=arguments,
            )
        else:
            return {"success": False, "error": f"Unknown function: {function_name}"}

        if response.status_code not in (200, 201):
            return {
                "success": False,
                "error": f"API returned status {response.status_code}",
                "details": response.text,
            }

        return response.json()

    except requests.exceptions.RequestException as e:
        return {"success": False, "error": f"API request failed: {str(e)}"}
