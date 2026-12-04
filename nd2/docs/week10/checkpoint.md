# Week 10 Self-Check — ND02

![track](https://img.shields.io/badge/track-ND02-1d4ed8?style=flat-square)
![week](https://img.shields.io/badge/week-10-334155?style=flat-square)
![kind](https://img.shields.io/badge/kind-self--check-2e8b57?style=flat-square)

[Week 10 index](README.md)

For you, not for a grade: try each question in your head or on paper, then open **Answer** to check.

**1.** Why is the model a separate service behind FastAPI rather than imported as a library?
<details><summary>Answer</summary>Different lifecycle and failure mode: models are versioned, retrained and swapped independently of the API. A library call would couple model releases to backend releases and hide model-loading failures inside request handling.</details>

**2.** A WebSocket event carries `{ "ax": …, "t": 1733123456 }`. What contract details are
missing or ambiguous?
<details><summary>Answer</summary>Units for `t` (s? ms? µs?), coordinate/axis conventions, sample rate, what happens on gaps (`lost`/`seq`), and event batching semantics. Ambiguity here is how silent 1000× bugs happen.</details>

**3.** The browser loses its WebSocket. What should the UI do — and what must it never do?
<details><summary>Answer</summary>Show a stale/disconnected state and retry with backoff (or resync). It must never keep presenting the last values as if they were live — that is lying by omission.</details>

**4.** Why send derived events ("gesture: shake, 0.93") at ~2–10 Hz instead of raw 6-axis
samples at 50 Hz to the browser?
<details><summary>Answer</summary>Latency and load: the eye can't read 50 fps of numbers, React can't re-render that fast, and JSON at 50 Hz saturates the link. Decisions need windows anyway; send meaning downstream, samples only if the spec requires raw data.</details>

**5.** Name the single-writer rule for state in the ND02 stack and give one violation example.
<details><summary>Answer</summary>Each piece of state has exactly one owner: device owns sensors, SDK owns wire, backend owns session/config, model service owns inference, browser owns presentation. Violation: caching the threshold in both browser and backend — they drift on reconnect.</details>

**6.** An AI agent generates a dashboard that works in your demo. List three contract-level things
the spec should have pinned down.
<details><summary>Answer</summary>Any of: exact WS event names/JSON shapes, failure/disconnect events, units and timestamp conventions, API versioning rules, rate limits / batching, error responses (503 model_not_loaded etc.).</details>

**7.** What is the difference between reviewing generated code for "does it work" and reviewing it
for "does it keep the promises"?
<details><summary>Answer</summary>"Works" = happy path compiles and demos. "Keeps promises" = it respects layer boundaries, latency budgets, units, versioning and failure behaviors the spec named — the things generated code silently drops.</details>
