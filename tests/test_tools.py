"""Tests for OpenAI tool definitions."""

import pytest

from src.tools import TOOLS


def test_tools_is_list_of_three():
    assert isinstance(TOOLS, list)
    assert len(TOOLS) == 3


def test_tool_names():
    names = [t["function"]["name"] for t in TOOLS]
    assert "create_passenger" in names
    assert "search_flights" in names
    assert "book_flight" in names


def test_create_passenger_tool_schema():
    tool = next(t for t in TOOLS if t["function"]["name"] == "create_passenger")
    params = tool["function"]["parameters"]
    assert params["type"] == "object"
    required = set(params["required"])
    assert required == {"first_name", "last_name", "email", "phone", "date_of_birth"}
    for key in required:
        assert key in params["properties"]
        assert params["properties"][key]["type"] == "string"


def test_search_flights_tool_schema():
    tool = next(t for t in TOOLS if t["function"]["name"] == "search_flights")
    params = tool["function"]["parameters"]
    assert params["type"] == "object"
    required = set(params["required"])
    assert required == {"origin", "destination", "departure_date", "passengers"}
    assert params["properties"]["passengers"]["type"] == "integer"
    assert params["properties"]["origin"]["type"] == "string"


def test_book_flight_tool_schema():
    tool = next(t for t in TOOLS if t["function"]["name"] == "book_flight")
    params = tool["function"]["parameters"]
    assert params["type"] == "object"
    required = set(params["required"])
    assert required == {"passenger_id", "flight_id"}
    assert "seat_preference" in params["properties"]
    assert params["properties"]["seat_preference"].get("enum") == ["window", "aisle", "middle"]


def test_all_tools_have_function_type():
    for t in TOOLS:
        assert t["type"] == "function"
        assert "function" in t
        assert "name" in t["function"]
        assert "parameters" in t["function"]
        assert t["function"]["parameters"].get("additionalProperties") is False
