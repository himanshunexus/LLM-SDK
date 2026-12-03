from lessons.common import MODEL, create_client


def validate_output(text: str) -> str:
    if "DEMO_SECRET=" in text:
        raise ValueError("Output blocked because it contains a protected demo marker.")
    if not text.strip():
        raise ValueError("Output was empty.")
    return text.strip()


def main() -> None:
    client = create_client()
    response = client.models.generate_content(
        model=MODEL,
        contents="Explain why applications validate LLM output in one short paragraph.",
        config={"system_instruction": "Give a concise explanation. Never invent secrets."},
    )
    print(validate_output(response.text or ""))


if __name__ == "__main__":
    main()
