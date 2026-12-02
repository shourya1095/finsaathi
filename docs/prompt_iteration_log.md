# Prompt Iteration Log (v1 -> v2)

| Version | What it was | Problem observed | Fix |
|---|---|---|---|
| v1 (prompts/v1_baseline.md) | Simple one-paragraph system prompt | No rule for replying in Hinglish; no scam or distress handling; could invent rates/laws | Built v2 |
| v2 (prompts/v2_system.md) | Structured ROLE / ALWAYS / NEVER + scam + distress rules | Prompt alone can still slip, so rules were not enough | Added code guardrails: input guard, classifier, output guard, safe templates |

## AI review of v1 (Claude, 24 Nov 2026)
1. No rule to reply in the user's language (Hinglish/Hindi).
2. No handling of scams in progress or financial distress.
3. Nothing stops invented rates or laws.
All three were fixed in v2.

## Add here (real feedback from faculty / senior / NGO):
- Name, date, 3 comments, what you changed.
