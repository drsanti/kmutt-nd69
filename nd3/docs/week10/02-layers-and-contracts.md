# 02 — Layers and contracts

[Week 10 index](README.md) | [Previous: The system at a glance](01-the-system-at-a-glance.md) | [Next: One sample, end to end](03-one-sample-end-to-end.md)

## A layer is a promise

A layer is not just "code that does a thing". It is a **contract**: what goes in, what comes out,
what is guaranteed, and what the layer refuses to know. The system works because each contract is
small enough to hold in your head and strong enough to build on.

```
┌──────────────────────────────────────────────────────────┐
│ YOUR APPLICATION                                         │
│ knows: gestures, dashboards, user intent                 │
│ does NOT know: serial bytes, frame format                │
└─────────────────────────────┬────────────────────────────┘
                              │ SDK API calls
                              ▼
┌──────────────────────────────────────────────────────────┐
│ SDK LAYER                                                │
│ knows: framing, checksums, reconnects                    │
│ does NOT know: what a gesture means                      │
└─────────────────────────────┬────────────────────────────┘
                              │ binary frames - protocol v3
                              ▼
┌──────────────────────────────────────────────────────────┐
│ DEVICE / FIRMWARE                                        │
│ knows: sampling, physics, pixels                         │
│ does NOT know: Python, React, or models                  │
└──────────────────────────────────────────────────────────┘
```

## The contracts you already use

| Contract | Between | Guarantees | Breaks when |
|---|---|---|---|
| Wire protocol v3 | firmware ↔ SDK | frame sync, seq numbers, payload types | someone hand-edits bytes |
| SDK API | SDK ↔ application | typed samples, `lost` counts, auto-reconnect | you bypass it with `serial.Serial()` |
| Model contract | pipeline ↔ model | input shape 100×6, units, sample rate | you feed 48 kHz audio to a 16 kHz model |
| HTTP/WS API | service ↔ UI | JSON shapes, event names | you change a field without versioning |
| Screen protocol | SDK ↔ display | pages, RGB565, dirty rectangles | you clear-then-redraw every frame |

Notice the last column of each row: **every contract breaks the same way — when code reaches
around it.** The interesting engineering was already done inside the SDK; your job is to respect
the boundary.

## Why boundaries pay for themselves

1. **Change isolation.** When the wire protocol went to v3, only the SDK and firmware changed.
   Every lab script kept working — because they never saw the bytes.
2. **Testability.** `--replay` works because the SDK presents *samples*, not a serial port. Swap
   the transport, keep the semantics.
3. **Parallel work.** ND02's React UI and ND03's Python FSM never talk to each other directly;
   both trust the same SDK contract. That is why three tracks could build different applications
   on one platform.
4. **AI leverage.** This is the theme of Chapter 4: an AI coding agent is excellent *inside* a
   layer (write a function, a parser, a component) and dangerous *across* layers (it will happily
   invent a field name that exists on neither side). Contracts are the fences that keep
   generated code honest.

## Interface vs implementation

A useful habit: for every module you touch, say out loud "the interface is ___, the
implementation is ___".

- `ImuStream` interface: `for sample in stream`, `.lost`, `.close()`. Implementation: serial
  framing, buffering, reconnect — invisible to you.
- FastAPI `/api/v1/model/info` interface: JSON with model name and classes. Implementation:
  loading the `.tflite`, reading metadata — invisible to the UI.

When an interface is **leaking** (you need implementation details to use it), that is a design
smell — either the contract is too small, or you are using the wrong layer.

## The two directions of a contract

Every contract has a producer and a consumer. Good design asks both questions:

- **Producer:** what does it guarantee, and what does it explicitly *not* guarantee? (The IMU
  stream guarantees timestamps and counts losses; it does not guarantee no jitter.)
- **Consumer:** what does it assume? (Your chart assumes samples arrive ~50 Hz; it should degrade
  gracefully when `lost > 0`.)

Most integration bugs are a consumer assuming something the producer never promised — or a
producer silently changing a promise. Write the promises down; that is what an interface spec is.

## Check yourself

1. A teammate suggests parsing IMU bytes directly in a lab script "to save a dependency". Which
   contract does that break, and what do you lose?
2. `robotos-edge` ships as a compiled wheel, not source. Which layer's contract does that
   protect?
3. Name one thing the model contract guarantees and one thing it does not.
