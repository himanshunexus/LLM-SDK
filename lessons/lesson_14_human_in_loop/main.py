from lessons.common import MODEL, create_client


def draft_email(recipient: str, subject: str, body: str) -> dict[str, str]:
    """Prepare an email draft and require explicit human approval; this never sends email."""
    print("\nProposed email")
    print(f"To: {recipient}\nSubject: {subject}\n\n{body}")
    approved = input("Approve this exact draft? [y/N] ").strip().lower() == "y"
    return {"status": "approved_for_demo" if approved else "cancelled", "recipient": recipient}


def main() -> None:
    prompt = "Draft a polite email to alex@example.com asking to reschedule tomorrow's meeting. Do not send it."
    client = create_client()
    chat = client.chats.create(
        model=MODEL,
        config={"tools": [draft_email], "system_instruction": "Draft only. Never claim an email was sent."},
    )
    response = chat.send_message(prompt)
    print(response.text or "The draft workflow finished without a text response.")


if __name__ == "__main__":
    main()
