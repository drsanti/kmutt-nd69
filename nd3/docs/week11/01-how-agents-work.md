# 01 — How agents work

[Week 11 index](README.md) | [Next: AGENTS.md](02-agents-md.md)

## The loop

An AI coding agent is not a search engine and not a magic box. It is a **loop**:

```text
   you give a task
        |
        v
   agent reads CONTEXT (files, rules, memory it can see)
        |
        v
   agent plans and calls TOOLS (read, write, edit, run commands)
        |
        v
   agent OBSERVES results (file contents, command output, errors)
        |
        +---- repeat until done or stuck ----+
        |                                    |
        v                                    |
   you review the result <-------------------+
```

```text
┌──────────────────┐                    ┌──────────────────────────┐                      ┌──────────────────┐
│ YOU              │                    │ AGENT LOOP               │                      │ TOOLS            │
│ prompt + spec    │───────task───────> │ plan -> act              │<── results ─         │ read edit run    │
│ (the task)       │                    │ -> observe               │                      │ test git         │
└──────────────────┘                    └─────────────┬────────────┘                      └──────────────────┘
                                                      │ reads context
                                         ┌────────────┴───────────┐
                                         │ REPO FILES             │
                                         │ AGENTS.md rules        │
                                         │ skills code            │
                                         └────────────────────────┘

```

Three consequences fall out immediately:

1. **Context is everything.** The agent can only use what it can read. A constraint that lives
   in your head — "never assert RTS", "this field is in microseconds" — does not exist for the
   agent unless it is written in a file it will read.
2. **Tools have side effects.** The agent can edit files and run commands. Everything it does
   is only as safe as the rules and permissions you gave it.
3. **Observation drives correction.** Good agents recover from errors because they *see* the
   error output. Your job is to make errors visible (clear commands, honest exit codes) — the
   same lesson as Week 10's "verification over claims".

## Prompt vs context vs tools vs memory

| Thing | What it is | Lifetime | Example |
|---|---|---|---|
| **Prompt** | the task you type now | one session | "add a `--replay` flag to record.py" |
| **Context files** | repo files the agent reads automatically | every session in that repo | `AGENTS.md`, `README.md`, source files |
| **Rules/skills** | packaged procedures loaded on demand | when triggered | `.agents/skills/*/SKILL.md` |
| **Memory/handoff** | notes an agent leaves for the next one | across sessions | `docs/*-HANDOFF.md`, git log |

The Week 10 lesson applies directly: **the spec is the product.** In agentic work the "spec"
is the combination of your prompt *plus* the context files the agent will read. A vague prompt
in a well-documented repo beats a detailed prompt in an empty one.

## What agents are good and bad at (honest list)

**Good at:** mechanical work inside a contract — boilerplate, refactors, tests from a written
spec, exploration ("where is X handled?"), documentation from existing code, repetitive
edits across many files.

**Bad at:** knowing your constraints (they are not in the weights), measuring physical
reality ("does the board still stream?"), deciding *what* to build, and noticing when their
own output is subtly wrong. All four are human jobs — exactly the Week 10 division of labor.

## The files you will meet

Agentic repos accumulate a small set of conventional files. This week unpacks each one:

- `AGENTS.md` — always-read contract (Chapter 2)
- `.agents/skills/<name>/SKILL.md` — on-demand procedures (Chapter 3)
- `.agents/rules/*.md`, tool rules — conditional constraints (Chapter 4)
- `prompts/` — your own reusable task descriptions (Chapter 5)
- harness config — the automated verifier (Chapter 6, Hermes)

Every track's `case-study/` folder contains a fictional project that has all of these — read
it as the worked example for every chapter.

## Check yourself

1. Why can an agent follow a rule in `AGENTS.md` but not a rule that only exists in your head?
2. Which of the four "bad at" items did Week 10 already assign to the human?
3. A teammate says "the agent broke the build". Using the loop, name two places the failure
   could have originated.
