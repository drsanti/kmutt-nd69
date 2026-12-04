# ND03 — Week 11: Working with AI Agents — Supplementary Guide

> **Supplement to the on-site workshop.** Self-study material: how agentic development
> actually works — `AGENTS.md`, skills, rules, prompts, and the Hermes test harness —
> taught through a fictional project you can read end to end.

![course](https://img.shields.io/badge/course-KMUTT%20ND69-1a2f5a?style=flat-square)
![track](https://img.shields.io/badge/track-ND03-0f766e?style=flat-square)
![week](https://img.shields.io/badge/week-11-334155?style=flat-square)
![lang](https://img.shields.io/badge/lang-EN-2563eb?style=flat-square)
![kind](https://img.shields.io/badge/kind-guide-2e8b57?style=flat-square)

**Format:** reading + case study, no scheduled lab.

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
- ND03 chapter (`guide/`):
  1. [Agentic workflow for robotic systems](guide/01-agentic-robotics-workflow.md)
- [Case study — `cellpilot`](case-study/README.md) — a fictional automation-cell
  controller with a complete set of agent files
- [Self-Check](checkpoint.md) (with answers)
- Previous week: [Week 10 — Architecture Lecture](../week10/README.md) · [Track Index](../README.md)

---

## Why this week exists

Week 10 gave you the control-loop vocabulary: MEASURE → ESTIMATE → DECIDE → ACT, and the
rule that *"AI detected" ≠ "safe to act."* The workshop builds a cell tool — and the
safety-critical part is exactly where an agent needs the most guardrails.

For ND03 the lens is **safety and state machines**: transitions that must never be
skipped, interlocks that live in code *and* in agent files, and a harness where the
top level is always a human with an e-stop.

---

## How to use this week

1. Read the six core chapters — they are the spine.
2. Read the ND03 chapter — it applies the spine to robotics work.
3. Browse [`case-study/`](case-study/README.md) as a real repo.
4. Do the [self-check](checkpoint.md) — answers are collapsed under each question.

**Discussion prompt:** in `cellpilot`, the e-stop path is described in AGENTS.md, a rule,
a skill, *and* the harness's L4 gate. Why write the same safety fact four times —
and which copy does the most work when they disagree?
