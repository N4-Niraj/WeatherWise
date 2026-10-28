from project import (
    get_weather_description,
    get_weather_icon,
    daily_forecast,
    input_validation,
    search_location,
    get_weather,
)

import pytest
from unittest.mock import patch
from unittest.mock import patch, Mock
from project import search_location
import requests

def test_get_weather_description():
    assert get_weather_description(0) == "Clear sky"
    assert get_weather_description(61) == "Slight rain"
    assert get_weather_description(95) == "Thunderstorm (slight or moderate)"
    assert get_weather_description(9281) == "Unknown weather condition"


def test_get_weather_icon():
    assert get_weather_icon(0) == "☀"
    assert get_weather_icon(2) == "☁"
    assert get_weather_icon(61) == "🌧"
    assert get_weather_icon(71) == "❄"
    assert get_weather_icon(95) == "⛈"
    assert get_weather_icon(9281) == "?"


def test_daily_forecast():
    daily_data = {
        "time": ["2026-10-28", "2026-10-29"],
        "temperature_2m_max": [25.0, 23.0],
        "temperature_2m_min": [17.0, 16.0],
        "precipitation_sum": [0.0, 4.2],
        "weather_code": [0, 61],
    }

    result = daily_forecast(daily_data)

    assert len(result) == 2

    assert result[0]["date"] == "2026-10-28"
    assert result[0]["max_temp"] == 25.0
    assert result[0]["min_temp"] == 17.0
    assert result[0]["precipitation"] == 0.0
    assert result[0]["weather_description"] == "Clear sky"
    assert result[0]["weather_icon"] == "☀"

    assert result[1]["weather_description"] == "Slight rain"
    assert result[1]["weather_icon"] == "🌧"


def test_input_validation():
    assert input_validation("1") == "celsius"
    assert input_validation("2") == "fahrenheit"
    assert input_validation("q") is None


def test_input_validation_invalid_choice():
    with patch("builtins.input", side_effect=["x", "1"]):
        assert input_validation("x") == "celsius"


def test_search_location_single_result():
    fake_location = {
        "name": "Kathmandu",
        "country": "Nepal",
        "latitude": 27.7172,
        "longitude": 85.3240,
    }

    fake_response = Mock()
    fake_response.json.return_value = {
        "results": [fake_location]
    }

    with patch("project.requests.get", return_value=fake_response) as mock_get:
        result = search_location("Kathmandu")

    assert result == fake_location
    mock_get.assert_called_once()


def test_search_location_api_error():
    with patch(
        "project.requests.get",
        side_effect=requests.RequestException("Connection failed"),
    ):
        with pytest.raises(requests.RequestException):
            search_location("Kathmandu")


def test_get_weather():
    fake_weather = {
        "current": {"temperature_2m": 25},
        "daily": {"time": ["2026-10-28"]},
    }

    fake_response = Mock()
    fake_response.json.return_value = fake_weather

    with patch(
        "project.requests.get",
        return_value=fake_response,
    ) as mock_get:
        result = get_weather(27.7172, 85.3240, "celsius")

    assert result == fake_weather

    params = mock_get.call_args.kwargs["params"]
    assert params["latitude"] == 27.7172
    assert params["longitude"] == 85.3240
    assert params["temperature_unit"] == "celsius"
    assert params["forecast_days"] == 4

    mock_get.assert_called_once()


def test_get_weather_api_error():
    with patch(
        "project.requests.get",
        side_effect=requests.RequestException("Connection failed"),
    ):
        with pytest.raises(requests.RequestException):
            get_weather(27.7172, 85.3240, "celsius")
