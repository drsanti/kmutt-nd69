# Theory 01 — Services and their jobs

[Week 10 index](../README.md) | [Core foundations](../README.md) | Next: [APIs and contracts](02-apis-and-contracts.md)

## Why the system is not one program

It would be *possible* to write a single script that opens the serial port, runs the model and
serves a web page. It would also be a bad system. The ND02 labs are split into services because
each service has a **different job, a different lifecycle and a different failure mode**:

```
┌────────────────────────────────────────────────────────────────┐
│ BROWSER - React UI :5173                                       │
│ REST requests + WebSocket events                               │
└────────────────────────────────┬───────────────────────────────┘
                                 │ REST + WS
                                 ▼
┌────────────────────────────────────────────────────────────────┐
│ BACKEND - FastAPI :8000                                        │
│ API surface, session state, fan-out                            │
│ also calls MODEL SERVICE (HTTP/WS)                             │
└────────────────────────────────┬───────────────────────────────┘
                                 │ owns board link via SDK
                                 ▼
┌────────────────────────────────────────────────────────────────┐
│ SDK - robotos-board (TS) / robotos_edge (Python)               │
│ wire protocol, reconnect, typed data                           │
└────────────────────────────────┬───────────────────────────────┘
                                 │ serial frames - protocol v3
                                 ▼
┌────────────────────────────────────────────────────────────────┐
│ DEVICE - ESP32-S3 running robotos-fw                           │
└────────────────────────────────────────────────────────────────┘
```

## The case for each boundary

| Boundary | Why it exists | What it buys |
|---|---|---|
| Browser ↔ FastAPI | UI is a separate deployable, replaceable client | swap React for anything; API stays |
| FastAPI ↔ model service | model is a versioned dependency with its own lifecycle | retrain/redeploy model without touching API |
| Backend ↔ SDK | wire protocol is not an API | protocol v3 changed; backend didn't |
| SDK ↔ device | physical reality: resets, loss, timing | all the serial pain lives in one tested place |

Each boundary is a **fault line you chose on purpose**. Systems fail at boundaries; good design
puts the boundaries where failure is cheapest to contain.

## Ports are part of the contract

`:8000` for the API, `:5173` for Vite dev, auto-detected `/dev/cu.usbmodem*` vs `COM*` — these
are interface details students bump into immediately (`EADDRINUSE`, "which port?"). A service
map that names ports, protocols and startup order is a design document, not trivia.

## One writer per piece of state

A subtle but crucial rule: **each piece of state has exactly one owner.**

- The *device* owns the sensors — the truth about the physical world.
- The *SDK* owns the wire — the truth about bytes, gaps and reconnects.
- The *backend* owns the session — which client is watching, what the current threshold is.
- The *model service* owns inference — scores for a given window, nothing else.
- The *browser* owns presentation — it may cache, but it must not invent sensor values.

When two services both "track" the current gesture, they will eventually disagree. The fix is
never synchronization — it is deciding which one is the source of truth and letting the other
be a *view* of it.

## Check yourself

1. Why is the model a separate service rather than a function inside FastAPI?
2. Which service owns "the board is connected" — the browser, FastAPI, or the SDK?
3. A teammate proposes merging the React UI into the FastAPI process "to simplify". What
   contract or deployment property would that break?
