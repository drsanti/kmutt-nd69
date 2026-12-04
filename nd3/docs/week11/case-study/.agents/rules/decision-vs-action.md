---
description: Model inference proposes; the FSM decides — never let inference drive actuation directly
---

# Decision vs action rule

Model output ("part present", "gesture = circle", confidence 0.97) is **a proposal
to a guard**, never a command. This is the Week 10 rule "AI detected ≠ safe to act"
as a binding constraint.

## Rules

1. Inference results may only feed guard conditions in `safety.py` or transition
   *proposals* reviewed by the FSM. No inference result may call an actuator,
   write an output, or select a transition directly.
2. Every model-gated transition must also pass its non-model guards (interlocks,
   timeouts, operator state). Model confidence is never a substitute.
3. Log every model proposal with its confidence and the guard verdict —
   "model said X, guards said Y" is the audit trail.
4. If a task seems to require bypassing this ("just move when confidence > 0.9"),
   stop and escalate — that is a design change requiring human review, not a
   prompt-level decision.

## Why this exists

Agents optimize for "make it work." Without this rule, the natural implementation
of "detect part → advance" is `if model.predict() > 0.9: actuator.go()` — which
skips the FSM, skips interlocks, and puts a probabilistic output in direct
control of motion. The rule forces the architecture that Week 10 designed.
