# ND03 — Week 10: The System You Built — Architecture & Design Lecture

> **Lecture week — no lab.** Read the core foundations first, then the ND03 chapters. Come ready to discuss; the [mini-challenge](mini-challenge.md) is a paper exercise you will use at the on-site workshop.

![course](https://img.shields.io/badge/course-KMUTT%20ND69-1a2f5a?style=flat-square)
![track](https://img.shields.io/badge/track-ND03-6d28d9?style=flat-square)
![week](https://img.shields.io/badge/week-10-334155?style=flat-square)
![lang](https://img.shields.io/badge/lang-EN-2563eb?style=flat-square)
![kind](https://img.shields.io/badge/kind-lecture-2e8b57?style=flat-square)

**Session:** Saturday 5 December 2026 · Online · 09:00–12:00  
**Topic:** *How the whole system works — sensors, telemetry, learned perception, deterministic control and the HMI as one designed system — and how to design systems when AI writes the code*  
**Track Focus for ND03:** **Automation & Robotics — the control loop, state machines and safety, the digital twin, and deterministic design**

Nine weeks of labs produced one system: a board, a firmware, a wire protocol, an IMU stream, a
motion model, a state machine and a factory cell drawn live on the touchscreen. This week steps
back and looks at the **architecture of automation** — where AI/ML ends and deterministic
control begins, why the state machine is the spine, and how a digital twin is a *model* of the
machine driven by the same signals as the machine. It ends with the design discipline that
matters when an AI agent can generate the code: **the human owns the spec, the safety
boundaries and the verification.**

---

## Table of Contents

- Core foundations — read in this order:
  1. [The system at a glance](01-the-system-at-a-glance.md)
  2. [Layers and contracts](02-layers-and-contracts.md)
  3. [One sample, end to end](03-one-sample-end-to-end.md)
  4. [Designing systems when AI writes the code](04-designing-systems-when-ai-writes-code.md)
- ND03 chapters (`theory/`):
  1. [The control loop](theory/01-the-control-loop.md)
  2. [Determinism, state machines and safety](theory/02-determinism-state-machines-safety.md)
  3. [The digital twin and the HMI](theory/03-the-digital-twin-and-the-hmi.md)
  4. [Designing robotic tools](theory/04-designing-robotic-tools.md)
- [Self-Check](checkpoint.md) (with answers)
- [Mini Challenge — design a cell tool on paper](mini-challenge.md)
- Previous week: [Week 09](../week09/README.md) · Next week: [Week 11 — Working with AI Agents](../week11/README.md) · [Track Index](../README.md)

---

## Learning Outcomes

- **Draw the automation loop** — measure → estimate → decide → act — and place sensors, the
  model, the FSM and the display on it correctly.
- **Explain why the state machine is the spine:** AI output is advisory input to a deterministic
  core, never the authority over motion.
- **Distinguish "AI detected" from "safe to act"** — guards, interlocks, and why the emergency
  stop overrides everything.
- **Understand the digital twin:** the HMI is a model of the machine driven by the same
  telemetry, updated by an animation loop within a drawing budget.
- **Design deterministically** — spec first, named failure states, observable telemetry, and
  verification that does not depend on the generator's mood.

---

## Schedule (09:00–12:00) — lecture and discussion

| Time | Block | Topic | Reading |
| :--- | :--- | :--- | :--- |
| **09:00–09:20** | Warm-up | Course map: what Weeks 01–09 built | [Core 01](01-the-system-at-a-glance.md) |
| **09:20–09:50** | Block 1 | Layers and contracts — why boundaries exist | [Core 02](02-layers-and-contracts.md) |
| **09:50–10:20** | Block 2 | One sample, end to end — the latency budget | [Core 03](03-one-sample-end-to-end.md) |
| **10:20–10:30** | Break | | |
| **10:30–11:00** | Block 3 | ND03 deep-dive: control loop + FSM/safety | [Theory 01](theory/01-the-control-loop.md) · [02](theory/02-determinism-state-machines-safety.md) |
| **11:00–11:30** | Block 4 | ND03 deep-dive: digital twin + tool design | [Theory 03](theory/03-the-digital-twin-and-the-hmi.md) · [04](theory/04-designing-robotic-tools.md) |
| **11:30–12:00** | Design exercise | Paper design: your cell tool, its states, its guards | [Mini-challenge](mini-challenge.md) + [Core 04](04-designing-systems-when-ai-writes-code.md) |

---

## How to use this week

1. Read the four shared chapters first — they are the spine every track shares.
2. Read the four ND03 chapters — they go deeper on the parts an automation engineer owns.
3. Do the [self-check](checkpoint.md) before the session; the answers are collapsed under each
   question.
4. Bring a pencil to the [mini-challenge](mini-challenge.md): you will sketch a state machine and
   a cell layout on paper — the first artifact of the on-site workshop.

**Discussion prompt:** Week 09's `robot_fsm.py` prints actuator messages — it is a *simulator*,
not a safety controller. Where exactly is the line between "a demo that acts" and "a system that
is allowed to act" — and who gets to decide?
