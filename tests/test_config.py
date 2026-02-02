"""Tests for config module."""

import pytest

from src import config


def test_config_has_required_attributes():
    assert hasattr(config, "OPENAI_API_KEY")
    assert hasattr(config, "FLIGHT_API_KEY")
    assert hasattr(config, "API_BASE_URL")
    assert hasattr(config, "MODEL")


def test_api_base_url_is_cresta_staging_by_default():
    """Default API_BASE_URL points to Cresta staging (when not overridden)."""
    assert "cresta" in config.API_BASE_URL.lower()
    assert config.API_BASE_URL.startswith("https://")


def test_model_is_non_empty_string():
    assert isinstance(config.MODEL, str)
    assert len(config.MODEL) > 0
