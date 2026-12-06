---
tags: [skill-creator]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

I need a BC1 (DXT1) decoder in C for our texture tool. Write bc1.c with `void bc1_decode_block(const uint8_t block[8], uint8_t out_rgba[64])` that decodes one 4x4 block into 16 RGBA8 pixels, row-major. Handle both the 4-color mode and the 3-color + transparent mode.
