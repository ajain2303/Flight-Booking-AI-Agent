# Flight Booking AI Agent

**[GitHub](https://github.com/ajain2303/Flight-Booking-AI-Agent)**

A **conversational AI agent** that helps users book flights through natural language. You talk to the agent in plain English; it collects the required information step by step and calls a flight booking API to save passenger details, search flights, and complete the booking.

## What It Does

The agent guides users through a **3-step flow**:

1. **Passenger information** — Collects first name, last name, email, phone, and date of birth, then creates a passenger profile via the API and stores the `passenger_id`.
2. **Flight search** — Asks for origin, destination, departure date, and number of passengers, searches the API, and presents flight options (sorted by duration and price). The user picks a flight; the agent keeps the `flight_id`.
3. **Booking** — Books the selected flight for the passenger using `passenger_id` and `flight_id`, with optional seat preference. Returns a confirmation code.

The agent uses **OpenAI (GPT)** with function calling: the model decides when to call tools (`create_passenger`, `search_flights`, `book_flight`), and the app executes the corresponding HTTP requests to the external flight booking API.

## Tech Stack

- **Python 3** — CLI conversation loop
- **OpenAI API** — GPT model with tools for the conversation
- **External flight API** — Cresta flight booking service (save passenger, search flight, book flight)
- **Environment** — `python-dotenv` for API keys; `requests` for HTTP

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Configure environment variables in `.env`:
   - `OPENAI_API_KEY` — Your OpenAI API key
   - `FLIGHT_API_KEY` — API key for the flight booking service (e.g. `X-API-Key`)

## Quick Start

```bash
python main.py
```

Then chat with the agent. Type `quit` or `exit` to end the session.

## Testing

Run tests from the project root:

```bash
pytest
```

With coverage:

```bash
pytest --cov=src --cov-report=term-missing
```

## Project Structure

```
├── main.py                 # Entry point
├── src/
│   ├── config.py           # Env vars and constants
│   ├── prompts.py          # System and welcome prompts
│   ├── tools.py            # OpenAI tool definitions
│   ├── flight_api.py       # Flight booking API client
│   ├── agent.py            # Conversation loop and LLM calls
│   └── passenger.py        # Passenger logic (e.g. validation), reserved
├── tests/                  # Pytest tests (config, prompts, tools, flight_api)
├── docs/
│   └── Flight Booking Agent Challenge.txt   # API spec
├── requirements.txt
├── .env.example
└── README.md
```

## Available APIs (This Project)

- **OpenAI** — GPT models used for the conversational agent and tool calls.
- **Flight Booking API** — Cresta staging service for passenger info, flight search, and booking.
