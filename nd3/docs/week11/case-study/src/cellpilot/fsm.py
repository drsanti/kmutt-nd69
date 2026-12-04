# cellpilot FSM excerpt — the contract the agent files protect
# (simplified case-study code; real project would be larger)

from dataclasses import dataclass


@dataclass(frozen=True)
class Transition:
    src: str
    event: str
    dst: str
    guard: str | None = None        # name of a safety.py guard, never inline code


TRANSITIONS = [
    Transition("IDLE",     "start",        "RUNNING"),
    Transition("RUNNING",  "part_lost",    "PAUSED",   guard="part_present"),
    Transition("PAUSED",   "part_found",   "RUNNING",  guard="part_present"),
    Transition("PAUSED",   "timeout",      "FAULT"),
    Transition("RUNNING",  "cycle_done",   "IDLE"),
    Transition("FAULT",    "estop",        "FAULT"),   # e-stop is sticky
]
# Any state + "estop" -> FAULT is added by the FSM core, not listed here:
# the e-stop path must work even for states added later (AGENTS.md invariant 3).

TIMEOUTS_MS = {
    "IDLE":    None,      # may wait forever — it is the safe state
    "RUNNING": 60000,
    "PAUSED":  30000,
    "FAULT":   None,
}
