"""OpenAI function/tool definitions for the flight booking agent."""

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "create_passenger",
            "description": "Create a passenger profile with personal information",
            "parameters": {
                "type": "object",
                "properties": {
                    "first_name": {
                        "type": "string",
                        "description": "Passenger's first name",
                    },
                    "last_name": {
                        "type": "string",
                        "description": "Passenger's last name",
                    },
                    "email": {
                        "type": "string",
                        "description": "Passenger's email address",
                    },
                    "phone": {
                        "type": "string",
                        "description": "Passenger's phone number",
                    },
                    "date_of_birth": {
                        "type": "string",
                        "description": "Date of birth in YYYY-MM-DD format",
                    },
                },
                "required": ["first_name", "last_name", "email", "phone", "date_of_birth"],
                "additionalProperties": False,
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "search_flights",
            "description": "Search for available flights",
            "parameters": {
                "type": "object",
                "properties": {
                    "origin": {
                        "type": "string",
                        "description": "Origin airport code (e.g., JFK, LAX)",
                    },
                    "destination": {
                        "type": "string",
                        "description": "Destination airport code (e.g., JFK, LAX)",
                    },
                    "departure_date": {
                        "type": "string",
                        "description": "Departure date in YYYY-MM-DD format",
                    },
                    "passengers": {
                        "type": "integer",
                        "description": "Number of passengers",
                    },
                },
                "required": ["origin", "destination", "departure_date", "passengers"],
                "additionalProperties": False,
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "book_flight",
            "description": "Book a selected flight for a passenger",
            "parameters": {
                "type": "object",
                "properties": {
                    "passenger_id": {
                        "type": "string",
                        "description": "The passenger ID from create_passenger",
                    },
                    "flight_id": {
                        "type": "string",
                        "description": "The flight ID from search results",
                    },
                    "seat_preference": {
                        "type": "string",
                        "description": "Seat preference (window, aisle, middle)",
                        "enum": ["window", "aisle", "middle"],
                    },
                },
                "required": ["passenger_id", "flight_id"],
                "additionalProperties": False,
            },
        },
    },
]
