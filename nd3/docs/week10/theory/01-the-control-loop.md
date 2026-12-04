# Theory 01 — The control loop

[Week 10 index](../README.md) | [Core foundations](../README.md) | Next: [Determinism, state machines and safety](02-determinism-state-machines-safety.md)

## Robotics is a loop, not a script

Every automated system — a conveyor, a robot arm, a digital twin — is the same four-step loop
running forever:

```
┌──────────────────────────────┐            ┌──────────────────────────────┐
│ MEASURE                      │───────────►│ ESTIMATE                     │
│ IMU @ 50 Hz via SDK          │            │ window -> model scores       │
└──────────────────────────────┘            └───────────────┬──────────────┘
                ▲                                           │
                │ the world changes; measure again          │
                │                                           ▼
┌───────────────┴──────────────┐            ┌──────────────────────────────┐
│ ACT                          │◄───────────│ DECIDE                       │
│ draw / log / actuator msg    │            │ FSM + guards + e-stop        │
└──────────────────────────────┘            └──────────────────────────────┘
```

Map the course onto it:

| Step | ND03 realization | Contract it relies on |
|---|---|---|
| Measure | QMI8658 IMU @ 50 Hz via `robotos_edge` | samples, timestamps, `lost` count |
| Estimate | window of 100×6 → model scores | model input shape, units, rate |
| Decide | FSM: RUN → PICK → CARRY → RETURN | guards, thresholds, YOUR policy |
| Act | draw on screen / print actuator msg / tilt conveyor | display commands, drawing budget |

The loop's period is your design variable: 50 Hz sensing, ~2 s model window, display updates at
whatever rate the drawing budget allows. A good design names the period of *each* stage — they
do not have to match.

## Where "AI" sits in the loop

The learned model is **one estimator inside the loop**, not the loop itself:

```
┌────────────────────────────────────────────────────────────────┐
│ model output - "shake, 0.93" - a statistical opinion           │
└────────────────────────────────┬───────────────────────────────┘
                                 │ proposes
                                 ▼
┌────────────────────────────────────────────────────────────────┐
│ candidate event                                                │
└────────────────────────────────┬───────────────────────────────┘
                                 │ filtered by
                                 ▼
┌────────────────────────────────────────────────────────────────┐
│ FSM guards - state? relevant? interlocks? overrides?           │
└────────────────────────────────┬───────────────────────────────┘
                                 │ decides
                                 ▼
┌────────────────────────────────────────────────────────────────┐
│ transition or ignore - deterministic                           │
└────────────────────────────────────────────────────────────────┘
```

This placement is the single most important architectural decision in automation:

- **The model proposes.** It says "this window looks like `shake` with 0.93 confidence" — a
  statistical opinion.
- **The FSM disposes.** It decides whether `shake` matters *right now*: am I in RUN? Is the
  gripper clear? Has the operator hit e-stop? Same state + same input = same transition,
  every time.

If you let the model's output drive motion directly, you have built a system whose behavior is
only as predictable as the training data. If the FSM treats the model as one sensor among
several, you get learned perception *inside* deterministic safety.

## Timing is part of the loop contract

Automation loops fail on time, not just on logic:

- **Deadline:** a conveyor decision that arrives 500 ms late is a different machine.
- **Jitter:** a steady 30 ms loop is controllable; a 5 ms/500 ms alternating loop is not.
- **Staleness:** acting on a 2 s-old window is fine for "gesture happened"; it is dangerous for
  "obstacle is there NOW". Your spec must say which decisions may be slow and which may not.

The IMU's `lost` counter is your loop's health metric: rising `lost` means the MEASURE stage
is starving, and every downstream stage is deciding on incomplete data. Observability —
*seeing* loop health — is a first-class design requirement, not a debug extra.

## Check yourself

1. Label MEASURE / ESTIMATE / DECIDE / ACT on the Week 09 digital-twin cell.
2. Why is the FSM "deterministic" while the model is not — and why does that matter for safety?
3. A decision needs data no older than 100 ms. Which stage's period makes that impossible with
   a 2 s model window — and what is the design response?
