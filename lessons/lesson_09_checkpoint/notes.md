# Lesson 09 — Series checkpoint

## Concepts

This short checkpoint ties the first phase together: an application provides instructions, calls the model, offers selected tools, routes tasks, and validates input and output. The model proposes text or tool calls, while the application remains responsible for policy and execution.

## Code walkthrough

`main.py` runs a compact, single-request agent with a safe calculator tool. The calculator validates that inputs are numeric and uses a fixed operation allowlist. It demonstrates how the previous concepts fit into one request without introducing persistent state yet.

## Review questions

1. Which component actually executes a tool?
2. What information would you need to preserve for a multi-turn conversation?
3. Which checks must happen outside the model?
