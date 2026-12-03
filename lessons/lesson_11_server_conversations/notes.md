# Lesson 11 — Server conversation persistence

## Concepts

Persistent conversation storage lets a thread survive process restarts. Gemini chat objects are convenient for in-process history, while a web application commonly stores application-owned messages with a conversation ID. This example stores plain text turns in SQLite and reconstructs Gemini chat history on the next run.

## Code walkthrough

`main.py` uses a local `conversations.sqlite3` database. Each prompt and response is stored with a thread ID and role, then passed back as `google.genai.types.Content` objects. This provides a simple server-side persistence pattern without relying on an in-memory chat object.

## Production notes

This teaching implementation does not include authentication, encryption, deletion, migrations, or concurrent-write handling. Add those controls before storing real user conversations. Avoid storing sensitive data unless necessary.
