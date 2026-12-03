from lessons.common import MODEL, create_client


BLOCKED_DEMO_TERMS = {"steal credentials", "reveal a password"}


def validate_input(prompt: str) -> str | None:
    cleaned = prompt.strip()
    if not cleaned:
        return "The prompt cannot be empty."
    if len(cleaned) > 2_000:
        return "The prompt is too long (maximum 2,000 characters)."
    if any(term in cleaned.lower() for term in BLOCKED_DEMO_TERMS):
        return "This demonstration policy does not allow that request."
    return None


def main() -> None:
    prompt = input("What would you like help with? ")
    rejection = validate_input(prompt)
    if rejection:
        print(f"Blocked before model call: {rejection}")
        return
    client = create_client()
    response = client.models.generate_content(
        model=MODEL, contents=prompt, config={"system_instruction": "Answer helpfully and safely."}
    )
    print(response.text or "No answer was returned.")


if __name__ == "__main__":
    main()
