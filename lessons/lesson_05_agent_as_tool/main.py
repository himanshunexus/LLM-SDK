from lessons.common import MODEL, create_client


def run_specialist(client, task: str) -> str:
    response = client.models.generate_content(
        model=MODEL,
        contents=task,
        config={"system_instruction": "You are a research specialist. Return concise, relevant points."},
    )
    return response.text or "The specialist returned no result."


def main() -> None:
    client = create_client()
    research = run_specialist(client, "Give three practical reasons to use Python type hints.")
    final = client.models.generate_content(
        model=MODEL,
        contents=f"Turn these specialist notes into a short beginner explanation:\n\n{research}",
        config={"system_instruction": "You are a friendly Python tutor. Do not add unsupported claims."},
    )
    print(final.text or "No final answer was returned.")


if __name__ == "__main__":
    main()
