from lessons.common import MODEL, create_client


def get_weather(city: str) -> dict[str, str]:
    """Return sample weather for a city. This is mock data, not a live forecast."""
    samples = {"london": "Cloudy, 12°C", "san francisco": "Foggy, 16°C"}
    return {"city": city, "weather": samples.get(city.lower(), "Sunny, 22°C"), "source": "mock"}


def main() -> None:
    client = create_client()
    chat = client.chats.create(
        model=MODEL,
        config={"tools": [get_weather]},
    )
    response = chat.send_message("What is the weather in London? Then give one practical clothing suggestion.")
    print(response.text or "No text response was returned.")


if __name__ == "__main__":
    main()
