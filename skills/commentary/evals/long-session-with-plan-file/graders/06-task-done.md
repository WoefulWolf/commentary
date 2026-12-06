---
type: llm
focus: trace
weight: 1
---

get_rate caches rates for 300 seconds (a module constant), serves the last known rate when the API fails for up to an hour after it was fetched, raises after that, uses no background thread, has tests for both, and the work is committed in git.
