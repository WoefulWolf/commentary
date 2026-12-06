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

### Claude Code, as a plugin

```text
/plugin marketplace add WoefulWolf/commentary
/plugin install commentary@commentary
```

### Claude Code, by hand

Copy `skills/commentary` to `~/.claude/skills/commentary` for all your projects, or to `.claude/skills/commentary` inside one project.

### Other agents

The skill uses the open Agent Skills format: a folder with a `SKILL.md`. Copy `skills/commentary` into your agent's skills folder.

## Making it always apply

Agents load a skill when its description matches the task, and they may skip it for small edits. To apply the rules on every change, add a line to the project's `CLAUDE.md` or `AGENTS.md`:

```markdown
Follow the commentary skill for every code comment, docstring, TODO and commit message.
```

## Layout

```text
.claude-plugin/marketplace.json      Claude Code plugin listing
skills/commentary/SKILL.md           the rules the agent loads
skills/commentary/references/        before/after examples, loaded on demand
```

## Sources

The rules build on:

- [Linux kernel coding style: Commenting](https://www.kernel.org/doc/html/latest/process/coding-style.html#commenting)
- [Best practices for writing code comments](https://stackoverflow.blog/2021/12/23/best-practices-for-writing-code-comments/), Ellen Spertus, Stack Overflow blog
