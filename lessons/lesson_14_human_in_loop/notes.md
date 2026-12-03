# Lesson 14 — Human in the loop

## Concepts

Human-in-the-loop design pauses an automated workflow for review before a consequential step. It is useful for sending messages, changing records, spending money, or any action that is difficult to undo. The agent may prepare an action, but the application owns the approval gate.

## Code walkthrough

`main.py` exposes a draft-email tool to Gemini. The tool displays the proposed recipient and body, then asks the person running the example before returning an approved result. Declining returns a cancellation result and does not send anything. No email service is connected.

## Production notes

Bind approval to the exact action details, record who approved and when, and re-check authorization immediately before execution. Do not interpret a model's claim that approval was granted as actual approval.
