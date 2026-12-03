# Lesson 04 — Structured output

## Concepts

Free-form prose is convenient for people but difficult for programs to consume reliably. Structured output asks the model for data matching a schema. The schema constrains shape and types; application validation still matters because schema compliance does not prove that values are true or safe.

## Code walkthrough

`main.py` defines a Pydantic model and configures Gemini to return JSON using `response_mime_type` and `response_schema`. The response is parsed into a typed Python object, after which ordinary validation and application logic can use its fields.

## When to use it

Use structured output for extraction, classification, and API responses. Keep descriptions specific, use enums where appropriate, and handle malformed or refused responses gracefully.
