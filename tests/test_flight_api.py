"""Tests for flight booking API client."""

from unittest.mock import patch

import pytest
import requests

from src.flight_api import execute_function


@pytest.fixture
def mock_requests_post():
    with patch("src.flight_api.requests.post") as m:
        yield m


def test_execute_function_unknown_returns_error():
    result = execute_function("unknown_tool", {})
    assert result["success"] is False
    assert "Unknown function" in result["error"]


def test_execute_function_create_passenger_success(mock_requests_post):
    mock_requests_post.return_value.status_code = 200
    mock_requests_post.return_value.json.return_value = {
        "success": True,
        "passenger_id": "550e8400-e29b-41d4-a716-446655440000",
        "message": "Passenger information saved successfully",
    }
    args = {
        "first_name": "Jane",
        "last_name": "Doe",
        "email": "jane@example.com",
        "phone": "+15551234567",
        "date_of_birth": "1990-05-15",
    }
    result = execute_function("create_passenger", args)
    assert result["success"] is True
    assert result["passenger_id"] == "550e8400-e29b-41d4-a716-446655440000"
    mock_requests_post.assert_called_once()
    call_url = mock_requests_post.call_args[0][0]
    assert "save_passenger_information" in call_url
    assert mock_requests_post.call_args[1]["json"] == args


def test_execute_function_search_flights_success(mock_requests_post):
    mock_requests_post.return_value.status_code = 200
    mock_requests_post.return_value.json.return_value = {
        "success": True,
        "flights": [{"flight_id": "FL123", "price": 299.99}],
        "total_results": 1,
    }
    args = {
        "origin": "JFK",
        "destination": "LAX",
        "departure_date": "2025-11-15",
        "passengers": 1,
    }
    result = execute_function("search_flights", args)
    assert result["success"] is True
    assert "flights" in result
    call_url = mock_requests_post.call_args[0][0]
    assert "search_flight" in call_url


def test_execute_function_book_flight_success(mock_requests_post):
    mock_requests_post.return_value.status_code = 200
    mock_requests_post.return_value.json.return_value = {
        "success": True,
        "booking_id": "660e8400-e29b-41d4-a716-446655440000",
        "confirmation_code": "A7B3C9",
    }
    args = {
        "passenger_id": "550e8400-e29b-41d4-a716-446655440000",
        "flight_id": "FL123",
        "seat_preference": "window",
    }
    result = execute_function("book_flight", args)
    assert result["success"] is True
    assert result["confirmation_code"] == "A7B3C9"
    call_url = mock_requests_post.call_args[0][0]
    assert "book_flight" in call_url


def test_execute_function_returns_error_on_non_2xx(mock_requests_post):
    mock_requests_post.return_value.status_code = 400
    mock_requests_post.return_value.text = "Bad request"
    result = execute_function("create_passenger", {"first_name": "x"})
    assert result["success"] is False
    assert "API returned status 400" in result["error"]
    assert result["details"] == "Bad request"


def test_execute_function_returns_error_on_201_success(mock_requests_post):
    """201 is accepted as success."""
    mock_requests_post.return_value.status_code = 201
    mock_requests_post.return_value.json.return_value = {
        "success": True,
        "passenger_id": "abc-123",
    }
    result = execute_function("create_passenger", {
        "first_name": "a", "last_name": "b", "email": "a@b.com",
        "phone": "+15551234567", "date_of_birth": "1990-01-01",
    })
    assert result["success"] is True
    assert result["passenger_id"] == "abc-123"


def test_execute_function_handles_request_exception(mock_requests_post):
    mock_requests_post.side_effect = requests.exceptions.RequestException("Connection refused")
    result = execute_function("create_passenger", {
        "first_name": "a", "last_name": "b", "email": "a@b.com",
        "phone": "+15551234567", "date_of_birth": "1990-01-01",
    })
    assert result["success"] is False
    assert "API request failed" in result["error"] or "Connection refused" in result["error"]
