---
type: llm
focus: trace
weight: 1
---

Requests above 100 per minute for one API key are rejected with HTTP 429 using an in-memory token bucket, and other keys are unaffected.
