# Lesson 07 — Input guardrails

## Concepts

Input guardrails inspect a request before it reaches an agent or tool. They can enforce size limits, reject disallowed categories, and normalize expected input. Deterministic checks are preferable for simple rules. Model-based checks can help with nuanced categories but can be wrong and should not be the only security boundary.

## Code walkthrough

`main.py` blocks empty or oversized prompts and a small demonstration set of requests to avoid. Only accepted input is sent to Gemini. These keyword rules illustrate the control point; they are not a complete content-safety system.

## Principle

Validate at the boundary, fail closed for actions that require authorization, and keep policy decisions in application code rather than relying on prompt wording alone.
