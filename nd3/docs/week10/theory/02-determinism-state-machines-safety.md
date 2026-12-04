# Theory 02 — Determinism, state machines and safety

[Week 10 index](../README.md) | Previous: [The control loop](01-the-control-loop.md) | Next: [The digital twin and the HMI](03-the-digital-twin-and-the-hmi.md)

## "AI detected" is not "safe to act"

The most dangerous sentence in applied ML is *"the model said so."* A classifier outputs a
statistical opinion about a window of past data; a machine needs a guarantee about the present
moment. Automation design exists to convert opinions into guarded actions.

```
┌──────────────────────────────────────────────────────────────┐
│ model says "shake, 0.93"                                     │
└───────────────────────────────┬──────────────────────────────┘
                                │ becomes
                                ▼
┌──────────────────────────────────────────────────────────────┐
│ candidate event - is it relevant right now?                  │
└───────────────────────────────┬──────────────────────────────┘
                                │ checked by
                                ▼
┌──────────────────────────────────────────────────────────────┐
│ FSM asks - what state? guards met? anything overridden?      │
└───────────────────────────────┬──────────────────────────────┘
                                │ resolved by
                                ▼
┌──────────────────────────────────────────────────────────────┐
│ transition or ignore                                         │
└──────────────────────────────────────────────────────────────┘
```

Every arrow is a **guard** — a deterministic check between "the model thinks" and "the machine
does." The FSM is where opinions are either promoted to actions or discarded.

## The state machine is the spine

Week 09's cell ran `RUN → PICK → CARRY → RETURN`. That is not a UI convenience; it is the
system's *skeleton*:

- **States are mutually exclusive.** The cell cannot be picking and returning at once — the FSM
  makes illegal states unrepresentable.
- **Transitions are guarded.** `PICK → CARRY` requires "object grasped"; `any → E-STOP` requires
  nothing — it is always available.
- **Outputs are a function of state.** Stack light color, conveyor direction, arm target — all
  derive from "which state am I in", so the HMI and the controller can never disagree about
  what the machine is doing.

This is why the FSM, not the model, is the right place for safety logic: **you can enumerate
its states and prove its transitions.** You cannot enumerate a neural network's opinions.

## The emergency stop overrides everything

Three properties make an e-stop real rather than decorative:

1. **It is always reachable** — from every state, no precondition, no debounce debate.
2. **It is independent** — it does not depend on the model, the SDK, the PC being alive, or the
   last successful inference. (Week 09's on-screen e-stop is a *demonstration* of the pattern;
   a real machine needs a hardware interlock — the README says this explicitly.)
3. **Recovery is deliberate** — leaving E-STOP requires an explicit reset action and a known
   state, not "the model stopped detecting shakes."

```
┌──────────────────────────────────────────────────────────────┐
│ ANY STATE - RUN / PICK / CARRY / RETURN / ...                │
└───────────────────────────────┬──────────────────────────────┘
                                │ e-stop - always available
                                ▼
┌──────────────────────────────────────────────────────────────┐
│ E-STOP - latched                                             │
│ reachable from every state, no precondition                  │
│ independent of model, SDK, PC                                │
└───────────────────────────────┬──────────────────────────────┘
                                │ explicit reset only
                                ▼
┌──────────────────────────────────────────────────────────────┐
│ KNOWN SAFE STATE                                             │
│ reached only by explicit reset                               │
└──────────────────────────────────────────────────────────────┘
```

## Determinism is a feature you specify

In the AI era this matters doubly. Generated code will happily produce a *plausible* controller
— one that works in the demo and has no defined behavior on the 40th gesture, the unplugged
cable, or the model file that failed to load. Deterministic design means the spec names:

- every state and every legal transition (a diagram, not a vibe)
- every guard condition, including "data older than X = stale = treat as absent"
- every override path (e-stop, fault, timeout) and its recovery
- what happens when the *model itself* is missing — the FSM should still run on manual/other
  inputs, because safety cannot depend on inference succeeding

A state machine you can draw on a napkin is a state machine you can verify. That is the bar.

## Check yourself

1. A model outputs "circle, 0.51" — barely above threshold. The FSM is in CARRY. What should
   happen, and which component decides?
2. Why must the e-stop path not depend on the model service or the PC being responsive?
3. Your teammate generates a controller that "acts on high-confidence detections". What three
   things is it missing that a state machine would have made explicit?
