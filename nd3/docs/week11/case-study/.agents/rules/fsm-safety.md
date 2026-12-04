---
description: FSM transitions, timeouts and interlocks are frozen contracts
---

# FSM safety rule

The transition table in `src/cellpilot/fsm.py` is the contract for what the cell
may do. It is binding on generated code the same way a wire format binds a parser.

## Rules

1. Every state declares a `timeout_ms` that leads to `FAULT`. Missing timeout =
   rejected change.
2. Transitions are declarative entries in `TRANSITIONS` only. No imperative
   `goto`-style jumps, no actuation calls inside transition guards.
3. Guard conditions live in `safety.py` and are pure functions of sensor state —
   no I/O, no model calls, no blocking.
4. `FAULT` exits only via `reset_procedure()` — operator confirm + interlock
   re-check. Agents must not add auto-recovery paths.
5. Any new state needs, in the same commit: transitions in/out, timeout, HMI
   label, fault-injection test.

## Why this exists

Week 10: a state machine is a contract — the legal behaviors are enumerable, so
they can be linted, replayed, and fault-injected. This rule tells the agent the
contract exists and where it lives, so "add a feature" becomes "extend the table"
rather than "write new control flow."
