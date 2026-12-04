# Theory 03 — Real-time on the screen

[Week 10 index](../README.md) | Previous: [APIs and contracts](02-apis-and-contracts.md) | Next: [Designing in the AI era](04-designing-in-the-ai-era.md)

## The latency budget, hop by hop

A live dashboard feels instant or laggy based on a sum you rarely see. For an IMU sample on the
ND02 stack:

```
┌────────────────────────────────────────────────────────┐
│ sensor - IMU sampled at 50 Hz                          │
└────────────────────────────┬───────────────────────────┘
                             │ ~20 ms period
                             ▼
┌────────────────────────────────────────────────────────┐
│ firmware - frame + checksum + seq                      │
└────────────────────────────┬───────────────────────────┘
                             │ ~1 ms
                             ▼
┌────────────────────────────────────────────────────────┐
│ USB serial - DTR/RTS line states                       │
└────────────────────────────┬───────────────────────────┘
                             │ ~2 ms
                             ▼
┌────────────────────────────────────────────────────────┐
│ SDK - typed sample object                              │
└────────────────────────────┬───────────────────────────┘
                             │ you own: batch rate
                             ▼
┌────────────────────────────────────────────────────────┐
│ FastAPI - batch/window, JSON fan-out                   │
└────────────────────────────┬───────────────────────────┘
                             │ you own: event rate
                             ▼
┌────────────────────────────────────────────────────────┐
│ WebSocket - events to browser                          │
└────────────────────────────┬───────────────────────────┘
                             │ you own: render throttle
                             ▼
┌────────────────────────────────────────────────────────┐
│ React - render to pixel (16 ms frame)                  │
└────────────────────────────────────────────────────────┘
```

You own the `?` hops — and they are where design decisions live:

- **SDK → backend:** buffer samples into windows, or forward every sample? (50 Hz × JSON is
  heavy; batching is usually right.)
- **Backend → browser:** send raw samples or derived features? Sending "gesture: shake (0.93)"
  at 2 Hz is cheaper than 6-axis streams at 50 Hz — *if the UI only needs decisions*.
- **Browser → pixel:** React re-renders on state change; a 50 Hz state update will saturate it.
  Throttle to what the eye can see (~10–15 fps for charts).

## State: one writer, many readers

The recurring question in real-time UIs: **who owns the truth?**

```
device truth (sensors, wire)   ->  SDK stream      (samples, lost)
session truth (threshold,mode) ->  FastAPI session (config, decisions)
view truth (what's on screen)  ->  React state     (cached, derived)
        |
        v
   all three -> backend merges -> WebSocket events -> UI re-renders
```

Rules that prevent the classic bugs:

- **The browser never invents data.** If the WS drops, the UI shows "disconnected/stale" — it
  does not keep animating the last value as if live.
- **Config flows down, telemetry flows up.** Threshold changes travel client → backend → (maybe)
  device; samples travel device → SDK → backend → client. Never mix directions on one channel
  without sequence numbers.
- **Reconnect is a designed state.** On WS drop: show stale indicator, retry with backoff, resume
  or resync — decide which, and write it in the spec.

## The 50 Hz trap

The single most common real-time mistake: treating a sensor stream as a UI update rate. The eye
cannot read 50 updates/second; the wire cannot comfortably carry 50 JSON messages/second to a
browser; React cannot re-render that fast. The correct pattern is **decimate at the right
layer**:

```
50 Hz samples -> window/aggregate (your backend) -> 5-10 Hz events -> UI
   note: decisions need windows anyway (2 s model input)
```

Send *meaning* downstream (features, decisions, rates), not *samples* — unless the user
explicitly needs raw data, in which case say so in the spec and budget for it.

## Week 09's lesson, generalized

The flicker fix — draw only what changed — is the UI version of the same principle: **move the
smallest amount of data that carries the meaning.** On the device it was dirty rectangles; on
the web it is derived state and event rates; in the API it is batched windows vs per-sample
messages. One idea, three layers.

## Check yourself

1. Your dashboard feels laggy but `check-imu` reports 0 lost. Which hops are still suspects?
2. Why should the browser show "stale" instead of freezing the last value when the WS drops?
3. A teammate proposes sending all 6 IMU axes at 50 Hz to the browser "so the UI can do anything".
   What is the design response?
