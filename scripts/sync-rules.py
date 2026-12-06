"""Write the always-on rule files for other agents from skills/commentary/SKILL.md.

Run after editing SKILL.md: python scripts/sync-rules.py
With --check it changes nothing and exits 1 if a rule file is out of date.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "commentary" / "SKILL.md"

# Rule file -> frontmatter the tool needs to load it on every request.
TARGETS = {
    "AGENTS.md": "",
    ".cursor/rules/commentary.mdc": "---\ndescription: How to write code comments, docstrings and TODOs\nglobs:\nalwaysApply: true\n---\n\n",
    ".windsurf/rules/commentary.md": "---\ntrigger: always_on\n---\n\n",
    ".clinerules/commentary.md": "",
    ".github/copilot-instructions.md": "",
    ".kiro/steering/commentary.md": "---\ninclusion: always\n---\n\n",
}


def read(path):
    return path.read_text(encoding="utf-8").replace("\r\n", "\n")


def rules():
    body = read(SKILL).split("---\n", 2)[2].lstrip()
    # The examples file isn't copied along with the rule files, so drop the pointer to it.
    return re.sub(r"\n+More before/after examples are in [^\n]*\n*$", "\n", body)


def main():
    check = "--check" in sys.argv[1:]
    body = rules()
    stale = []
    for rel, header in TARGETS.items():
        path = ROOT / rel
        want = header + body
        if path.exists() and read(path) == want:
            continue
        stale.append(rel)
        if not check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(want, encoding="utf-8", newline="\n")
    for rel in stale:
        print(("out of date: " if check else "wrote ") + rel)
    sys.exit(1 if check and stale else 0)


if __name__ == "__main__":
    main()
