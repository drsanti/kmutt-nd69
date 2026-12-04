# Week 10 Mini Challenge — Design a cell tool on paper

![track](https://img.shields.io/badge/track-ND03-6d28d9?style=flat-square)
![week](https://img.shields.io/badge/week-10-334155?style=flat-square)
![kind](https://img.shields.io/badge/kind-challenge-2e8b57?style=flat-square)

[Week 10 index](README.md)

> **Paper exercise — no code.** This is the first artifact of the on-site workshop: a system you
> will build next week. Sketch it; do not implement it.

## The task

Design **one automation tool** on the ND03 stack — a program that observes (and simulates
acting on) a factory cell via the ws28p/es3c28p. Pick one scenario (or invent your own):

- **cell-logger** — FSM-driven cell that logs every transition + IMU window to CSV, replayable
- **twin-monitor** — live digital twin of a *different* machine layout, driven by live or
  replayed telemetry, with a trend chart of tilt/vibration
- **gesture-cell** — extend the Week 09 cell: new states/transitions triggered by a *different*
  gesture model, with guards you design
- **safety-drill** — a trainer that randomly injects faults (stale data, e-stop, model dropout)
  and scores whether the FSM reaches SAFE correctly

## What your spec must contain

1. **One-paragraph requirement** — what it does, for whom, simulated or live hardware.
2. **The control loop** — label MEASURE / ESTIMATE / DECIDE / ACT and the period of each stage.
3. **The state machine** — draw it: every state, every transition, every guard. Illegal states
   must be unrepresentable.
4. **The safety section** — e-stop reachability, independence, recovery; stale-data policy;
   behavior when the model is absent.
5. **The contracts** — SDK APIs used, model input shape, display/draw budget, telemetry fields.
6. **Budgets** — draw commands per update, sample-rate keeping-up, decision latency.
7. **Failure behaviors** — port loss, `lost > 0`, model missing, replay — each with a named
   resulting state.
8. **Acceptance checks** — 3–5 measurable statements, including one determinism check
   (replay ×2 → identical trace) and one safety drill.
9. **Out of scope** — one thing it deliberately does *not* do (e.g. real actuators).

## Constraints to respect

- Python 3.11 + `robotos_edge` wheel; FSM/policy in *your* layer — never inside the SDK.
- Model output is advisory input to the FSM, never a direct actuator command.
- Must run with `--replay` and no board; screen updates via SDK within draw budget.
- Pin `robotos_edge==<version>`; log every transition with timestamp.

## Share it

Pair up and trade specs: read your partner's state machine and try to break it — find one
transition with a missing guard, one state with no path to SAFE, or one fault they didn't
name. The goal is a spec an AI agent (or a teammate) could implement *without asking questions*.
