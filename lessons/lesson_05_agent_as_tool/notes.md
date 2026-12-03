# Lesson 05 — Agent as a tool

## Concepts

The agent-as-a-tool pattern lets a coordinator delegate a bounded subtask to a specialist and use its result. The specialist behaves like a tool from the coordinator's perspective. This keeps a larger workflow modular while leaving final control with the coordinator.

## Code walkthrough

`main.py` has a research specialist and a writing coordinator. The specialist is a regular Gemini call with its own focused instruction. The coordinator receives the specialist's result as context and creates the final answer. In a larger implementation, delegation itself can be exposed as a callable tool.

## Tradeoffs

Delegation can improve focus and permit different instructions per task, but it adds latency, API cost, and failure paths. Use it when the subtask has a clear boundary; otherwise a single prompt is simpler.
