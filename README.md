# commentary

An agent skill that changes how AI coding agents write code comments: fewer of them, better ones, and none that only make sense to someone who read the chat.

It stops comments like these:

- line-by-line narration of what the code does
- "Phase 2 of the design", "as discussed", "per your request": references to a conversation nobody else saw
- progress reports and changelogs: "Updated to use...", "Now handles...", "Fixed bug where..."
- pointers to local or gitignored files
- `TODO: fix later`
- commented-out code and `// ... existing code ...` placeholders
- AI-style slop: "crucial", "seamlessly leverages", "It's worth noting", emojis
- em dashes, curly quotes, arrows and other characters nobody types on a keyboard

And asks for these instead: what a function does and why, plain-language explanations of dense code such as bit manipulation, warnings about surprising code, links to sources and specs, and self-contained TODOs, all in plain ASCII.

- The rules: [skills/commentary/SKILL.md](skills/commentary/SKILL.md)
- Before/after examples: [skills/commentary/references/examples.md](skills/commentary/references/examples.md)

## Install

Claude Code:

```bash
claude plugin marketplace add WoefulWolf/commentary
claude plugin install commentary@commentary
```

The rules then load at the start of every session and into every subagent, so they apply to every change without waiting for the agent to pick the skill. To keep only the skill, set `COMMENTARY_ALWAYS_ON` to `0` ([how](INSTALL.md#turning-always-on-off)).

Codex, GitHub Copilot, Gemini CLI, Devin, Cursor, Windsurf, Cline, OpenCode, Kiro and other agents: see [INSTALL.md](INSTALL.md). It also covers always-on rules for each tool, and how to update or uninstall.

## Cleaning up an existing project

The rules guide comments the agent writes from now on. To fix the comments a project already has, run:

```text
/commentary:fix-comments [path]
```

That is the Claude Code name; [INSTALL.md](INSTALL.md) lists it for each tool. It scans the tracked files under `path`, or the whole repository, and deletes or rewrites comments that break the rules: narration, change history, references to plans and chats, commented-out code, typographic characters and slop. It changes comments only, skips vendored and generated code, and doesn't commit. It stops if there are uncommitted changes, so the cleanup is one diff you can review. Comments it can't fix without guessing, such as a missing reason or a comment that disagrees with the code, are listed for you instead.

## Editing the rules

`skills/commentary/SKILL.md` is the source of the rules. The always-on rules files listed in [INSTALL.md](INSTALL.md) and the hook outputs in `hooks/` are generated from it, so after changing it run:

```bash
python scripts/sync-rules.py
```

`python scripts/sync-rules.py --check` changes nothing and exits 1 if a generated file is out of date.

## Layout

```text
skills/commentary/SKILL.md           the rules the agent loads
skills/commentary/references/        before/after examples, loaded on demand
skills/commentary/evals/             eval cases for claude plugin eval
skills/fix-comments/SKILL.md         the cleanup command
INSTALL.md                           install steps for each tool
.claude-plugin/marketplace.json      Claude Code plugin listing
.codex-plugin/, .agents/plugins/     Codex plugin and marketplace
.github/plugin/                      GitHub Copilot CLI plugin and marketplace
.devin-plugin/                       Devin CLI plugin
gemini-extension.json                Gemini CLI extension
AGENTS.md, .cursor/, .windsurf/,     always-on rules files, generated
.clinerules/, .kiro/,                from skills/commentary/SKILL.md
.github/copilot-instructions.md
hooks/                               session hooks, and the rules output they print (generated)
scripts/sync-rules.py                regenerates the rules files and hook outputs
```

## Sources

The rules build on:

- [Linux kernel coding style: Commenting](https://www.kernel.org/doc/html/latest/process/coding-style.html#commenting)
- [Best practices for writing code comments](https://stackoverflow.blog/2021/12/23/best-practices-for-writing-code-comments/), Ellen Spertus, Stack Overflow blog
- [Code Tells You How, Comments Tell You Why](https://blog.codinghorror.com/code-tells-you-how-comments-tell-you-why/), Jeff Atwood, Coding Horror
