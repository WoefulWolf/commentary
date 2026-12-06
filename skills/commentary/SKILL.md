---
name: commentary
description: How to write code comments, docstrings and TODOs that stay useful to future readers. Use whenever you write, edit, refactor or review code in any language, or the user asks about comment style. Covers what to comment (why, contracts, warnings, dense code), what never to comment (restated code, progress reports, change history, references to chat, local files or unwritten plans), and plain ASCII wording without AI-style filler.
---

# Commentary

Write every comment for a reader who has only the repository and the public internet. They never saw the chat, your plan, your scratch files or your machine.

Before writing a comment, check all three. If any fails, don't write it.

1. It tells the reader something they can't get from a quick read of the code.
2. It makes sense with only the repository and public links.
3. It will still be true once this change is merged.

## What to comment

Prefer one comment at the head of a function over several in its body.

- **What and why, at the head.** What a function, class or module does and its contract: inputs, outputs, errors, side effects, units, ordering or threading needs. Then the reasons the code can't show: the constraint behind the design, the obvious alternative and why it was rejected, where a value comes from. Skip what the name and signature already say.
- **Dense code.** Bit manipulation, packed formats, codecs, checksums, fixed-point math, SIMD and complex regexes can stay hard to read however well they're written. Next to such a line or block, even inside a body, say what it means in the domain's terms: "texel i's 2-bit palette index is bits 2i..2i+1", not "shift right by 2*i and AND with 3". Use a named constant or small helper instead if that makes it readable at no cost. Plain assignments, loops and calls never qualify.
- **Warnings.** Inside a body, warn about what a reader would otherwise get wrong: a clever trick, an ugly workaround, an ordering or locking requirement, a value that looks wrong but isn't.
- **Surprises.** For unidiomatic code, say why the usual idiom wasn't used, so nobody reverts it. For a bug fix that makes code look odd, say what breaks without it and link the issue. A fix that reads naturally needs no comment.
- **Sources.** Link the original of copied or adapted code (and its license, if different), and the spec, RFC or doc that code implements, at a stable anchor or version. Only link a URL you already have: one fetched or used earlier in the conversation, or one already in the repository or in material the user gave you. Don't search or fetch pages just to add a link. Without a URL, name the source: "RFC 5321 section 4.5.3.1.1", "Khronos Data Format spec, BC1 section".
- **Unfinished work.** A TODO in the project's format that says what is missing and what happens until it's done, with the issue if there is one. "TODO: fix later" says nothing.

```c
// Spread the low 16 bits of x so bit n lands at bit 2n (Morton/Z-order encode).
x = (x | (x << 8)) & 0x00FF00FF;

/* Must hold dev->lock: the IRQ handler reads tx_head concurrently. */
dev->tx_head = next;
```

## What never to comment

- **How plain code works.** Make it obvious instead: better names, a named condition, an extracted function, a named constant. A comment can't rescue unclear code, and if you can't write a short, clear comment, fix the code. Never restate readable code (`i += 1  # increment i`).
- **Section labels in a body.** "Step 1: parse", "Step 2: validate" means the function should be split into functions with those names.
- **Anything the reader can't open.** This is the rule agents break most. Allowed: files tracked in the repository, the project's issues, PRs, commits and shared docs, and public URLs. Never: the conversation ("as discussed", "per your request", "the user wants", "option B"), plans that live only in chat, a plan file or memory ("phase 2 of the design", "step 3 of the refactor", "milestone 1"), local or ignored files (absolute paths, scratch notes, `.env`, build output, anything untracked), or private context (DMs, meetings). Write the information itself into the comment, or put it in a committed doc or the issue tracker and link that.
- **Plans in disguise.** "Later", "yet", "for now", "eventually", "in a separate change", "is planned" and "will be replaced" point at a next step the reader can't see. Write a TODO instead that says what's missing and what happens until it's done: "TODO: move buckets to a shared store before running more than one instance; until then each instance enforces its own limit."
- **History.** No progress reports or changelogs: "Added...", "Updated to...", "Now uses...", "Previously...", "Changed from X to Y", "Fixed", "Refactored", "Done", "WIP". That belongs in the commit message and PR description.
- **Dead text.** No commented-out code; version control keeps it. No placeholder elisions such as `// ... existing code ...` in a real file: they replace the code they stand for.

```python
# Bad
# As discussed, use 30s instead of 10s (see phase 2 notes)
TIMEOUT = 30

# Good
# The reports endpoint takes up to 25 s for large accounts (#812).
TIMEOUT_SECONDS = 30
```

## Keep comments true and in scope

A wrong comment is worse than none. When you change code, update or delete every comment that describes it, including TODOs you just finished. Don't add comments to code you aren't otherwise changing, and don't rewrite other people's accurate comments. When asked to clean up or review comments, apply these rules to existing ones too.

## How to write them

Write like a busy engineer types: short, direct and readable. Plain words, no slang or texting shortcuts ("w/", "b/c").

- State facts. No hedging ("I think", "should work"); name a known limitation exactly.
- Check every number. A value, computed result, output or example in a comment must be one you ran or verified, such as the exact float an expression produces. If you haven't checked it, say it without the number ("float error can leave the result just below a whole cent"). A precise wrong number misleads more than a vague right one.
- No filler: "This function is responsible for", "Here we", "Let's", "Simply", "Note that", "In order to".
- No AI-style slop, which readers spot at once and then skim: "crucial", "robust", "seamless(ly)", "leverage", "utilize", "comprehensive", "delve", "elegant", "It's worth noting", "Importantly,", "This ensures that", "not just X, but Y", lists padded to three, a closing line that repeats the comment, emojis, exclamation marks, and Markdown bold or headings that no doc tool renders.
- Don't address the reader or the user, and don't credit tools ("Generated by AI") unless the project requires it.
- Plain ASCII in English comments. Nobody types an em dash in a comment, and typographic characters turn into junk when a tool reads the file with another encoding. Use `-`, `,` or `:` instead of en and em dashes (U+2013, U+2014), straight quotes instead of curly ones, `...` instead of an ellipsis, `->` `<-` `=>` instead of arrows, `x` `<=` `>=` `!=` `~` `+/-` instead of math signs, "section" instead of U+00A7, words instead of bullets, check marks and emoji, and ordinary spaces instead of non-breaking or zero-width ones. Use non-ASCII only when the comment is about that character (name it by code point), when the project's comment language needs it, or in a proper name. Never change a file's encoding.
- Follow the project's conventions: doc-comment format, TODO style, language, line length.

The same rules apply to everything that gets committed: docstrings, config comments, test names, READMEs, commit messages and PR descriptions. A commit message describes what the commit does and its known limits as facts ("Nothing reads the snapshot; checkout still calls get_rate directly"), not what comes next.

## Before you finish

Scan the comments in your diff, and your commit message, for `phase`, `step N`, `milestone`, `the plan`, `later`, `yet`, `for now`, `eventually`, `separate change`, `planned`, `as discussed`, `per your`, `the user`, `added`, `updated`, `now`, `new`, `previously`, `fixed`, `crucial`, `robust`, `seamless`, `leverage`, `worth noting`, absolute paths, `...`, `existing code`, and non-ASCII characters (`grep -nP '[^\x00-\x7F]' <files>`). Check each hit, then reword or delete.

More before/after examples are in [references/examples.md](references/examples.md). Read it only when unsure how a rule applies.
