"""Tests for prompts module."""

import pytest

from src.prompts import SYSTEM_PROMPT, WELCOME_MESSAGE


def test_system_prompt_exists_and_contains_key_instructions():
    assert len(SYSTEM_PROMPT) > 0
    assert "flight booking" in SYSTEM_PROMPT.lower()
    assert "create_passenger" in SYSTEM_PROMPT
    assert "search_flights" in SYSTEM_PROMPT
    assert "book_flight" in SYSTEM_PROMPT
    assert "passenger_id" in SYSTEM_PROMPT
    assert "flight_id" in SYSTEM_PROMPT


def test_system_prompt_describes_three_steps():
    assert "FIRST" in SYSTEM_PROMPT and "SECOND" in SYSTEM_PROMPT and "THIRD" in SYSTEM_PROMPT
    assert "passenger information" in SYSTEM_PROMPT.lower()
    assert "search for flights" in SYSTEM_PROMPT.lower() or "flight search" in SYSTEM_PROMPT.lower()
    assert "book" in SYSTEM_PROMPT.lower()


def test_welcome_message_exists_and_contains_quit():
    assert len(WELCOME_MESSAGE) > 0
    assert "quit" in WELCOME_MESSAGE.lower()
    assert "Welcome" in WELCOME_MESSAGE
