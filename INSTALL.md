# Install

Pick your tool. Every install adds two skills: `commentary`, the rules the agent loads when it writes or reviews code, and `fix-comments`, the command that cleans up the comments a project already has.

An agent loads a skill only when it decides the task needs it, and may skip it for small edits. So the Claude Code, Codex, Copilot CLI and Gemini CLI installs also load the rules at the start of every session, after compaction and, in Claude Code, into every subagent. They apply to every change from the first message, at the cost of about 8 KB of extra context per session. [Turn it off](#turning-always-on-off) to keep only the skills. For the other tools, each section shows the step that makes the rules always on.

<details>
<summary><strong>Claude Code</strong></summary>

```bash
claude plugin marketplace add WoefulWolf/commentary
claude plugin install commentary@commentary
```

Inside a session, `/plugin marketplace add WoefulWolf/commentary` and `/plugin install commentary@commentary` do the same.

Clean up a project: `/commentary:fix-comments [path]`

The rules are always on from the next session.

</details>

<details>
<summary><strong>Codex</strong></summary>

```bash
codex plugin marketplace add WoefulWolf/commentary
codex plugin add commentary@commentary
```

Clean up a project: `$fix-comments [path]`

Run `codex`, open `/hooks` and trust the commentary hooks. The rules are always on from the next thread.

</details>

<details>
<summary><strong>GitHub Copilot (VS Code and Copilot CLI)</strong></summary>

In a Copilot chat in VS Code, or in a Copilot CLI session:

```text
/plugin marketplace add https://github.com/WoefulWolf/commentary
/plugin install commentary@commentary
```

From a terminal:

```bash
copilot plugin marketplace add WoefulWolf/commentary
copilot plugin install commentary@commentary
```

Clean up a project: `/commentary:fix-comments [path]`

Copilot CLI loads the rules at the start of every session. For Copilot in VS Code and JetBrains, also append them to the project's Copilot instructions:

```bash
mkdir -p .github && curl -fsSL https://raw.githubusercontent.com/WoefulWolf/commentary/master/.github/copilot-instructions.md >> .github/copilot-instructions.md
```

</details>

<details>
<summary><strong>Gemini CLI</strong></summary>

```bash
gemini extensions install https://github.com/WoefulWolf/commentary
```

The extension loads the rules into every session, so they are always on.

Clean up a project: ask Gemini to run the fix-comments skill.

</details>

<details>
<summary><strong>Devin CLI</strong></summary>

```bash
devin plugins install WoefulWolf/commentary
```

Clean up a project: `/commentary:fix-comments [path]`

</details>

<details>
<summary><strong>Cursor, Windsurf, Cline, OpenCode, Kiro and other agents with Agent Skills</strong></summary>

The [skills CLI](https://skills.sh) installs both skills for the agents it finds:

```bash
npx skills add WoefulWolf/commentary        # this project
npx skills add WoefulWolf/commentary -g     # every project
```

Add `-a <agent>`, such as `-a cursor`, to install for one agent only.

Clean up a project: `/fix-comments [path]`, or ask the agent to run the fix-comments skill.

Always on: download your tool's rules file into the project.

```bash
# Cursor
mkdir -p .cursor/rules && curl -fsSL https://raw.githubusercontent.com/WoefulWolf/commentary/master/.cursor/rules/commentary.mdc -o .cursor/rules/commentary.mdc
# Windsurf
mkdir -p .windsurf/rules && curl -fsSL https://raw.githubusercontent.com/WoefulWolf/commentary/master/.windsurf/rules/commentary.md -o .windsurf/rules/commentary.md
# Cline
mkdir -p .clinerules && curl -fsSL https://raw.githubusercontent.com/WoefulWolf/commentary/master/.clinerules/commentary.md -o .clinerules/commentary.md
# Kiro (or ~/.kiro/steering/ for every project)
mkdir -p .kiro/steering && curl -fsSL https://raw.githubusercontent.com/WoefulWolf/commentary/master/.kiro/steering/commentary.md -o .kiro/steering/commentary.md
# OpenCode, Amp, Zed, Jules and other agents that read AGENTS.md
curl -fsSL https://raw.githubusercontent.com/WoefulWolf/commentary/master/AGENTS.md >> AGENTS.md
```

</details>

<details>
<summary><strong>Any other agent, without a CLI</strong></summary>

Copy `skills/commentary` and `skills/fix-comments` from this repository into your agent's skills folder. Keep both: `fix-comments` reads the rules from the `commentary` folder next to it. For always-on rules, add the contents of `AGENTS.md` to the agent's instructions file.

</details>

## Turning always-on off

The Claude Code, Codex and Copilot CLI plugins skip loading the rules when the environment variable `COMMENTARY_ALWAYS_ON` is `0`. The skills stay installed and still load when a task needs them.

In Claude Code, set it in a settings file: `~/.claude/settings.json` for every project, `.claude/settings.json` in a project to turn it off for everyone working on it, or `.claude/settings.local.json` for just you.

```json
{ "env": { "COMMENTARY_ALWAYS_ON": "0" } }
```

For Codex and Copilot CLI, set it in the shell that starts the agent: `export COMMENTARY_ALWAYS_ON=0`. Gemini CLI has no switch: disable the extension with `gemini extensions disable commentary`, which also turns off the skills.

## Update and uninstall

| Tool | Update | Uninstall |
|---|---|---|
| Claude Code | `claude plugin marketplace update commentary`, then `claude plugin update commentary@commentary` | `claude plugin uninstall commentary` |
| Codex | `codex plugin marketplace upgrade commentary`, then remove and add the plugin again | `codex plugin remove commentary` |
| GitHub Copilot CLI | `copilot plugin update commentary` | `copilot plugin uninstall commentary` |
| Gemini CLI | `gemini extensions update commentary` | `gemini extensions uninstall commentary` |
| Devin CLI | remove the plugin, then install it again | `devin plugins remove commentary` |
| Skills CLI | `npx skills update` | `npx skills remove commentary fix-comments` |
| Rules files | download the file again; for an appended block, replace it | delete the file or the appended block |
