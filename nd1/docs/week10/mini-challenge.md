# Week 10 Mini Challenge — Design a tool on paper

![track](https://img.shields.io/badge/track-ND01-0e7490?style=flat-square)
![week](https://img.shields.io/badge/week-10-334155?style=flat-square)
![kind](https://img.shields.io/badge/kind-challenge-2e8b57?style=flat-square)

[Week 10 index](README.md)

> **Paper exercise — no code.** This is the first artifact of the on-site workshop: a system you
> will build next week. Sketch it; do not implement it.

## The task

Design **one PC-side tool** built on `robotos_edge` — a CLI program a student could install and
run. Pick one scenario (or invent your own):

- **gesture-counter** — counts confident gesture detections, shows a live tally on the ws28p
  screen, logs events to CSV
- **signal-recorder** — records IMU/audio to files with metadata, replays them later
- **board-doctor** — diagnoses a board: firmware version, IMU health (`lost` over 60 s), screen
  test pattern, mic level
- **model-probe** — loads a `.tflite`, feeds it live/replay windows, shows scores and latency

## What your spec must contain

1. **One-paragraph requirement** — what it does, for whom, in what environment (board required?
   `--replay`? offline?).
2. **Layer placement** — which SDK APIs it uses; confirm it never touches serial bytes directly.
3. **The contracts it relies on** — sample fields, model input shape, screen command budget.
4. **Budgets** — sample-rate keeping-up, draw commands per update, response time.
5. **Failure behaviors** — disconnect mid-run, `lost > 0`, missing model/board, empty replay.
6. **Acceptance checks** — 3–5 measurable "it works" statements (e.g. "0 lost over 60 s of replay",
   "screen updates ≥ 8 fps").
7. **Out of scope** — one thing it deliberately does *not* do.

## Constraints to respect

- Python 3.11, `robotos_edge` wheel from `dist/` — no other native deps.
- Must run with `--replay` and no board attached.
- Screen updates via the SDK only; respect the drawing budget.
- Pin the SDK version in `requirements.txt`.

## Share it

Pair up and trade specs: read your partner's and try to break it — find one input, one failure
mode or one ambiguous contract they did not cover. The goal is a spec an AI agent (or a
teammate) could implement *without asking questions*.
