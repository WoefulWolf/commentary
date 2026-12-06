---
name: fix-comments
description: Scan the comments, docstrings and TODOs of an existing project and rewrite or delete the ones that break the commentary rules. Changes comments only, never code. Run only when the user asks for it; takes an optional path to limit the scan.
argument-hint: "[path]"
disable-model-invocation: true
---

# Fix comments

Bring the existing comments in this project in line with the commentary rules. Change comments and docstrings only: no renames, no refactors, no behavior changes.

## 1. Load the rules

Read `../commentary/SKILL.md`, relative to this file's folder, before anything else. Read `../commentary/references/examples.md` when unsure how a rule applies. Those rules decide what to keep, rewrite or delete; this file only says how to run the cleanup.

## 2. Set the scope

- Scan the path in the arguments (`$ARGUMENTS`); with no arguments, the whole repository.
- Only files git tracks: `git ls-files -- <path>`. Ignored and untracked files aren't part of the project.
- Skip code the project doesn't own: vendored and third-party folders (`vendor/`, `third_party/`, `node_modules/`), generated files ("Code generated", "DO NOT EDIT", "@generated"), minified files, lockfiles, and copied files whose header names another project. Editing them makes the next update harder.
- Run `git status --porcelain --untracked-files=no -- <path>`. If it lists anything, stop and ask the user to commit or stash first, so the cleanup is one diff they can review and revert on its own.
- With more than about 40 source files in scope and a way to start subagents, split the files by folder and give each subagent the rules path, this file's path, its file list, and steps 3 to 5. Merge their reports into one.

## 3. Find the problems

Start with a search for the patterns a grep can catch:

```sh
git grep -nIiE '(#|//|/\*|^[[:space:]]*\*|--|<!--).*(phase [0-9]|step [0-9]|milestone|the plan|as discussed|per (your|the user)|the user|for now|eventually|separate (change|pr)|later|(^|[^a-z])yet([^a-z]|$)|planned|will be replaced|previously|now (uses|handles|supports)|(added|updated|changed|fixed|refactored) |crucial|robust|seamless|leverag|worth noting|existing code|todo:? *$|fixme:? *$|[a-z]:\\|/home/|/users/)' -- <path>
git grep -nIP '[^\x00-\x7F]' -- <path>
```

Then read every file in scope that has comments. Narration, section labels, doc comments that restate the signature, stale comments and commented-out code can't be grepped.

## 4. Fix them

For each comment that breaks a rule:

- **Delete** narration of plain code, section labels, commented-out code (git keeps it), change history, dead placeholders, and references to chat, plans or local files that carry no other information.
- **Rewrite** the rest so the information survives: a plan in disguise becomes a TODO that says what's missing and what happens until it's done; a pointer to a local file or a chat becomes the fact itself; typographic characters become ASCII; filler and slop go, the content stays.
- **Never invent** a reason, source, issue number, URL or value. Find the why in the code, tests, docs or history (`git log -L <start>,<end>:<file>`, `git blame` then `git show`). If it isn't there, don't guess: leave the comment and list it in the report.
- **Stale comments**: if the comment and the code disagree and the history or tests show which is right, fix the comment. If the code may be the bug, don't touch either; list it.
- **Numbers**: check every number in a comment you keep or write, as the rules say. Fix a wrong one only if you verified the right value.
- **Leave alone**: license and copyright headers, shebangs, encoding lines, tool directives (`# noqa`, `# type: ignore`, `// eslint-disable`, `// @ts-expect-error`, `#pragma`, `//go:build`, `// nolint`, `<!-- prettier-ignore -->`), doc-comment tags that generate docs or types (`@param`, `:param:`, JSDoc types), and comments in another human language (don't translate them).
- **Docstrings can be code**: doctests, CLI help built from `__doc__`, and API docs read them at run time. Keep their format and examples working.
- **Don't add** comments to code that has none, except a TODO or fact that replaces one you removed. Code that only a comment could make clear needs a rename or refactor, which this command doesn't do: list it.
- Keep the file's style: comment markers, indentation, line width, line endings and encoding.

## 5. Check

- Run the step 3 searches again on the changed files. Every remaining hit must be one you chose to keep.
- Read `git diff`: only comment and docstring lines should change. Revert any other change.
- If the project has tests, doctests or a type check that run in a few minutes, run them.

## 6. Report

Don't commit. Tell the user, in plain ASCII:

- how many comments you deleted and rewrote, and in how many files
- what kinds you fixed most (narration, history, plan references, ASCII, stale)
- "Needs a human", as `file:line` with one line each: comment and code that disagree, missing reasons you couldn't find, vague TODOs, and code that needs clearer names or structure instead of a comment
- what you skipped (vendored, generated, folders not read)

Then ask the user to review `git diff` before committing.
