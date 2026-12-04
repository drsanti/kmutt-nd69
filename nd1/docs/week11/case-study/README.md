# Case study — `greenhouse-buddy` (ND01)

A **fictional** embedded CLI project, written for this course. It does not exist; it is a
worked example of what an agent-ready repo looks like for ND01-style work: a Python tool built
on `robotos_edge` that monitors a greenhouse sensor node and raises alerts.

Read it like a real repo — every file is here so you can see how agent-related files fit
together. The numbered chapters in `../` (01–06) and the track chapter in `../guide/`
annotate the patterns.

## The project in one paragraph

`ghbuddy` is a CLI with three commands — `status` (live sensor snapshot), `record` (save a
session to CSV), `alert-test` (verify the alert path). It streams IMU/environment telemetry via
`robotos_edge`, works with `--replay` files and no board attached, and ships as an installable
package with a pinned SDK wheel.

## File map

```text
greenhouse-buddy/
  AGENTS.md                     the contract — read this first
  README.md                     what the tool does (for humans)
  pyproject.toml                packaging + pinned deps
  requirements.txt              robotos_edge==<version>
  src/ghbuddy.py                the CLI itself (small on purpose)
  .agents/
    rules/serial-safety.md      conditional rule: the serial contract
    skills/deploy-check/SKILL.md  procedure: verify a release
  prompts/
    add-replay-flag.md          a reusable task prompt (good example)
    fix-lost-samples.md         a bad example, annotated
  harness/
    hermes.yaml                 harness config: triggers + levels
    checks/                     executable acceptance checks
      replay-determinism.yaml
      live-stream.yaml          (hardware-gated)
      cli-smoke.yaml
```

## How to read it

1. `AGENTS.md` — notice it is short and mostly *constraints*, not a manual.
2. `.agents/rules/serial-safety.md` — a rule that fires only on serial work.
3. `.agents/skills/deploy-check/SKILL.md` — a procedure loaded only at release time.
4. `prompts/` — two prompts for the same tool: one good, one bad, with notes.
5. `harness/` — the Week 10 spec turned into runnable checks.
6. `src/ghbuddy.py` — the code the agent would actually edit; small enough to hold in your head.
