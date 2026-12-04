# Case Study — `cellpilot` (fictional)

A small automation-cell controller, invented for this course. It is the most
safety-critical of the three case studies — read it with the e-stop in mind.

## What it is

```
┌────────────────────────┐
│ sensors - cell I/O     │
└────────────┬───────────┘
             │ frames - telemetry in
┌────────────┴───────────┐
│ cellpilot FSM          │
│ + safety.py + hmi.py   │
└────────────┬───────────┘
             │ cmds - actuator commands out - also: HMI screen, model proposal, harness L0-L3 auto / L4 human
┌────────────┴───────────┐
│ actuators - dry-run ok │
└────────────────────────┘
```

- `src/cellpilot/fsm.py` — the state machine: the only path to actuation
- `src/cellpilot/safety.py` — interlocks, timeouts, e-stop latch
- `src/cellpilot/hmi.py` — screen rendering from FSM state
- `.agents/`, `AGENTS.md`, `prompts/`, `harness/` — the agent operating system

## Map of the agent files

| File | Role in the agent loop |
|---|---|
| `AGENTS.md` | Always-on context: safety invariants, commands, landmines |
| `.agents/rules/fsm-safety.md` | The transition contract, restated as binding rules |
| `.agents/rules/decision-vs-action.md` | "Model says GO" ≠ permission — guard required |
| `.agents/skills/cell-changeover/SKILL.md` | On-demand procedure: safe fixture change |
| `prompts/add-pause-state.md` | A good task spec with failure modes |
| `prompts/make-arm-faster.md` | A bad prompt, annotated |
| `harness/hermes.yaml` + `checks/` | L0–L4; L4 is always a human with an e-stop |

## How to read it

1. `AGENTS.md` first — note that safety invariants come *before* commands.
2. `fsm.py` + `fsm-safety.md` together — the rule file is the FSM contract in prose;
   check they agree.
3. `prompts/` — same task shape as the other tracks, but the bad prompt is dangerous
   rather than merely wrong.
4. `harness/hermes.yaml` — notice L4 is `human_approval_required` for *every* motion
   change, with no exceptions.
