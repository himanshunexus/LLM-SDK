import sqlite3
import uuid

from google.genai import types

from lessons.common import MODEL, create_client

DB_PATH = "conversations.sqlite3"


def init_db() -> None:
    with sqlite3.connect(DB_PATH) as db:
        db.execute("CREATE TABLE IF NOT EXISTS turns (thread_id TEXT, role TEXT, text TEXT, created_at TEXT DEFAULT CURRENT_TIMESTAMP)")


def load_history(thread_id: str) -> list[types.Content]:
    with sqlite3.connect(DB_PATH) as db:
        rows = db.execute("SELECT role, text FROM turns WHERE thread_id=? ORDER BY rowid", (thread_id,)).fetchall()
    return [types.Content(role=role, parts=[types.Part.from_text(text=text)]) for role, text in rows]


def save_turn(thread_id: str, role: str, text: str) -> None:
    with sqlite3.connect(DB_PATH) as db:
        db.execute("INSERT INTO turns(thread_id, role, text) VALUES (?, ?, ?)", (thread_id, role, text))


def main() -> None:
    init_db()
    thread_id = input("Thread ID (blank for a new thread): ").strip() or str(uuid.uuid4())
    print(f"Thread ID: {thread_id} — save this to continue later. Type 'exit' to stop.")
    client = create_client()
    while True:
        prompt = input("You: ").strip()
        if prompt.lower() in {"exit", "quit"}:
            break
        if not prompt:
            continue
        history = load_history(thread_id)
        response = client.models.generate_content(
            model=MODEL,
            contents=history + [types.Content(role="user", parts=[types.Part.from_text(text=prompt)])],
        )
        answer = response.text or "(no text returned)"
        save_turn(thread_id, "user", prompt)
        save_turn(thread_id, "model", answer)
        print(f"Gemini: {answer}")


if __name__ == "__main__":
    main()
