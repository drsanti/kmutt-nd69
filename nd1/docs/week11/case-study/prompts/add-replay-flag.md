# Prompt: add --replay to `status`

A good prompt for this repo — notice it has all five parts (goal, context, constraints,
acceptance checks, report). This is the Week 10 spec compressed into a task.

---

Goal: `ghbuddy status` currently requires a live board. Add `--replay <file.csv>` so it
streams from a recording instead, exactly like `record` already does.

Context: read `src/ghbuddy.py` (the CLI), `src/ghbuddy/replay.py` (existing replay loader used
by `record`), and `AGENTS.md` first.

Constraints:
- Reuse the existing replay loader; do not write a second CSV parser.
- All board I/O stays inside `robotos_edge` — no serial imports (see
  `.agents/rules/serial-safety.md`).
- `status` output format must not change when running live.

Acceptance checks:
- `python -m ghbuddy status --replay samples/demo.csv` prints a snapshot and exits 0.
- Running it twice produces identical output (determinism).
- `python -m pytest tests/ -q` passes, including a new test you add for the replay path.
- No new dependencies in `requirements.txt`.

Report: files changed, which acceptance check proves each constraint, anything you could not
verify and why.
