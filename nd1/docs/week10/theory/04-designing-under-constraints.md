# Theory 04 — Designing under constraints

[Week 10 index](../README.md) | Previous: [From samples to decisions](03-samples-to-decisions.md)

## Constraints are the design

```text
┌─────────────────┐            ┌───────────────────┐            ┌──────────────────────┐            ┌─────────────────────────┐
│ REQUIREMENTS    │            │ CONSTRAINTS       │            │ CANDIDATE DESIGNS    │            │ SPEC + CHECKS           │
│ what it must do │───bound──> │ what it cannot do │───feed───> │ 2-3 sketched options │───pick───> │ chosen design + budgets │
│ the goal        │            │ the limits        │            │ alternatives         │            │ the artifact            │
└─────────────────┘            └───────────────────┘            └──────────────────────┘            └─────────────────────────┘



```

Embedded work is often taught as "make it fit". The deeper truth: **constraints are what make a
design a design.** Unlimited RAM, infinite bandwidth, perfect sensors — none of those exist, and
every real choice is a negotiation with a limit.

```
CONSTRAINT          FORCES THE DESIGN TO
-------------------------------------------------------------
50 Hz sample rate   choose window length = latency + resolution
< 25 KiB tensor RAM quantize to int8, prune, or run on PC
320x240 display     dirty rectangles, not full-frame redraws
USB serial link     tolerate loss, detect gaps, replay offline
no OS on device     deterministic loops, no malloc in ISR
student laptops     --replay demos, no board required
```

Notice the last row: **the course itself is constrained** — labs must run on any student PC,
with or without hardware. `--replay` is not a convenience; it is a design response to a real
constraint, and it became a *testability* superpower (record once, test forever, CI-friendly).

## Constraint-first specification

Before any code — human or AI — the spec should name the constraints explicitly:

```
TOOL: gesture-counter
---------------------------------------------
Must:  stream IMU via robotos_edge, count
       confident detections, show live count
       on the ws28p screen, log to CSV
Budget: <= 10 draw commands per screen update
        keep up with 50 Hz (lost == 0 over 60 s)
Fails:  gracefully on disconnect; --replay works
        offline; no raw serial access
Out:    no model training (uses existing .tflite)
```

This is one paragraph, and it pins down: the layer placement (SDK only), the budgets (draw
commands, sample rate), the failure modes (disconnect, offline) and the exclusions (no training).
**An AI agent given this spec produces something reviewable; given "make a gesture tool" it
produces something plausible.**

## The embedded checklist for generated code

When AI writes the implementation, the human reviews against constraints the generator cannot
see:

- [ ] Does it open the port through the SDK, or does it touch `serial` directly?
- [ ] Does it handle `lost > 0`, disconnect, and missing model file — or only the happy path?
- [ ] Does the screen update stay inside the draw-command budget (measure `d.stats`)?
- [ ] Does it run from `--replay` samples with no board attached?
- [ ] Does it pin `robotos_edge==<version>` rather than floating `latest`?
- [ ] Does any claim ("50 Hz", "0 lost") come with a measurement, not a hope?

Six questions. They take five minutes and catch every failure mode this course has actually
hit.

## Design for the tool you will maintain

Week 11's workshop tools will be used, extended and possibly handed to someone else. Design for
that future:

- **Small surface:** few commands, few flags, obvious names — like `robotos` itself.
- **Observable:** print what it does, what to do now, what to look for (the lab-script convention
  is a product convention).
- **Reproducible:** pinned deps, `--replay`, a README that lets a stranger run it.
- **Layered:** your logic sits on the SDK; the SDK sits on the wire; nothing reaches around.

The best compliment a tool can get is that changing one contract breaks only its own layer —
because you put the seams in the right places on day one.

## Check yourself

1. `--replay` was built for students without boards. What *second* benefit did it create?
2. Write one constraint line for a tool that must "flash firmware safely" — what footgun must the
   spec name?
3. Which item on the generated-code checklist would catch a script that "works on my machine"
   but fails in a class of thirty?
