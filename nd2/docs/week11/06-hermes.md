# 06 — Hermes: the test/automation harness

[Week 11 index](README.md) | [Previous: Prompt craft](05-prompt-craft.md)

## What Hermes is

**Hermes is a test and automation harness** — the layer that *verifies* what agents (and humans)
produce, automatically and repeatably. If AGENTS.md tells the agent the rules and skills tell
it the procedures, Hermes is the referee: it runs the checks and reports pass/fail with
evidence.

The name is fictional for this course; the pattern is real — every serious agentic workflow
ends at the same place: *something must run the acceptance checks so that "the agent said it
works" is never enough.*

## Why a harness, not "just run the tests"

Manual verification does not scale to agent speed. An agent can produce a diff in minutes;
a human re-checking every claim is the bottleneck. A harness closes the loop:

```text
   spec / prompt (acceptance checks)
          |
          v
   agent produces change
          |
          v
   HARNESS runs the checks automatically
          |
    +-----+------+
    |            |
    v            v
  PASS         FAIL + evidence
    |            |
    v            v
  merge/      report back ->
  ship         agent fixes -> re-run
```

The harness is what makes Chapter 5's "report which check proves it" *enforceable* rather than
honest-sounding. Claims become measurements.

## Anatomy of a harness

A minimal Hermes-style harness has four parts:

| Part | Job | Example |
|---|---|---|
| **Trigger** | when to run | on commit, on PR, on demand (`hermes run`) |
| **Checks** | what to verify | lint, typecheck, unit tests, contract tests, replay determinism |
| **Evidence** | proof of result | logs, screenshots, measurement numbers, exit codes |
| **Gates** | what blocks vs warns | `cargo check` fails = block; flaky hardware test = warn |

The checks come straight from your Week 10 spec: every acceptance check you wrote ("0 lost over
60 s", "replay ×2 identical", "e-stop halts within 1 frame") becomes a harness check. This is
why Week 10 spent a whole week on specs — **a spec written as measurable checks is a harness
configuration waiting to happen.**

## Levels of verification

Not all checks are equal. A good harness is layered, cheap-first:

```text
Level 0  static        lint, typecheck, format        (seconds, always run)
Level 1  unit          pytest, tsc tests              (seconds–minutes)
Level 2  contract      API shapes, wire protocol,     (minutes)
                       replay determinism
Level 3  integration   services together, UI build    (minutes)
Level 4  hardware      real board, real timing,       (needs the device —
                       real e-stop drill                human-gated)
```

Levels 0–3 can run unattended on every change. Level 4 needs physical hardware and human
supervision — the harness *requests* it, it does not fake it. This mirrors the course's own
rule: hardware claims require measured evidence on real boards.

```text
        ┌─────────────────┐
        │ L4  HUMAN GATE  │  real hardware - operator present
        ├─────────────────┤
        │ L3  integration │  boot - replay full session
        ├─────────────────┤
        │ L2  contract    │  schema - fixtures - API diff
        ├─────────────────┤
        │ L1  unit        │  pytest - vitest
        ├─────────────────┤
        │ L0  static      │  lint - compile - parse
        └─────────────────┘
```

## What the harness reports

A good report answers three questions per check: **what ran, what the result was, and the
evidence**. Not "tests passed" but:

```text
check: replay-determinism
cmd:   python robot_fsm.py --replay samples/cell_a.csv --seed 7 (x2)
result: PASS - state traces identical (214 transitions)
evidence: trace_a.csv sha256=9f2c..., trace_b.csv sha256=9f2c...
```

Evidence is the point. A harness that reports "OK" without artifacts teaches the same bad
habit as an agent that says "done" without showing work.

## Human gates stay human

The harness automates *verification*, not *judgment*. Some decisions remain gated to humans:

- merging to `main` (the repo students clone)
- flashing firmware to a board
- anything destructive or public
- accepting a *warning*-level result (e.g., a flaky timing test)

The harness's job is to make the human's gate decision **informed**: it hands you evidence,
you decide. Week 10's "gates" section and this chapter are the same idea at different altitudes.

## Hermes in the case studies

Each track's `case-study/` includes a `harness/` folder — a fictional Hermes configuration
with checks appropriate to that track's domain (CLI determinism for ND1, API contracts for
ND2, FSM safety drills for ND3). Read it as the executable form of that track's Week 10 spec.

## Check yourself

1. Why is "the agent said it works" not a verification result — and what does the harness add?
2. Which Week 10 artifact becomes harness *checks* — and which becomes harness *gates*?
3. A hardware timing test can only run with a physical board. Should the harness auto-run it on
   every commit? Why or why not?
