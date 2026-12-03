"""A no-API illustration of the agent loop."""


def main() -> None:
    goal = "Find the weather and explain what to wear"
    print(f"Goal: {goal}")
    print("1. Model chooses an action: get_weather(city)")
    print("2. Application executes the tool and returns its observation")
    print("3. Model uses the observation to produce a user-facing answer")
    print("The application owns permissions, limits, and side effects.")


if __name__ == "__main__":
    main()
