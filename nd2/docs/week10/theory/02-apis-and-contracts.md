# Theory 02 — APIs and contracts

[Week 10 index](../README.md) | Previous: [Services and their jobs](01-services-and-their-jobs.md) | Next: [Real-time on the screen](03-real-time-on-the-screen.md)

## Every boundary speaks a protocol

Between services there are only a few ways to talk, and choosing the right one *is* the design:

| Mechanism | Shape | Use when | ND02 example |
|---|---|---|---|
| Function call | in-process | inside one service | SDK internals |
| REST | request → response | commands, queries, one-shot data | `GET /api/v1/model/info` |
| WebSocket | persistent, bidirectional events | live streams both ways | IMU samples → UI, threshold → backend |
| Serial frames | binary, hardware-paced | device boundary only | protocol v3 |
| Files | batch, durable | datasets, models, logs | `.tflite`, CSV recordings |

The most common design error is using the wrong mechanism: polling REST for 50 Hz samples
(wasteful, laggy), or WebSockets for "what is the model name" (overkill). REST answers
questions; WebSocket carries streams.

## Write the contract before the code

An API contract has four parts, and all four must be written down:

```text
ENDPOINT / EVENT          METHOD / DIRECTION
────────────────────────────────────────────────────────
GET  /api/v1/model/info   → { name, classes[], version }
WS   /ws/imu              → server pushes ImuSample JSON
POST /api/v1/threshold    ← { value }  (client → server)
```

For each, specify: **shape** (fields, types, units), **semantics** (what `confidence: 0.0`
means — "sure it's none" or "no opinion"?), **errors** (404 vs 422 vs disconnect), and
**versioning** (what happens when you add a field — additive is safe, renaming is not).

The model contract from Week 08 is the same idea one layer down: the model does not accept
"audio"; it accepts *exactly* a log-mel window of a stated shape, rate and normalization. APIs
are model contracts for services.

## JSON is a contract, not a suggestion

```json
{ "ax": 0.12, "ay": -0.03, "az": 9.78, "gx": 0.01, "gy": 0.02, "gz": 0.0,
  "t_us": 1733123456789, "seq": 1042 }
```

Every field name, unit and timestamp convention is a promise. `t_us` in microseconds vs `t` in
milliseconds is a contract detail that causes silent 1000× bugs. Units belong *in the spec*
(ax in m/s², not "acceleration"), because the consumer cannot guess them.

## Errors are part of the contract

A good API spec lists failure modes as carefully as success:

- Device unplugged → stream ends with a reason, UI shows "reconnecting", not a frozen number.
- Model file missing → `/api/v1/model/info` returns 503 with `{"error": "model_not_loaded"}`,
  not a stack trace.
- Bad threshold value → 422 with the allowed range, not silent clamping (or clamping *documented*).

Week 09's lesson applies doubly here: a dashboard that shows `0.0` confidence when the model is
actually absent is *lying by omission*. Honest errors are a contract feature.

## Versioning without pain

Rules that keep contracts stable:

1. **Additive changes are free** — new optional fields, new event types.
2. **Breaking changes get a version** — `/api/v2/` or a `v` field; old and new coexist briefly.
3. **Deprecate loudly** — announce, keep working one release, then remove.
4. **Never rename silently** — `class` → `label` breaks every consumer at once.

In a three-track course this is literal: ND02's UI, ND03's scripts and ND01's tools all consume
variants of the same platform contracts. A rename in the SDK is a breaking change for all of
them — which is why the SDK versions as a product.

## Check yourself

1. Why is WebSocket wrong for `GET /model/info` and REST wrong for 50 Hz IMU streaming?
2. A JSON field `t` arrives — what must the contract specify for the consumer to use it safely?
3. Your teammate wants to rename `confidence` to `score` in the WS event "for clarity". What is
   the correct process?
