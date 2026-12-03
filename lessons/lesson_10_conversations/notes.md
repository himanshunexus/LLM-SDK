# Lesson 10 — Conversation threads

## Concepts

A conversation thread preserves earlier turns so a follow-up can refer to prior context. A chat object is convenient for a single running process, but its in-memory history disappears when that process exits. Keep thread ownership explicit, especially when serving many users.

## Code walkthrough

`main.py` creates one Gemini chat and sends each terminal message to the same chat. The SDK maintains the turn history for the lifetime of this object. Type `exit` to finish.

## Production considerations

Associate each thread with an authenticated user, set retention limits, and never share one chat object across unrelated users. Lesson 11 adds local persistence between runs.
