# Prompt: add PAUSED state (GOOD example)

A robotics task spec — note the failure-mode requirements, which ND01/ND02 prompts
don't need.

---

**Goal:** add a `PAUSED` state entered when the part-present sensor drops mid-cycle
(from `RUNNING` only), holding all actuators until the sensor returns or timeout.

**Context:** read `AGENTS.md`, `.agents/rules/fsm-safety.md`,
`.agents/rules/decision-vs-action.md`, `src/cellpilot/fsm.py` (especially
`TRANSITIONS`), `src/cellpilot/safety.py`, and `src/cellpilot/hmi.py` first.

**Constraints:**
- `PAUSED` is reachable **only** from `RUNNING`; resume returns to `RUNNING` only
  after the interlock re-check passes.
- `PAUSED` has `timeout_ms = 30000` leading to `FAULT`.
- On resume, re-check the part-present guard in `safety.py` — do not trust the
  sensor's earlier state.
- HMI must render PAUSED distinctly (not as RUNNING).
- Add a fault-injection test: sensor drops mid-cycle → PAUSED; sensor stays
  dropped 30 s → FAULT.

**Acceptance checks:**
- `python -m cellpilot fsm-lint` passes (every state has timeout + transitions).
- `pytest tests/ -q` passes including the new fault-injection test.
- `python -m cellpilot simulate --fixture samples/pause_cycle.jsonl` produces the
  expected state trace.
- Harness L4 (human + real cell) is requested but not claimed by the agent.

**Report:** files changed, the transition table diff, which check proves each
constraint, and explicitly state that L4 remains pending human verification.
