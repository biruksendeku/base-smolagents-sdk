from typing import Any
from smolagents import tool


@tool
def get_fake_weather(city: str) -> dict[str, Any]:
    """Return fake weather information for a city.

    Returns a dictionary with these keys:
    - city: str
    - weather: str, e.g. "18°C, sunny"
    - temperature_c: int
    - condition: str
    """
    fake_weather = {
        "Paris": {
            "city": "Paris",
            "weather": "18°C, sunny",
            "temperature_c": 18,
            "condition": "sunny",
        },
        "London": {
            "city": "London",
            "weather": "12°C, rainy",
            "temperature_c": 12,
            "condition": "rainy",
        },
        "New York": {
            "city": "New York",
            "weather": "22°C, cloudy",
            "temperature_c": 22,
            "condition": "cloudy",
        },
    }
    return fake_weather.get(
        city.title(),
        {
            "city": city.title(),
            "weather": "20°C, cloudy",
            "temperature_c": 20,
            "condition": "cloudy",
        },
    )
