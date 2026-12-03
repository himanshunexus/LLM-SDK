# Lesson 12 — Runtime local context

## Concepts

Local context is trusted application data associated with the current run, such as the authenticated user's display name or locale. It should be injected by the application and must not be treated as if the user or model supplied it. In larger agent frameworks, runtime context is often passed to tools without putting all of it into the prompt.

## Code walkthrough

`main.py` creates an immutable `UserContext` object and closes over it in a Python tool. The model can request the greeting, but it cannot choose another user's identity. Only the minimum needed context should be exposed.

## Safety

Never let model-generated arguments override trusted identity, authorization, or tenant boundaries. Re-check authorization when executing each sensitive tool.
