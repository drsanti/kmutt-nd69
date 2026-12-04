# 02 — AGENTS.md: the contract file

[Week 11 index](README.md) | [Previous: How agents work](01-how-agents-work.md) | [Next: Skills](03-skills.md)

## What it is

`AGENTS.md` sits at a repo root and is read **automatically** by most coding agents at the
start of every session. It is the closest thing to a contract between you and the agent:
*these are the rules of this house.*

It is not documentation for humans (that is `README.md`), not a tutorial, and not a changelog.
It is a **list of things an agent must know to avoid predictable mistakes**.

```text
               ┌────────────────────────────┐
               │ AGENT                      │
               │ reads it every session     │
               │ all tasks, always          │
               └──────────────┬─────────────┘
                              │ guided by
               ┌──────────────┴─────────────┐
               │ AGENTS.md                  │
               │ the contract               │
               │ written by a human         │
               └──────────────┬─────────────┘
                              │ updated in the same commit
               ┌──────────────┴─────────────┐
               │ HUMAN OWNER                │
               │ decides what is            │
               │ true in this repo          │
               └────────────────────────────┘
```

## Anatomy — what belongs in it

A good AGENTS.md has five kinds of content:

| Section | Contains | Why the agent needs it |
|---|---|---|
| **Commands** | exact build/test/run commands that work | so it never guesses `npm test` vs `pytest` |
| **Conventions** | style, naming, commit rules | so output matches the codebase |
| **Landmines** | measured traps: "never do X, it causes Y" | the knowledge that is NOT derivable from code |
| **Gates** | actions requiring human approval | so it stops instead of pushing/flashing/deleting |
| **Scope** | what this repo is / is not | so it doesn't fix the wrong problem |

Notice the overlap with Week 10's spec artifacts: commands = interface, landmines = constraints,
gates = safety section. AGENTS.md is the *standing* version of the spec you write per-task.

## What does NOT belong

- Long tutorials or API references — link to docs instead; agents read what they need.
- Secrets, credentials, internal URLs — the file may be shared or leaked.
- Things that change weekly — put volatile status in a dated handoff doc, keep AGENTS.md stable.
- Aspirational rules nobody enforces — a rule without a check is a suggestion.

## The landmine test

The best AGENTS.md entries are **empirical**: they record something measured on real hardware or
a real failure, not something obvious from the code. Examples of the genre:

- "DTR low makes the board reboot ~4 s after open — always `rts=False, dtr=True` before
  `open()`" (measured, not in any datasheet)
- "the release command defaults to the staging environment — always pass `--env prod`
  explicitly or the artifact ships to the wrong place"
- "never hand-edit files under `generated/` — they are rebuilt by `make gen`; edit the
  source templates instead"

If a rule can be derived by reading the code, the agent will derive it. Spend AGENTS.md space
on what it **cannot** derive: measured behavior, cross-repo seams, owner decisions, gates.

## Keep it alive

AGENTS.md rots like any doc. The convention that works: **update it in the same change that
invalidates it.** Changed a command? Update the Commands section in the same commit. Discovered
a landmine? Add it while it is fresh. An outdated AGENTS.md is worse than none — it actively
teaches the agent wrong facts.

## Reading the case study

Each track's `case-study/AGENTS.md` is a complete fictional example. Read it against the five
sections above and ask of every line: *could the agent have discovered this itself, or did a
human have to write it down?* The answer tells you whether the line earns its place.

## Check yourself

1. Which AGENTS.md section would you put "always pass `--env prod` to the release command" in, and why?
2. Why is a measured hardware quirk a better AGENTS.md entry than a coding-style preference?
3. Your teammate wants to paste the entire API reference into AGENTS.md "so the agent knows
   everything". What is the better structure?
