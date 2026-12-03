# Lesson 01 — Introduction to AI agents

## Concepts

An LLM normally maps an input prompt to a response. An agent adds a control loop around the model: it receives a goal, reasons about the next step, may call tools, observes their results, and continues until it can answer or must stop. The model proposes actions; the surrounding program executes them and enforces limits.

The main pieces in this course are a model, instructions, tools, conversation state, and an application-owned runner. A tool is an ordinary function with a clear name, description, inputs, and output. State is the information needed across turns. Guardrails validate inputs and outputs. Human approval is appropriate before consequential side effects.

## Google SDK mapping

`google-genai` provides Gemini model requests, chat sessions, streaming, and function calling. It is a model SDK rather than a direct clone of OpenAI Agents SDK, so examples build the agent loop and routing logic in Python. This first lesson is conceptual; the next lessons add each piece incrementally.

## Code

`main.py` prints a tiny local control-flow sketch. No API key or model call is needed.

## When to use an agent

Use a normal model call when one response is enough. Use an agent loop when the model must choose among tools or steps, and keep the available actions narrow, observable, and bounded.
