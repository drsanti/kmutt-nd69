# Theory 04 — Designing in the AI era

[Week 10 index](../README.md) | Previous: [Real-time on the screen](03-real-time-on-the-screen.md) | [Core 04 — the general version](../04-designing-systems-when-ai-writes-code.md)

The shared chapter covered the philosophy; this one is the ND02 working version — how
contract-first design plays out for a service-oriented stack.

## The ND02 design loop, concretely

```text
┌────────────────┐            ┌──────────────────┐            ┌─────────────────┐            ┌────────────────┐
│ YOUR SPEC      │            │ AGENT            │            │ CONTRACT TESTS  │            │ HUMAN REVIEW   │
│ requirements + │──prompt──> │ generates code   │──verify──> │ schema + replay │──approve─> │ diffs + gates  │
│ contracts      │            │ inside contracts │            │ + snapshots     │            │ merge decision │
└────────────────┘            └──────────────────┘            └─────────────────┘            └────────────────┘



```

```text
1. CONTRACT    Write the API spec: endpoints, WS events, JSON shapes,
               units, errors, versioning. (Half a page.)
2. GENERATE     AI writes the FastAPI routes / React components /
               WS handlers — inside the contract.
3. VERIFY       Run the acceptance checks: curl the endpoint, open
               the WS, feed replay data, break the device on purpose.
4. RECORD       ADR for non-obvious choices (why WS not SSE, why
               batch at 10 Hz, why the model is a separate service).
5. REPEAT       Per service boundary — never let generated code
               invent a field on either side.
```

## Where generated code dies in a service stack

Service architectures fail at seams, and seams are exactly what a generator cannot see:

- **Phantom fields.** UI expects `data.gesture.confidence`; backend sends `score`. Both look
  reasonable alone; together they are a silent `undefined`. The contract spec prevents it —
  or a contract test catches it.
- **Happy-path streams.** Generated WS code forwards samples but never emits a "disconnected"
  event, so the UI freezes on the last frame. Your spec must name the failure events.
- **Unit drift.** `t_us` vs `t_ms`, radians vs degrees, normalized vs raw — the model contract
  says one thing, the UI displays another. Units go in the spec, in the field names, everywhere.
- **State duplication.** Generated code "helpfully" caches the threshold in both browser and
  backend; they drift on reconnect. One owner per state, named in the spec.

## The contract test is the new unit test

In the AI era the highest-value artifact you can write is not code — it is a **check that
encodes the contract**:

```text
ACCEPTANCE CHECKS - gesture dashboard
---------------------------------------------
□ GET /api/v1/model/info returns {name, classes[], version}
□ WS /ws/events emits sample batches ≤ 10 Hz, each with seq + t_us
□ unplug board → within 2 s UI shows "disconnected", no stale values
□ POST /threshold {value: 1.5} → 422 with allowed range
□ replay file → identical event sequence twice (deterministic)
□ npm run build + tsc --noEmit clean; pytest green
```

Six lines. An AI agent can be pointed at them; a human reviewer can check them in minutes;
and they encode every lesson this course learned the hard way (DTR/RTS, lost samples,
reconnect, flicker).

## Review generated diffs like an architect

For every AI-written change ask three questions:

1. **Which boundary does this cross?** A new WS event crosses browser↔backend; a new JSON field
   crosses backend↔model-service. Each crossing needs spec coverage.
2. **Which guarantee could it break?** Latency budget, reconnect behavior, unit conventions,
   versioning rules.
3. **Is the failure path written?** If the spec doesn't say what happens on disconnect, the
   generated code will do *something* — usually nothing.

You are not reviewing whether the code "works" — generated code almost always does on the happy
path. You are reviewing whether it keeps the promises.

## What Week 11 asks of you

The on-site workshop gives you a scenario and a day. The teams that ship are the ones whose
specs answer: which services exist, what crosses each boundary, what the failure events are,
and how you'll know it works. Write that spec first — the code is the easy part now.

## Check yourself

1. Why is a contract test more valuable than a unit test for catching AI-generated integration
   bugs?
2. Your spec says "stream IMU to UI". What three failure events must it also name?
3. In the design loop, which step must never be delegated to the generator?
