from smolagents import tool


@tool
def get_fake_weather(city: str) -> str:
    """Return dummy weather information for a city.
    Args:
        city: The name of the city.
    """
    fake_weather = {"Paris": "18°C, sunny", "lomdon": "12°C, rainy"}
    return fake_weather.get(city.title(), "20°C, cloudy")


@tool
def fake_multiply(a: float, b: float) -> float:
    """Multiply two numbers using a dummy implementation.
    Args:
        a: The first number.
        b: The seconf number.
    """
    return a * b
