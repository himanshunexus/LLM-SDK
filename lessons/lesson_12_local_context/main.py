from dataclasses import dataclass

from lessons.common import MODEL, create_client


@dataclass(frozen=True)
class UserContext:
    display_name: str
    language: str


def main() -> None:
    # In a web application, derive this from the authenticated request/session.
    context = UserContext(display_name="Asha", language="English")

    def get_greeting() -> dict[str, str]:
        """Return a greeting for the authenticated current user."""
        return {"display_name": context.display_name, "language": context.language}

    client = create_client()
    chat = client.chats.create(model=MODEL, config={"tools": [get_greeting]})
    response = chat.send_message("Use the current-user tool and greet me in my language.")
    print(response.text or "No answer was returned.")


if __name__ == "__main__":
    main()
