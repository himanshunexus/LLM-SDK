# Lesson 13 — Streaming responses

## Concepts

Streaming returns generated content in chunks so an interface can show progress before the full answer is ready. It improves perceived responsiveness, but the consumer must handle partial text, errors, and cancellation. A partial response is not necessarily a complete or validated answer.

## Code walkthrough

`main.py` uses `generate_content_stream()` and prints each available text chunk without waiting for the entire answer. This example does not combine automatic tool calling with streaming; keep tool execution explicit when streaming behavior needs careful control.

## UI guidance

Show chunks as provisional, provide a stop action, and run output checks before persisting or taking downstream actions.
