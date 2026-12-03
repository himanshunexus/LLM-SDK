from lessons.common import MODEL, create_client


def choose_specialist(request: str) -> str:
    text = request.lower()
    if any(word in text for word in ("calculate", "multiply", "divide", "add ", "math")):
        return "math"
    return "writing"


def main() -> None:
    request = input("Ask for a calculation or writing help: ").strip()
    if not request:
        raise SystemExit("Please enter a request.")
    specialist = choose_specialist(request)
    instructions = {
        "math": "You are a careful math specialist. Show a short calculation and result.",
        "writing": "You are a writing specialist. Improve clarity while preserving meaning.",
    }
    print(f"Handing off to the {specialist} specialist…")
    client = create_client()
    response = client.models.generate_content(
        model=MODEL, contents=request, config={"system_instruction": instructions[specialist]}
    )
    print(response.text or "No answer was returned.")


if __name__ == "__main__":
    main()
