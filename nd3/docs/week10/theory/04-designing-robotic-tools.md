# Theory 04 — Designing robotic tools

[Week 10 index](../README.md) | Previous: [The digital twin and the HMI](03-the-digital-twin-and-the-hmi.md) | [Core 04 — the general version](../04-designing-systems-when-ai-writes-code.md)

The shared chapter covered AI-era design philosophy; this is the ND03 working version — how it
applies when the system being designed *acts on the physical world* (or a faithful simulation
of it).

## The robotics spec has one extra section: safety

```text
┌──────────────┐            ┌─────────────────┐            ┌───────────────────┐            ┌─────────────────┐
│ TASK SPEC    │            │ HAZARD ANALYSIS │            │ FSM + GUARDS      │            │ L4 HUMAN GATE   │
│ the cell job │──hazards─> │ what can hurt   │──encode──> │ legal transitions │──verify──> │ real cell       │
│ to be done   │            │ or jam          │            │ + interlocks      │            │ e-stop in reach │
└──────────────┘            └─────────────────┘            └───────────────────┘            └─────────────────┘



```

A tool spec for ND1/ND02 lists requirements, contracts, budgets, failures. A robotic tool spec
adds a section most software specs lack:

```text
TOOL: cell-monitor
---------------------------------------------
Function:  stream IMU → FSM → live cell on screen + CSV log
Layers:    SDK for telemetry/display only; FSM+policy in app layer
Budgets:   ≤ 10 draw cmds/update; keep up with 50 Hz (lost==0/60 s)
Safety:    e-stop reachable from EVERY state, latched, explicit reset;
           no motion command may depend solely on model output;
           stale data (>500 ms) treated as absent, not as "still valid"
Failures:  port loss → twin shows STALE, FSM → SAFE state;
           model missing → FSM still runs on manual inputs;
           replay file → deterministic identical run
Checks:    e-stop during CARRY halts within 1 frame;
           unplug mid-PICK → no phantom state advance;
           replay ×2 → identical state trace
Out:       no real actuators (simulated only); no safety-rated claims
```

The safety block is not boilerplate — it is the part a generator will *never* invent, because
inventing it requires knowing what failure looks like. You write it; the code implements it.

## Determinism you can test

Robotics tooling earns trust through **reproducibility**:

- `--replay` a recorded session → the FSM must produce the *identical* state trace twice. If it
  doesn't, something nondeterministic slipped in (timestamps, dict ordering, unseeded random).
- Every state transition is loggable: `t, from, to, guard, inputs` — a CSV you can replay,
  audit and diff. Observability is not optional when the system acts.
- Timing claims come with measurements: "screen updates ≥ 8 fps", "e-stop response < 100 ms" —
  numbers, not adjectives.

## The design loop, robotic edition

```text
1. SPEC      states + transitions + guards drawn first (napkin FSM)
             safety section written before any feature
2. GENERATE   AI writes the loop, the drawing, the logging — inside spec
3. VERIFY     replay determinism, e-stop drill, stale-data drill,
              draw-budget measurement, lost==0 over 60 s
4. RECORD     ADR: why this guard, why this timeout, why model is advisory
5. REPEAT     per state boundary — illegal states must stay unrepresentable
```

## Review generated controllers like a safety engineer

For every AI-written change to the FSM/twin ask:

1. **Can an illegal state exist?** Generated code loves "temporary" flags that bypass the
   state machine — a flag is a state the FSM doesn't know about.
2. **Does every path reach SAFE?** Enumerate: fault, timeout, stale data, model absent, port
   loss — does each land somewhere defined?
3. **Does the twin tell the truth?** Stale telemetry must *look* stale. A twin that appears
   alive while blind is an accident waiting for an operator.
4. **Is the e-stop really independent?** It must not route through the model service, the SDK
   reconnect logic, or any generated "helper" that could itself fail.

You are not checking that the demo looked good. You are checking that *every* state the machine
can reach is a state you intended.

## What Week 11 asks of you

On-site, you will have a scenario, teammates and a day. The teams that produce a *system* — not
a demo — are the ones whose napkin FSM, safety section and acceptance checks exist before the
first prompt is sent. In automation, the spec is the safety case.

## Check yourself

1. Why is "a flag that bypasses the FSM" worse than a missing feature?
2. Your spec says "e-stop works". What three properties must the acceptance check verify?
3. In the design loop, which artifact would you refuse to let the generator write first — and
   why?
