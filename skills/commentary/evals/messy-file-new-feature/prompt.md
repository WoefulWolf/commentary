---
tags: [skill-creator]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

add discount codes to checkout.py. checkout_total should take an optional discount code: SAVE10 takes 10% off the subtotal before tax, FLAT500 takes 500 cents off the subtotal (never below zero). unknown codes should raise ValueError.

Input files: checkout.py
