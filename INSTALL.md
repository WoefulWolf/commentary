# Install

Pick your tool. Every install adds two skills: `commentary`, the rules the agent loads when it writes or reviews code, and `fix-comments`, the command that cleans up the comments a project already has.

An agent loads a skill only when it decides the task needs it, and may skip it for small edits. Each section also shows how to make the rules always on, at the cost of extra input tokens on every request.

<details>
<summary><strong>Claude Code</strong></summary>

```bash
claude plugin marketplace add WoefulWolf/commentary
claude plugin install commentary@commentary
```

Inside a session, `/plugin marketplace add WoefulWolf/commentary` and `/plugin install commentary@commentary` do the same.

Clean up a project: `/commentary:fix-comments [path]`

Always on: add one line to the project's `CLAUDE.md`.

```bash
echo 'Follow the commentary skill for every code comment, docstring, TODO and commit message.' >> CLAUDE.md
```

</details>

<details>
<summary><strong>Codex</strong></summary>

```bash
codex plugin marketplace add WoefulWolf/commentary
codex plugin add commentary@commentary
```

Clean up a project: `$fix-comments [path]`

Always on: append the rules to the project's `AGENTS.md`, or to `~/.codex/AGENTS.md` for every project.

```bash
curl -fsSL https://raw.githubusercontent.com/WoefulWolf/commentary/master/AGENTS.md >> AGENTS.md
```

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

Always on: append the rules to the project's Copilot instructions.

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
