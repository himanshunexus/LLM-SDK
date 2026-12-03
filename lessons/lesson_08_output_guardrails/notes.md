# Lesson 08 — Output guardrails

## Concepts

Output guardrails check the response before it is shown or passed to another system. They can enforce a schema, detect missing required fields, remove sensitive values, or require human review. A guardrail should reject or flag uncertain results instead of silently treating them as trustworthy.

## Code walkthrough

`main.py` asks Gemini for a brief answer and then applies a small policy check that prevents the example from printing a response containing a demo secret marker. Replace this teaching check with application-specific structured validation and policy logic.

## Reminder

Prompt instructions are not output validation. Check the actual returned value at the point where it crosses into your UI, database, tool, or external API.
