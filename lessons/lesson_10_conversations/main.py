from lessons.common import MODEL, create_client


def main() -> None:
    client = create_client()
    chat = client.chats.create(
        model=MODEL,
        config={"system_instruction": "You are a helpful assistant. Remember context in this chat."},
    )
    print("Chat started. Type 'exit' to stop.")
    while True:
        message = input("You: ").strip()
        if message.lower() in {"exit", "quit"}:
            break
        if not message:
            continue
        response = chat.send_message(message)
        print(f"Gemini: {response.text or '(no text returned)'}")


if __name__ == "__main__":
    main()
