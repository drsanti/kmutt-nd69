---
name: cell-changeover
description: Safely change a fixture or part type in the cellpilot automation cell — use when swapping parts, fixtures, or recalibrating sensors.
---

# Cell changeover procedure

Follow in order. Do not skip or reorder steps; each exists because skipping it
has caused a fault in training.

## Steps

1. **Drain**: command the FSM to `IDLE` via the normal path. Wait for the state
   to confirm — never assume a command took effect.
2. **Verify stopped**: confirm all actuators report stopped (status bits, not
   just FSM state). A state label is not proof of rest.
3. **Interlock check**: verify light-curtain / door interlocks are closed and
   reporting OK in `safety.py` diagnostics.
4. **Physical swap**: change the fixture/part. (Human performs this — the agent
   documents and verifies, it does not touch hardware.)
5. **Re-home**: run the homing routine; confirm limit sensors agree with expected
   positions.
6. **Recalibrate** if sensors moved: update offsets through the config path —
   never edit calibration constants inline.
7. **Dry cycle**: run one cycle with `dry_run=true` — motion commands suppressed,
   transitions exercised.
8. **Resume**: return FSM to `IDLE`; operator confirms before production resume.

## Abort conditions

Any step that faults or times out → `FAULT`, log the step, and stop. Do not retry
inline; report and wait for human direction.

## Report format

Step-by-step log: step, command issued, observed state, pass/fail, evidence
(state dump / log line). The dry cycle is mandatory evidence, not optional.
