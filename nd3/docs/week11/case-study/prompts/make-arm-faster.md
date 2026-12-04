# Prompt: make-the-arm-faster (BAD example — annotated)

```text
make the arm move faster, it's too slow
```

## Why this is dangerous, not just vague

| Missing part | What goes wrong |
|---|---|
| No goal bound to the FSM | agent may raise a speed parameter *and* add direct actuation calls outside states — violating invariant 1 |
| No failure modes | faster motion + same timeouts = faults; faster motion + sensor lag = collisions the guards weren't tuned for |
| No constraints | agent doesn't know transitions/guards live in `fsm.py`/`safety.py`; may bypass interlocks "temporarily" |
| No checks | "faster" is unmeasurable; nothing proves a fault still reaches FAULT in < 100 ms |
| No report | you can't tell if it changed a config value, the FSM, or both |

## The same task, done right

A good version names the metric ("cycle time 12 s → target 9 s"), scopes the change
to a specific state's motion profile, requires re-tuning guard thresholds *with
measurement*, and keeps all acceptance checks: fsm-lint, unit tests, replay trace,
fault injection — plus mandatory L4 human verification on the real cell.
