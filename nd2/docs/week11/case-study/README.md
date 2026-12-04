# Case Study — `fleetboard` (fictional)

A small fleet-monitoring web app, invented for this course. Read it like a real repo:
every agent-facing file is annotated with *what it teaches the agent*.

## What it is

```
┌───────────────────────────────┐
│ ESP32-S3 - IMU telemetry      │
└───────────────┬───────────────┘
                │ serial - USB, protocol v3
┌───────────────┴───────────────┐
│ FastAPI service :8000         │
│ device truth owner            │
└───────────────┬───────────────┘
                │ WS /ws/telemetry + REST /api/v1/* - schema shared/telemetry_frame.json
┌───────────────┴───────────────┐
│ React UI :5173 - renders only │
└───────────────────────────────┘
```

- `server/` — FastAPI backend; owns device state, exposes REST + WS
- `ui/` — React + Vite frontend; renders telemetry, owns no device truth
- `shared/` — the frame schema both sides validate against (the contract)
- `.agents/`, `AGENTS.md`, `prompts/`, `harness/` — the agent operating system

## Map of the agent files

| File | Role in the agent loop |
|---|---|
| `AGENTS.md` | Always-on context: commands, contracts, landmines |
| `.agents/rules/api-contract.md` | On-demand constraint: response shapes are frozen |
| `.agents/skills/ws-debug/SKILL.md` | On-demand procedure: diagnose a broken stream |
| `prompts/add-history-endpoint.md` | A good task spec (goal/context/constraints/checks) |
| `prompts/fix-frontend.md` | A bad prompt, annotated |
| `harness/hermes.yaml` + `checks/` | Verification: L0–L4, contract diffs, human gate |

## How to read it

1. Start at `AGENTS.md` — imagine you are the agent on day one.
2. Compare `prompts/` — same task, good spec vs vague ask.
3. Read `harness/hermes.yaml` — connect each check to a Week 10 acceptance criterion.
4. Notice the pattern: **the contract is written three times** — in AGENTS.md (for the
   agent), in `shared/` schema (for the code), and in the harness diff (for verification).
   Drift between them is the bug the system is designed to catch.
