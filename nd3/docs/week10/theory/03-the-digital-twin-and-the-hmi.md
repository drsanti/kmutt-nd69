# Theory 03 — The digital twin and the HMI

[Week 10 index](../README.md) | Previous: [Determinism, state machines and safety](02-determinism-state-machines-safety.md) | Next: [Designing robotic tools](04-designing-robotic-tools.md)

## The twin is a model, not a metaphor

A digital twin sounds futuristic; in Week 09 it was concrete: a 320×240 drawing of a factory
cell whose conveyor speed, arm angle and stack light all reflect the *same state* the FSM
controls. That is the definition:

> **A digital twin is a second model of the system — a visual/behavioral one — driven by the
> same state and telemetry as the first.**

```
┌──────────────────────────────────────────────────────────────────────┐
│ FSM STATE - one object both views read                               │
│ RUN/PICK/CARRY/RETURN - arm angles - conveyor v - part x             │
└─────────────────────┬─────────────────────────────────────┬──────────┘
                      │ reads                               │ reads
                      │                                     │
                      ▼                                     ▼
        ┌────────────────────────────┐        ┌────────────────────────────┐
        │ MACHINE behavior           │        │ TWIN - the screen          │
        │ conveyor, arm, stack light │        │ same state -> drawing      │
        └────────────────────────────┘        └────────────────────────────┘
```

The crucial property: **there is one state, two views.** The FSM does not "tell" the screen what
to draw; both the machine-behavior and the drawing *read* the same state. They cannot disagree,
because they are the same data.

## Why this architecture matters

- **Single source of truth.** If the display kept its own copy of "arm angle", it would drift
  from the controller within minutes. Shared state makes drift impossible by construction.
- **The twin is cheap to verify.** You can check "does the drawing match the state?" with a
  screenshot; you cannot easily check "does the real arm match" without the real arm.
- **It scales to SCADA.** A real HMI/SCADA/mimic panel is exactly this pattern at larger scale:
  tags (state) → graphics (symbols) → operator. Week 09's cell is a miniature of that industry
  pattern — which is why the concepts transfer.

## The animation loop is a control problem

Drawing at 50 Hz is not required — the *state* changes at FSM rate, and the display just needs
to keep up without flicker:

```text
state changes (event-driven)          display refresh (frame-driven)
──────────────────────────            ──────────────────────────────
FSM: RUN → PICK                       every frame:
arm target: (x,y)                       dt = now - last_frame
conveyor: v = 30 px/s                   pos += v * dt        ← dt, not frames
                                        redraw only dirty rects
```

Two ideas from Week 09 generalize to every HMI:

1. **`dt`-based motion.** Move things at px/s, not px/frame — the animation speed is then
   independent of the machine's frame rate, just as a conveyor's speed is independent of how
   often you look at it.
2. **Dirty rectangles.** Redraw only what changed. At 320×240 RGB565 a full frame is 150 KB;
   a stack-light color change is a few hundred bytes. The budget is why real HMIs use
   "only update changed tags" — same principle, bigger screen.

## Kinematics: the twin computes what the machine would

Week 09's robot arm used forward kinematics (joint angles → gripper position) to *draw* the arm,
and inverse kinematics (tap point → joint angles) to *aim* it. In a twin, kinematics is the
bridge between abstract state (angles) and visual truth (where the gripper appears). The same
math runs whether the arm is real or drawn — which is exactly why a twin is a faithful model:
it computes the same consequences.

## Where AI fits — and where it must not

- **AI may propose the picture.** Generating drawing code, layout helpers, color schemes — fine.
- **AI may not own the state.** If generated code keeps its own "what state are we in" copy, the
  twin and the controller will diverge — the worst kind of bug, because the screen *looks*
  authoritative.
- **The twin must show uncertainty.** If telemetry is stale (`lost` rising, WS dropped), the
  twin should indicate it — a twin that looks alive while blind is worse than no twin.

## Check yourself

1. Why is "one state object, two views" better than "controller sends draw commands"?
2. A conveyor moves at 30 px/s. Why is `pos += v*dt` correct but `pos += 2` per frame wrong?
3. Your teammate generates an HMI that stores its own copy of the FSM state "for convenience".
   What failure does that invite?
