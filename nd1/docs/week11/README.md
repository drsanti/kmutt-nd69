# ND01 — Week 11: Working with AI Agents — Supplementary Guide

> **Supplement to the on-site workshop.** Self-study material: how agentic development actually
> works — `AGENTS.md`, skills, rules, prompts, and the Hermes test harness — taught through a
> fictional project you can read end to end.

![course](https://img.shields.io/badge/course-KMUTT%20ND69-1a2f5a?style=flat-square)
![track](https://img.shields.io/badge/track-ND01-0e7490?style=flat-square)
![week](https://img.shields.io/badge/week-11-334155?style=flat-square)
![lang](https://img.shields.io/badge/lang-EN-2563eb?style=flat-square)
![kind](https://img.shields.io/badge/kind-guide-2e8b57?style=flat-square)

**Format:** reading + case study, no scheduled lab. Work through it before or during the
on-site workshop — the [case study](case-study/README.md) is the hands-on part.

**Topic:** *The operating system of agentic development — the files that make an AI agent a
reliable teammate, and the harness that verifies what it produces.*

---

## Table of Contents

- Core chapters — read in this order:
  1. [How agents work](01-how-agents-work.md)
  2. [AGENTS.md](02-agents-md.md)
  3. [Skills](03-skills.md)
  4. [Rules and config](04-rules-and-config.md)
  5. [Prompt craft](05-prompt-craft.md)
  6. [Hermes — the test/automation harness](06-hermes.md)
- ND01 chapter (`guide/`):
  1. [Agentic workflow for embedded tools](guide/01-agentic-embedded-workflow.md)
- [Case study — `greenhouse-buddy`](case-study/README.md) — a fictional embedded CLI project
  with a complete set of agent files
- [Self-Check](checkpoint.md) (with answers)
- Previous week: [Week 10 — Architecture Lecture](../week10/README.md) · [Track Index](../README.md)

---

## Why this week exists

Week 10 ended with a design exercise: *specify a tool before building it.* The on-site workshop
builds that tool — and the fastest teams will be the ones who know how to aim an agent at it.
This guide teaches the aiming: the files agents read, the procedures they load, the rules that
constrain them, the prompts that direct them, and the harness that checks their work.

For ND01 the lens is **embedded/CLI work**: serial rules, wheel distribution, `--replay`
testability — the same constraints from Weeks 08–10, now encoded as agent files.

---

## How to use this week

1. Read the six core chapters — they are the spine.
2. Read the ND01 chapter — it applies the spine to embedded tool work.
3. Browse [`case-study/`](case-study/README.md) as a real repo: start at its `AGENTS.md`, then
   its `.agents/` folder, `prompts/`, `harness/`, and `src/`.
4. Do the [self-check](checkpoint.md) — answers are collapsed under each question.

**Discussion prompt:** in the case study, which single file would you delete first if the agent
kept making the same mistake — and what does that tell you about where the knowledge should
live?
