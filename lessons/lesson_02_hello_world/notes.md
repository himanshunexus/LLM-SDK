# Lesson 02 — First agent / Hello World

## Concepts

An agent starts with a model, a role or system instruction, and a task. The model request is the reasoning step; the application controls when it runs and what happens with its answer. Keep system instructions separate from user content so the behavior is easier to inspect and change.

## Code walkthrough

`main.py` creates a Gemini client, supplies a concise system instruction, and prints the model's response. `lessons.common.create_client()` reads `GEMINI_API_KEY` and gives a useful error when the key is missing. The default model can be overridden through `GEMINI_MODEL`.

## Try it

Change the prompt, then change the system instruction. Compare how task-specific instructions affect the response. Do not place secrets in source code.
