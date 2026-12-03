from lessons.common import MODEL, create_client


def main() -> None:
    client = create_client()
    stream = client.models.generate_content_stream(
        model=MODEL,
        contents="Explain the agent loop in five short steps.",
    )
    for chunk in stream:
        if chunk.text:
            print(chunk.text, end="", flush=True)
    print()


if __name__ == "__main__":
    main()
