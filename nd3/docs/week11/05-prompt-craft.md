# 05 — Prompt craft: from spec to prompt

[Week 11 index](README.md) | [Previous: Rules and config](04-rules-and-config.md) | [Next: Hermes](06-hermes.md)

## The prompt is the task; the repo is the context

Week 10 taught you to write *specs* — requirements, contracts, budgets, acceptance checks.
Chapter 5 of that week ended with: "the teams that write the spec first will finish." In
agentic work the same artifact reappears as the **prompt**: a spec, addressed to an agent,
inside a repo that already carries its own context.

A good agent prompt has five parts:

| Part | Question it answers | Week 10 ancestor |
|---|---|---|
| **Goal** | what should exist when done | requirement paragraph |
| **Context pointers** | which files/docs to read first | architecture sketch |
| **Constraints** | what must not change / must hold | budgets + out-of-scope |
| **Acceptance checks** | how to know it worked | acceptance checks |
| **Report** | what to show when finished | evidence requirement |

```text
┌───────────────────────┐      ┌─────────────────────┐      ┌──────────────────────┐      ┌───────────────────────┐      ┌──────────────────┐
│ GOAL                  │      │ CONTEXT             │      │ CONSTRAINTS          │      │ ACCEPTANCE            │      │ REPORT           │
│ what exists when done │────> │ which files to read │────> │ what must not change │────> │ how to know it worked │────> │ evidence to show │
│                       │      │                     │      │                      │      │                       │      │                  │
└───────────────────────┘      └─────────────────────┘      └──────────────────────┘      └───────────────────────┘      └──────────────────┘



```

## Before and after

**Bad:**

```text
fix the imu stream, it's broken
```

The agent guesses what "broken" means, picks a layer, and produces plausible code.

**Good:**

```text
Goal: the telemetry stream drops samples silently when the link is busy.

Context: read docs/architecture.md (the sample path) and
src/stream/wrapper.py (the stream wrapper).

Constraints:
- Do not bypass the device SDK; fix inside the SDK-facing layer only.
- Must keep working with --replay sample files.

Acceptance checks:
- replay file produces identical sample count twice
- the stream's lost-sample counter increments correctly on a gap
  (use the existing gap-injection test if present)
- python -m pytest tests/ -k stream passes

Report: what you changed, which check proves the fix, any check
you could not run and why.
```

Same task, completely different outcome distribution. The good prompt *is* the Week 10 spec —
requirements, layer boundary, budgets, checks — compressed into a task.

## Prompt patterns that recur

- **Point, don't paste.** "Read X first" beats pasting X — the file is the source of truth and
  stays current.
- **Name the layer.** "Fix inside the SDK-facing layer" prevents the agent from "fixing" the
  symptom in app code — the exact failure mode Week 10 warned about.
- **Give the check, not the method.** "replay produces identical output twice" lets the agent
  choose how; "add a print statement" over-constrains.
- **Ask for the report.** "Which check proves it" forces the agent to connect work to evidence —
  the harness (Chapter 6) does the same thing mechanically.

## Prompts as files

When a prompt works, save it: `prompts/<task>.md` in the repo. Good prompts are reusable —
the next release, the next bug, the next teammate gets the same spec for free. This is also how
skills and prompts differ: a *skill* is a procedure the agent loads; a *prompt file* is a task
template *you* load. Both are worth versioning.

## The human part that never delegates

Even a perfect prompt cannot supply: the constraint nobody wrote down, the hardware truth
("the board actually reboots"), or the judgment call ("this trade-off is acceptable"). The
prompt's job is to make the agent's work *checkable*; your job remains deciding what "correct"
means. Week 10's loop — spec → generate → verify → record — is the same loop, now with the
agent inside step 2.

## Check yourself

1. Which of the five prompt parts would have prevented the "parse serial bytes in app code"
   failure?
2. Why is "point, don't paste" better than inlining the relevant code in the prompt?
3. Rewrite "make the dashboard faster" as a prompt with all five parts (one line each is fine).
