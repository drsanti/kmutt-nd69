# ND02 — Week 10: The System You Built — Architecture & Design Lecture

> **Lecture week — no lab.** Read the core foundations first, then the ND02 chapters. Come ready to discuss; the [mini-challenge](mini-challenge.md) is a paper exercise you will use at the on-site workshop.

![course](https://img.shields.io/badge/course-KMUTT%20ND69-1a2f5a?style=flat-square)
![track](https://img.shields.io/badge/track-ND02-1d4ed8?style=flat-square)
![week](https://img.shields.io/badge/week-10-334155?style=flat-square)
![lang](https://img.shields.io/badge/lang-EN-2563eb?style=flat-square)
![kind](https://img.shields.io/badge/kind-lecture-2e8b57?style=flat-square)

**Session:** Saturday 5 December 2026 · Online · 09:00–12:00  
**Topic:** *How the whole system works — device, wire protocol, SDK, services and UI as one designed system — and how to design systems when AI writes the code*  
**Track Focus for ND02:** **Backend & Frontend — service boundaries, API contracts, real-time state, and contract-first design**

Nine weeks of labs produced one system: a board, a firmware, a wire protocol, two SDKs, a model
pipeline, a FastAPI service and a React dashboard. This week steps back from any single lab and
looks at the **architecture** — why the system is split into services, what each contract
guarantees, and where state lives. It ends with the design discipline that matters when an AI
agent can generate the code: **the human owns the spec, the contracts and the verification.**

---

## Table of Contents

- Core foundations — read in this order:
  1. [The system at a glance](01-the-system-at-a-glance.md)
  2. [Layers and contracts](02-layers-and-contracts.md)
  3. [One sample, end to end](03-one-sample-end-to-end.md)
  4. [Designing systems when AI writes the code](04-designing-systems-when-ai-writes-code.md)
- ND02 chapters (`theory/`):
  1. [Services and their jobs](theory/01-services-and-their-jobs.md)
  2. [APIs and contracts](theory/02-apis-and-contracts.md)
  3. [Real-time on the screen](theory/03-real-time-on-the-screen.md)
  4. [Designing in the AI era](theory/04-designing-in-the-ai-era.md)
- [Self-Check](checkpoint.md) (with answers)
- [Mini Challenge — design a tool on paper](mini-challenge.md)
- Previous week: [Week 09](../week09/README.md) · Next week: [Week 11 — Working with AI Agents](../week11/README.md) · [Track Index](../README.md)

---

## Learning Outcomes

- **Draw the service map** — device, SDK, FastAPI `:8000`, React `:5173`, model service — and
  justify why each boundary exists.
- **Choose the right protocol** — REST for requests, WebSocket for streams — and write the
  contract (shapes, events, errors) before the code.
- **Trace state ownership** — where the source of truth lives for samples, decisions and UI
  state, and what happens when a link drops.
- **Budget the latency** across every hop from sensor to pixel, and know which hop you own.
- **Design contract-first** — spec, generated code, executable checks: the loop that makes
  AI-assisted development safe.

---

## Schedule (09:00–12:00) — lecture and discussion

| Time | Block | Topic | Reading |
| :--- | :--- | :--- | :--- |
| **09:00–09:20** | Warm-up | Course map: what Weeks 01–09 built | [Core 01](01-the-system-at-a-glance.md) |
| **09:20–09:50** | Block 1 | Layers and contracts — why boundaries exist | [Core 02](02-layers-and-contracts.md) |
| **09:50–10:20** | Block 2 | One sample, end to end — the latency budget | [Core 03](03-one-sample-end-to-end.md) |
| **10:20–10:30** | Break | | |
| **10:30–11:00** | Block 3 | ND02 deep-dive: services + APIs/contracts | [Theory 01](theory/01-services-and-their-jobs.md) · [02](theory/02-apis-and-contracts.md) |
| **11:00–11:30** | Block 4 | ND02 deep-dive: real-time UI + AI-era design | [Theory 03](theory/03-real-time-on-the-screen.md) · [04](theory/04-designing-in-the-ai-era.md) |
| **11:30–12:00** | Design exercise | Paper design: your tool, its services, its contracts | [Mini-challenge](mini-challenge.md) + [Core 04](04-designing-systems-when-ai-writes-code.md) |

---

## How to use this week

1. Read the four shared chapters first — they are the spine every track shares.
2. Read the four ND02 chapters — they go deeper on the parts an application developer owns.
3. Do the [self-check](checkpoint.md) before the session; the answers are collapsed under each question.
4. Bring a pencil to the [mini-challenge](mini-challenge.md): you will sketch a service map on
   paper, and that sketch is the first artifact of the on-site workshop.

**Discussion prompt:** Week 08's architecture put a Python model service *behind* a FastAPI
backend *behind* a React UI. Which of those three would you merge if you could keep only two —
and what contract would you have to strengthen to survive the merge?
