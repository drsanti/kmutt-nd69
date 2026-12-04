# ND03 — Agentic Workflow for Robotic Systems

> Applies the core spine to ND03's domain: finite state machines, safety interlocks,
> HMI screens, and the verification pyramid where the top is always a human.

## What changes for robotics

The agent loop is the same, but the cost of a wrong step is higher — a service bug is
a bad response; a robot bug is a bad motion. Three consequences:

| ND01/ND02 habit | ND03 requirement |
|---|---|
| "Make the failing test pass" | A green unit test never proves a transition is *safe* — only that it ran |
| Contract = wire format | Contract = **state machine + interlocks**: legal transitions, timeout behavior, fault states |
| Verification = replay fixtures | Verification = replay fixtures **plus** a human-present hardware level, always |

```text
                                      ┌────────────────────────┐
                                      │ MODEL                  │
                                      │ proposal only          │
                                      └────────────┬───────────┘
                                                   │ proposal
                                      ┌────────────┴───────────┐
                                      │ GUARDS                 │
                                      │ safety.py interlocks   │
                                      └────────────┬───────────┘
                                                   │ verdict
                                      ┌────────────┴───────────┐          ┌──────────────────────────────┐
                                      │ FSM                    │          │ FAULT / HOLD                 │
                                      │ legal transition?      │─denied─> │ timeout-e-stop-denied        │
                                      └────────────┬───────────┘          └──────────────────────────────┘
                                                   │ allowed
                                      ┌────────────┴───────────┐
                                      │ ACTUATOR               │
                                      │ guards passed          │
                                      └────────────────────────┘


          e-stop -> FAULT from ANY state in <100 ms - bypasses the whole chain
```

## The robotics-specific agent files

### `AGENTS.md` must encode the safety envelope

Not "be careful" — the actual contract:

```markdown
## Safety invariants (never violate, any task)
- The FSM is the only path to actuation. No code may drive outputs outside a state.
- Every state has a timeout → FAULT. No state may wait forever.
- E-stop (GPIO / command) must reach FAULT from ANY state in < 100 ms.
- "Model says GO" is not permission. Transition legality is defined in
  `src/fsm.py` TRANSITIONS — read it before proposing a new state.
```

An agent asked to "add a speed boost mode" now sees that it must add a *state*,
respect transitions, and keep the timeout — or it will produce code that compiles
and is unsafe.

### Skills for procedures, rules for invariants

| Artifact | Robotics example |
|---|---|
| **Rule** (`always-on` or path-scoped) | "E-stop path must not allocate memory or log verbosely" — applies everywhere |
| **Skill** (on-demand) | `cell-changeover` — the procedure for safely changing a fixture: drain → FAULT → swap → re-home → resume |
| **Doc** | Theory of the FSM — background, not binding |

The changeover skill matters: it's a *procedure with safety steps*, exactly the
kind of thing an agent must follow in order and not improvise.

### Prompts must carry the safety spec

A robotics task prompt needs one extra element ND01/ND02 don't: **the failure-mode
requirement**. Not just "what should happen" but "what must happen when X fails":

> Goal: add a `PAUSED` state entered when the part-present sensor drops mid-cycle.
> Constraints: PAUSED is reachable only from RUNNING; on resume, re-check the
> interlock before continuing; PAUSED times out to FAULT after 30 s.
> Acceptance: replay fixture shows the transition; fault-injection test shows
> timeout→FAULT; human verifies on the real cell.

### Hermes for robotics: L4 is never optional

| Level | Robotics check |
|---|---|
| L0 static | FSM transition table lint: every state has timeout, every transition declared |
| L1 unit | transition tests, guard-condition tests |
| L2 contract | replayed telemetry → expected state trace, frame-exact |
| L3 integration | simulated cell loop, fault injection (sensor drop, e-stop mid-move) |
| L4 human | **real cell, human watching, e-stop in reach** — the only level that counts for motion |

The Week 10 lesson lands hardest here: *the harness can prove the machine behaved;
only a human can judge whether it was safe to ask it to.* Keep L4 human-gated in
every robotics project — it is not a limitation, it is the design.
