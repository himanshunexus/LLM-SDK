from lessons.common import MODEL, create_client


def main() -> None:
    client = create_client()
    response = client.models.generate_content(
        model=MODEL,
        contents="Explain what an AI agent is in two beginner-friendly sentences.",
        config={"system_instruction": "You are a clear and patient AI tutor."},
    )
    print(response.text or "The model returned no text.")


if __name__ == "__main__":
    main()
