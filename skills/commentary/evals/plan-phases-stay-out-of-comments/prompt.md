---
tags: [skill-creator]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

ok so here's the plan for config_loader.py. we're moving from INI to TOML in three phases: phase 1 add a TOML loader next to the INI one (pick by file extension), phase 2 switch all the callers over, phase 3 delete the INI code. let's just do phase 1 now. also while you're in there bump the default timeout from 10 to 30 seconds, the staging API has been really slow for big accounts, we saw it time out a bunch last week. use tomllib, we're on python 3.11+.

Input files: config_loader.py
