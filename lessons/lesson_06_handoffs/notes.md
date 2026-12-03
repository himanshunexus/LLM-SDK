# Lesson 06 — Agent handoffs

## Concepts

A handoff transfers responsibility to another specialist. Unlike a helper agent that returns a result to its caller, a handoff changes which specialist owns the next response. The handoff decision should be explicit and bounded so requests do not bounce indefinitely.

## Code walkthrough

`main.py` uses a small deterministic router to select a math or writing specialist, then invokes that specialist. This makes ownership transfer visible. The actual specialist work still uses Gemini. A production router could use a classifier, but it should validate the chosen destination and cap hops.

## Design notes

Keep shared user context available to the receiving specialist, record why routing happened, and provide a safe fallback when no specialist fits.
