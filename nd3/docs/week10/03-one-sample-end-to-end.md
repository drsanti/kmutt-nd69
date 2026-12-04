# 03 — One sample, end to end

[Week 10 index](README.md) | [Previous: Layers and contracts](02-layers-and-contracts.md) | [Next: Designing systems when AI writes the code](04-designing-systems-when-ai-writes-code.md)

## Trace a single accelerometer reading

Everything in this course is one question: **how does a number in the physical world become a
decision on a screen?** Follow one sample of `az` from the ws28p's IMU to a live chart. The same
path carries every other signal — audio frames, touch events, model scores.

```
┌──────────────────────────────────────────────────────────────┐
│ physical tilt (the world)                                    │
└───────────────────────────────┬──────────────────────────────┘
                                │ sensed by
                                ▼
┌──────────────────────────────────────────────────────────────┐
│ QMI8658 IMU - digitizes to 16-bit counts per axis            │
└───────────────────────────────┬──────────────────────────────┘
                                │ I2C register read @ 50 Hz
                                ▼
┌──────────────────────────────────────────────────────────────┐
│ robotos-fw - scales to m/s^2, rad/s - packs frame            │
│ (header + payload + checksum)                                │
└───────────────────────────────┬──────────────────────────────┘
                                │ USB serial - protocol v3
                                ▼
┌──────────────────────────────────────────────────────────────┐
│ robotos-edge / robotos-board - reassembles frames,           │
│ seq gaps -> lost, yields ImuSample objects                   │
└───────────────────────────────┬──────────────────────────────┘
                                │ SDK stream - typed samples
                                ▼
┌──────────────────────────────────────────────────────────────┐
│ APPLICATION - window of samples, features/model,             │
│ draw / classify / log / send over WS                         │
└───────────────────────────────┬──────────────────────────────┘
                                │ display commands
                                ▼
┌──────────────────────────────────────────────────────────────┐
│ TOUCHSCREEN - display commands travel back down              │
│ the same path: app -> SDK -> frames -> pixels                │
└──────────────────────────────────────────────────────────────┘
```

## The budget along the way

Each hop costs something. Rough numbers for the IMU path:

| Hop | Cost | What to watch |
|---|---|---|
| Sensor → firmware | fixed 20 ms period (50 Hz) | jitter if the firmware task is busy |
| Firmware → USB | frame ~30 bytes, microseconds | lost samples if the host stops reading |
| USB → SDK | buffering + parse per frame | `sample.lost` counts seq gaps |
| SDK → app | a Python/TS object per sample | your loop must keep up with 50 Hz |
| App → model | a 100×6 window = 2 s of data | you decide *when* to infer, not the model |
| App → screen | dirty rectangles only | full-frame clears cause flicker |

Two ideas hide in this table:

- **Latency accumulates but jitter is worse.** A steady 30 ms pipeline feels instant; one 200 ms
  spike feels broken. Design for the worst hop, not the average.
- **Backpressure is real.** If your Python plotting loop runs slower than 50 Hz, samples pile up
  or drop. The SDK counts losses so you can *see* it — `ImuStream.lost` is a design tool, not
  just a diagnostic.

## The return path is a second system

Data does not only flow up. Touch events, threshold changes, "reset counter" commands and every
screen pixel travel **down** the same stack: application → SDK → frames → firmware → display.

A well-designed application treats the two directions symmetrically:

- Commands down are **requests**, not guarantees — the screen may be busy, the port may be gone.
- Telemetry up is a **stream** — you must handle gaps (`lost`), reordering (timestamps), and
  disconnects (reconnect or `--replay`).

When Week 09's bubble level felt laggy, the fix was not a faster sensor — it was sending fewer,
smaller draw commands. The bottleneck was at the *bottom* of the budget table, invisible unless
you had traced the whole path.

## Where the model sits in the flow

The model is **not a layer** — it is a function called *by* the application layer, fed by the SDK
stream:

```
┌──────────────────────────────────────────────────────────┐
│ ImuSample stream (from the SDK)                          │
└─────────────────────────────┬────────────────────────────┘
                              │ fills
                              ▼
┌──────────────────────────────────────────────────────────┐
│ window buffer - your application                         │
└─────────────────────────────┬────────────────────────────┘
                              │ fed to
                              ▼
┌──────────────────────────────────────────────────────────┐
│ model(window) -> scores                                  │
└─────────────────────────────┬────────────────────────────┘
                              │ produces
                              ▼
┌──────────────────────────────────────────────────────────┐
│ your logic - policy, threshold, FSM                      │
└─────────────────────────────┬────────────────────────────┘
                              │ drives
                              ▼
┌──────────────────────────────────────────────────────────┐
│ display / log / next action                              │
└──────────────────────────────────────────────────────────┘
```

This placement is deliberate. Putting inference inside the SDK would couple the vendor library
to one model; putting it in firmware couples the board to one model. Keeping it in *your*
application means you can swap models, thresholds and policies without touching anything below.

## Check yourself

1. A student reports "the graph stutters every few seconds". Using the budget table, name two
   hops that could cause it and one measurement that would distinguish them.
2. Why is `ImuStream.lost` part of the interface rather than a debug print inside the SDK?
3. A touch tap on the screen travels which direction through the stack, and what guarantees
   does it have?
