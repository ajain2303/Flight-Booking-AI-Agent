"""Conversation loop and LLM tool-calling logic."""

import json
from openai import OpenAI

from src.config import OPENAI_API_KEY, MODEL
from src.prompts import SYSTEM_PROMPT, WELCOME_MESSAGE
from src.tools import TOOLS
from src.flight_api import execute_function


def run_agent() -> None:
    """Main conversation loop."""
    client = OpenAI(api_key=OPENAI_API_KEY)
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    print(f"\n{WELCOME_MESSAGE}\n")

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() in ("quit", "exit"):
            break

        if not user_input:
            continue

        messages.append({"role": "user", "content": user_input})

        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            tools=TOOLS,
        )
        assistant_message = response.choices[0].message

        if assistant_message.tool_calls:
            messages.append(assistant_message)

            for tool_call in assistant_message.tool_calls:
                result = execute_function(
                    tool_call.function.name,
                    json.loads(tool_call.function.arguments),
                )
                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "name": tool_call.function.name,
                    "content": json.dumps(result),
                })

            response = client.chat.completions.create(
                model=MODEL,
                messages=messages,
            )
            assistant_message = response.choices[0].message

        messages.append(assistant_message)
        print(f"\nAgent: {assistant_message.content}\n")
