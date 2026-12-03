# AI Agents with Gemini and Python

Python learning companion for Piyush Garg's [OpenAI Agent SDK playlist](https://youtube.com/playlist?list=PLinedj3B30sA-XUqy01s8yrZ0r0QZMpQT), adapted to Google's Gemini API and `google-genai` SDK. Each lesson has a runnable example and its own `notes.md`.

## Setup

Use Python 3.10 or newer.

```bash
python -m venv .venv
source .venv/bin/activate       # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
cp .env.example .env
```

Put your Google AI Studio key in `.env` as `GEMINI_API_KEY=...`. The examples load it from the environment; never commit a real key. You can also export the variable in your shell.

Run a lesson from the project root:

```bash
python -m lessons.lesson_02_hello_world.main
```

See the `lessons/` folders for the full ordered course. Most examples make a real Gemini API call and may use your account's quota. The MCP lesson also requires `mcp` (included in requirements).

## Lesson map

| # | Lesson | Folder |
|---|---|---|
| 01 | Introduction to AI agents | `lessons/lesson_01_introduction` |
| 02 | First agent / Hello World | `lessons/lesson_02_hello_world` |
| 03 | Tool calling | `lessons/lesson_03_tool_calling` |
| 04 | Structured output | `lessons/lesson_04_structured_output` |
| 05 | Agent as a tool | `lessons/lesson_05_agent_as_tool` |
| 06 | Handoffs | `lessons/lesson_06_handoffs` |
| 07 | Input guardrails | `lessons/lesson_07_input_guardrails` |
| 08 | Output guardrails | `lessons/lesson_08_output_guardrails` |
| 09 | Series checkpoint | `lessons/lesson_09_checkpoint` |
| 10 | Conversation threads | `lessons/lesson_10_conversations` |
| 11 | Server-side conversation persistence | `lessons/lesson_11_server_conversations` |
| 12 | Runtime local context | `lessons/lesson_12_local_context` |
| 13 | Streaming responses | `lessons/lesson_13_streaming` |
| 14 | Human in the loop | `lessons/lesson_14_human_in_loop` |
| 15 | MCP | `lessons/lesson_15_mcp` |

## Important adaptation note

The source course uses OpenAI's Agents SDK, which provides an agent runner, handoffs, guardrails, and related primitives. Gemini's `google-genai` SDK is a model API client, so examples here implement those orchestration patterns explicitly in Python. This makes the control flow visible and avoids implying that the two SDKs expose identical abstractions. Lesson 15 uses the MCP Python SDK alongside Gemini function calling.
