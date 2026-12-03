# Lesson 03 — Tool calling

## Concepts

Tool calling lets a model request an operation from the application. The model does not directly run Python: the SDK formats the tool schema, the model returns a call and arguments, and the application invokes the function and supplies its result. This is useful for fresh data and bounded actions.

## Code walkthrough

`main.py` defines a typed Python function with a descriptive docstring. Passing the callable through the Gemini SDK's `tools` configuration lets the SDK handle the function-call round trip. The example uses a deterministic mock weather function so it demonstrates the protocol without claiming to fetch live weather.

## Safety

Treat tool arguments as untrusted input. Validate them, minimize permissions, and do not let a model choose arbitrary shell commands, file paths, or network destinations.
