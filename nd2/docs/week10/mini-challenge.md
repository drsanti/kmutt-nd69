# Week 10 Mini Challenge — Design a service on paper

![track](https://img.shields.io/badge/track-ND02-1d4ed8?style=flat-square)
![week](https://img.shields.io/badge/week-10-334155?style=flat-square)
![kind](https://img.shields.io/badge/kind-challenge-2e8b57?style=flat-square)

[Week 10 index](README.md)

> **Paper exercise — no code.** This is the first artifact of the on-site workshop: a system you
> will build next week. Sketch it; do not implement it.

## The task

Design **one web tool** for the ND02 stack — a backend + UI pair a student could run locally.
Pick one scenario (or invent your own):

- **gesture-live** — browser dashboard: live gesture feed + confidence gauge + threshold slider
  (extends Week 08/09 services)
- **recorder-playback** — record IMU/session to file via UI, replay it through the same pipeline
- **model-switcher** — UI to select among several `.tflite` models and compare their decisions
  side by side on the same input
- **alert-console** — rule engine: "notify when shake confidence > 0.9 for 3 s" with an event log

## What your spec must contain

1. **One-paragraph requirement** — what it does, for whom, what hardware it needs (board?
   `--replay`? none?).
2. **Service map** — which services exist (FastAPI? model service? static UI?), which ports,
   which protocol on each link (REST vs WS).
3. **The contracts** — for each boundary: endpoint/event names, JSON shapes, units, timestamp
   conventions, error responses.
4. **State ownership** — one writer per piece of state; name the source of truth for samples,
   decisions and UI config.
5. **Latency budget** — which hop you own, target update rate to the UI, what you decimate and
   where.
6. **Failure behaviors** — device unplug, WS drop, model missing, bad input — each with a named
   event/response.
7. **Acceptance checks** — 3–5 measurable "it works" statements, including at least one failure
   case.
8. **Out of scope** — one thing it deliberately does *not* do.

## Constraints to respect

- Node 22+ / `tsx` for TS tools; FastAPI for Python services; ports must not collide with
  `:8000` / `:5173` defaults used by Week 08 labs.
- Consume `robotos_edge` / `robotos-board` APIs — never parse wire bytes or serial lines.
- UI must show stale/disconnected honestly; no frozen last-values.
- Pin dependency versions (`package.json`, `requirements.txt`).

## Share it

Pair up and trade specs: read your partner's service map and try to break it — find one event,
one field or one failure mode they did not cover. The goal is a spec an AI agent (or a
teammate) could implement *without asking questions*.
