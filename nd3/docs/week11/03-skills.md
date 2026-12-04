# 03 — Skills: procedures on demand

[Week 11 index](README.md) | [Previous: AGENTS.md](02-agents-md.md) | [Next: Rules and config](04-rules-and-config.md)

## What a skill is

A **skill** is a packaged procedure the agent loads *only when needed*. It lives at
`.agents/skills/<name>/SKILL.md` and has two parts:

```text
SKILL.md
   frontmatter:  name, description  <- the agent reads this to decide WHEN to load it
   body:         steps, commands, checks, references
```

The `description` field is the trigger: it tells the agent "load me when the task looks like
X". A well-written description is the difference between a skill that fires correctly and one
that sits unused.

## Why skills instead of AGENTS.md

AGENTS.md is always in context — every line costs attention every session. Skills are
**progressive disclosure**: the agent sees only the name+description until the task matches,
then loads the full procedure. Use this rule of thumb:

| Put it in AGENTS.md when… | Make it a skill when… |
|---|---|
| it applies to *every* task in the repo | it applies to *one kind* of task |
| it is short (a rule, a command) | it is a procedure (steps, sub-commands, checklists) |
| violating it is always wrong | it is right *sometimes*, in context |

Example from the case studies: "never parse serial bytes directly" belongs in AGENTS.md
(always true). "How to build, sign and publish a release artifact" belongs in a
skill (only needed when releasing).

## Anatomy of a good SKILL.md

```text
---
name: release-check
description: Build the package for this OS and publish the release artifact.
  Use when cutting a release or fixing packaging issues.
---

# Release check

1. Bump the version in pyproject.toml and __init__.py — they must match.
2. Run ./scripts/release.sh from the repo root.
3. Check the script's audit output: one artifact per platform,
   requirements pins the package, no source files leak into the bundle.
4. Report: version, platforms covered, any warnings verbatim.
```

```text
┌────────────────────┐                       ┌────────────────────┐                       ┌────────────────┐
│ TASK ARRIVES       │                       │ SKILL.md           │                       │ REPORT         │
│ agent sees only    │──────desc match─────> │ full procedure     │────────follow───────> │ done +         │
│ name + description │                       │ steps + checks     │                       │ evidence       │
└────────────────────┘                       └────────────────────┘                       └────────────────┘


                              no match -> agent proceeds without the skill

```

What makes this work:

- **Description names the trigger**, not just the topic ("when cutting a release").
- **Steps are commands and checks**, not prose — the agent can execute them literally.
- **It ends with what to report** — skills teach the agent what "done" looks like.
- **It references the real pipeline** (`release.sh`) instead of re-describing it —
  single source of truth stays in one place.

## Skill vs rule vs doc — the decision table

| Artifact | Agent sees it… | Use for |
|---|---|---|
| `AGENTS.md` | always, every session | standing rules, commands, gates |
| `.agents/rules/*.md` | when the rule's condition matches | conditional constraints (Chapter 4) |
| `SKILL.md` | when the description matches the task | multi-step procedures |
| `docs/*.md` | only if the agent chooses to read | deep references, tutorials |

A common mistake is putting a 40-step procedure in AGENTS.md (context bloat) or a one-line
rule in a skill (overhead). Match the container to the lifetime of the knowledge.

## Writing skills that survive contact

- **Test the trigger.** After writing a skill, try three tasks: one that should fire it, one
  that shouldn't, one borderline. Adjust the description until the firing is right.
- **Keep steps imperative and checkable.** "Run X, verify Y" beats "consider doing Z".
- **Version the skill with the repo.** A skill that references a script which moved is worse
  than no skill — same rot rule as AGENTS.md.

## Check yourself

1. A release procedure with 15 steps — AGENTS.md, skill, or doc? Why?
2. What is the single most important field in SKILL.md frontmatter, and what happens if it is
   vague?
3. Your case study's release skill says "report warnings verbatim". Why is that line
   there?
