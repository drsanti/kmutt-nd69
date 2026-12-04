# 04 — Designing systems when AI writes the code

[Week 10 index](README.md) | [Previous: One sample, end to end](03-one-sample-end-to-end.md)

## What changed

For most of this course, "build a feature" meant *you* type the code. Now an AI agent can produce
a working parser, component or script in minutes. That does not make design obsolete — it makes
design **more** valuable, because the bottleneck moved.

```text
   BEFORE                          NOW
   ─────────                       ─────────
   typing code        ──►   deciding what to build
   (the slow part)            (the slow part)
   debugging syntax   ──►   verifying correctness
   (the slow part)            (the slow part)
```

AI collapsed the cost of *producing* code. It did not collapse the cost of *knowing what correct
looks like*. Every failure mode of generated code is a failure of specification, not of typing.

## What AI is genuinely good at (inside a layer)

- Boilerplate: CLI scaffolding, argument parsing, project layout, README skeletons
- Mechanical transforms: rename a field across a codebase, convert a format, write a parser
  from a documented spec
- Tests from a written contract: "given these inputs, assert these outputs"
- Exploration: "where is X handled?" answered faster than grep
- Documentation drafts from code that already exists

Notice the pattern: **AI is strongest when the contract is already written down.** It is a
fast typist working inside fences.

## Where AI fails (across layers)

Generated code fails at boundaries because boundaries are where *intent* lives:

- It invents a JSON field that exists on neither side of an API — both sides "look right".
- It handles the happy path and silently drops `lost` samples, disconnects, or empty input.
- It writes code that compiles and demos well but violates a constraint nobody wrote down
  (50 Hz budget, < 25 KiB SRAM, "never assert RTS").
- It confidently "fixes" a symptom in the wrong layer — the classic being parsing serial bytes
  in app code because the SDK "seemed complicated".

The DTR/RTS story from the AGENTS.md is the perfect example: the *rule* (never assert RTS) came
from measurement on real hardware, not from any code. No generator could have derived it; it had
to be written down and respected.

## The artifacts that matter now

In the AI-code era, these documents *are* the engineering:

| Artifact | What it pins down | Week-10 example |
|---|---|---|
| Requirements | what the tool must do, for whom, under what constraints | "stream IMU, classify gestures, show on screen, survive USB unplug" |
| Interface spec | the contracts from Chapter 2, written before code | endpoint shapes, sample fields, error codes |
| Architecture sketch | which layer owns which decision | "FSM in app layer; display commands via SDK only" |
| Acceptance checks | how you will *know* it works | "150 samples, 0 lost, 8 fps screen, replays offline" |
| Decision record (ADR) | why a choice was made, so it is not silently re-litigated | "we chose polling over interrupts because…" |

Code is now cheap to regenerate; **these artifacts are what make regeneration safe.** They are
also exactly what you hand to an AI agent as context — a good spec produces good code; a vague
prompt produces plausible garbage.

## A design loop that works with AI

```text
  1. Write the contract      (interface spec, constraints, acceptance checks)
  2. Generate inside it      (AI writes the layer; you stay in review)
  3. Verify against it       (run the checks — they are the spec, executable)
  4. Record decisions        (ADR for anything non-obvious)
  5. Repeat per layer        (never let generated code cross a contract boundary
                              without the spec covering that boundary)
```

Two habits make this loop reliable:

- **Review the diff like a contract, not like prose.** For every generated change ask: which
  layer does this touch, which contract does it rely on, which guarantee could it break?
- **Keep a test that encodes the constraint.** "No RTS assert" is a testable rule; "feels
  responsive" is not. Convert every lesson-learned into a check the next generation must pass.

## What this means for Week 11

The on-site workshop is deliberately a *design* exercise before it is a coding exercise. You will
specify a tool — its requirements, its layer placement, its contracts, its acceptance checks —
and only then build it. Teams that write the spec first will finish; teams that prompt first
will generate a demo and call it a system.

## Check yourself

1. Why does a written interface spec make AI-generated code *safer* rather than just faster?
2. Give one example of a constraint from this course that no code generator could have derived.
3. In the design loop, which step is the human's and which can be delegated?
