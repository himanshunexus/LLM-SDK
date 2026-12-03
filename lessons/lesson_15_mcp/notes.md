# Lesson 15 — MCP (Model Context Protocol)

## Concepts

MCP is a standard protocol for exposing tools and resources to AI applications. An MCP server advertises tool names, descriptions, and JSON input schemas; an MCP client discovers and invokes those tools. This separates tool providers from individual model vendors.

## Code walkthrough

`server.py` exposes a tiny calculator tool over MCP stdio. `main.py` starts that server as a subprocess, discovers its tools, converts their schemas into Gemini function declarations, and forwards model-requested tool calls back to the MCP server. The final tool result is returned to Gemini for a user-facing answer.

## Run it

From the project root, run `python -m lessons.lesson_15_mcp.main`. It uses the Python module invocation to start the server, so the project root is on the child process's import path. The `mcp` package is required in the active environment.

## Trust boundary

Only connect to MCP servers you trust. Review tool schemas and server code, validate arguments, and grant only the access the agent needs. An MCP tool call is still an application action and may need authorization or human approval.
