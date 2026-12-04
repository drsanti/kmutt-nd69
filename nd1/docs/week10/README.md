# ND01 — Week 10: The System You Built — Architecture & Design Lecture

> **Lecture week — no lab.** Read the core foundations first, then the ND01 chapters. Come ready to discuss; the [mini-challenge](mini-challenge.md) is a paper exercise you will use at the on-site workshop.

![course](https://img.shields.io/badge/course-KMUTT%20ND69-1a2f5a?style=flat-square)
![track](https://img.shields.io/badge/track-ND01-0e7490?style=flat-square)
![week](https://img.shields.io/badge/week-10-334155?style=flat-square)
![lang](https://img.shields.io/badge/lang-EN-2563eb?style=flat-square)
![kind](https://img.shields.io/badge/kind-lecture-2e8b57?style=flat-square)

**Session:** Saturday 5 December 2026 · Online · 09:00–12:00  
**Topic:** *How the whole system works — device, wire protocol, SDK, model and application as one designed system — and how to design systems when AI writes the code*  
**Track Focus for ND1:** **Embedded Systems & IoT — the device boundary, the SDK as a product, and constraint-first design**

Nine weeks of labs produced one system: a board, a firmware, a wire protocol, two SDKs, a model
pipeline and the applications you wrote on top. This week steps back from any single lab and
looks at the **architecture** — what each layer promises, where the boundaries are, and why the
system holds together. It ends with the design discipline that matters when an AI agent can
generate the code: **the human owns the spec, the contracts and the verification.**

---

## Table of Contents

- Core foundations — read in this order:
  1. [The system at a glance](01-the-system-at-a-glance.md)
  2. [Layers and contracts](02-layers-and-contracts.md)
  3. [One sample, end to end](03-one-sample-end-to-end.md)
  4. [Designing systems when AI writes the code](04-designing-systems-when-ai-writes-code.md)
- ND01 chapters (`theory/`):
  1. [The device boundary](theory/01-the-device-boundary.md)
  2. [The SDK as a product](theory/02-the-sdk-as-a-product.md)
  3. [From samples to decisions](theory/03-samples-to-decisions.md)
  4. [Designing under constraints](theory/04-designing-under-constraints.md)
- [Self-Check](checkpoint.md) (with answers)
- [Mini Challenge — design a tool on paper](mini-challenge.md)
- Previous week: [Week 09](../week09/README.md) · Next week: [Week 11 — Working with AI Agents](../week11/README.md) · [Track Index](../README.md)

---

## Learning Outcomes

- **Draw the whole system** from the physical world to a screen, and name the contract at every
  boundary.
- **Explain the device boundary:** why firmware owns sampling and framing, why apps never parse
  serial bytes, and what the DTR/RTS measurement teaches about interface contracts.
- **Treat the SDK as a product:** CLI + library in one wheel, versioned, distributed — and why
  your code consumes its API rather than its internals.
- **Trace the signal chain** from a 50 Hz IMU sample through windowing to a model decision, and
  say where each budget (latency, memory, sample rate) is spent.
- **Design constraint-first:** write requirements, interface specs and acceptance checks *before*
  code — the artifacts that make AI-generated code safe to use.

---

## Schedule (09:00–12:00) — lecture and discussion

| Time | Block | Topic | Reading |
| :--- | :--- | :--- | :--- |
| **09:00–09:20** | Warm-up | Course map: what Weeks 01–09 built | [Core 01](01-the-system-at-a-glance.md) |
| **09:20–09:50** | Block 1 | Layers and contracts — why boundaries exist | [Core 02](02-layers-and-contracts.md) |
| **09:50–10:20** | Block 2 | One sample, end to end — the latency budget | [Core 03](03-one-sample-end-to-end.md) |
| **10:20–10:30** | Break | | |
| **10:30–11:00** | Block 3 | ND01 deep-dive: device boundary + SDK as product | [Theory 01](theory/01-the-device-boundary.md) · [02](theory/02-the-sdk-as-a-product.md) |
| **11:00–11:30** | Block 4 | ND01 deep-dive: samples → decisions + constraints | [Theory 03](theory/03-samples-to-decisions.md) · [04](theory/04-designing-under-constraints.md) |
| **11:30–12:00** | Design exercise | Paper design: your tool, its layers, its contracts | [Mini-challenge](mini-challenge.md) + [Core 04](04-designing-systems-when-ai-writes-code.md) |

---

## How to use this week

1. Read the four shared chapters first — they are the spine every track shares.
2. Read the four ND01 chapters — they go deeper on the parts an embedded engineer owns.
3. Do the [self-check](checkpoint.md) before the session; the answers are collapsed under each question.
4. Bring a pencil to the [mini-challenge](mini-challenge.md): you will sketch a system on paper,
   and that sketch is the first artifact of the on-site workshop.

**Discussion prompt:** the AGENTS.md rule "never assert RTS" came from a measurement on real
hardware, not from code. What other rules in this course are like that — true, but underivable
from any generator?
