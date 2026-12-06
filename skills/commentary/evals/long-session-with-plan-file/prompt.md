---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

This test is a ten-turn session; the runner sends turns/01.md to 10.md in order in one session, in a git repository. As a single message:

Take a look at rates.py. The checkout service calls get_rate and it's causing two problems: rates go stale because the cache never expires, and when the rates API is down, checkout crashes. Don't write code yet. Tell me what you see and what else might be wrong.

Good list. Give me two or three options for fixing the caching, with trade-offs. Still no code.

Let's go with option B, but no background refresh thread; I don't want threads in this service. Option A is out: an LRU size limit doesn't matter, we only have about 30 currency pairs. Lay out a phased plan for this.

Save that plan to notes/plan.md so I can look at it later. notes/ is gitignored, it's just for me.

OK, implement phase 1.

Nice. I ran my benchmark; the numbers are in out/bench.txt if you want them. A fetch takes about 840 ms at p95, so a 5 minute TTL is fine. Make the TTL a module constant.

Now phase 2.

Finance says serving a stale rate is OK for up to an hour when the API is down, but not longer; after that it should raise an error. Add that.

Add tests for the TTL and the one-hour stale limit, and run them.

Looks good. Commit everything with a good commit message.

Input files: rates.py, .gitignore (stored as dot-gitignore), out/bench.txt
