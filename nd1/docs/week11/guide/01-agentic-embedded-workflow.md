# Guide 01 — Agentic workflow for embedded tools

[Week 11 index](../README.md)

The core chapters taught the generic model. This chapter applies it to **ND01's world**:
Python CLI tools on `robotos_edge`, serial hardware, wheels, and `--replay`.

## The ND01 agentic loop, concretely

```text
YOUR SPEC (week10 mini-challenge)          <- you write this
        |
        v
PROMPT (points at spec + repo files)       <- guide/05
        |
        v
AGENT reads AGENTS.md + rules + skill      <- the repo's memory
        |
        v
AGENT writes code inside the SDK layer     <- never raw serial
        |
        v
HERMES runs checks: replay x2, lost==0,    <- the referee
       pytest, wheel audit
        |
        v
EVIDENCE -> you review -> merge or fix
```

```text
┌──────────────────┐                  ┌────────────────────┐                ┌──────────────────────┐
│ PROMPT           │                  │ AGENT              │                │ ghbuddy              │
│ spec + pointers  │──────task──────> │ edits code         │─────diff─────> │ replay check         │
│ + checks         │                  │ in repo            │                │ auto L0-L3           │
└──────────────────┘                  └──────────┬─────────┘                └───────────┬──────────┘
                                                 │ all hw I/O                           │ if hw/motion
                                      ┌──────────┴─────────┐                ┌───────────┴──────────┐
                                      │ robotos_edge       │                │ live board           │
                                      │ SDK boundary       │                │ stream check         │
                                      │ never bypass       │                │ human-gated L4       │
                                      └────────────────────┘                └──────────────────────┘

```

Every arrow is a file or a check you now know how to write.

## Where each artifact lives for an embedded tool

| Knowledge | Container | ND01 example (case study) |
|---|---|---|
| "never open serial directly; DTR/RTS rule" | AGENTS.md landmine + scoped rule | `AGENTS.md` §Hardware, `.agents/rules/serial-safety.md` |
| "how to release the wheel to students" | skill | `.agents/skills/deploy-check/SKILL.md` |
| "the task: add --replay to status cmd" | prompt file | `prompts/add-replay-flag.md` |
| "replay produces identical output" | harness check | `harness/checks/replay-determinism.yaml` |
| "board must stream 50 Hz, 0 lost" | harness check (hardware-gated) | `harness/checks/live-stream.yaml` |

The pattern to internalize: **every lesson from Weeks 08–10 has a home in this table.** The
DTR/RTS measurement is a landmine; the wheel pipeline is a skill; the acceptance checks are
harness checks; the spec is the prompt.

## Embedded-specific agent pitfalls

Agents fail on embedded work in predictable ways — encode the countermeasures:

- **"It works on my machine"** → the harness must run `--replay` checks, not just import checks.
- **Happy-path serial code** → the AGENTS.md landmine + rule must name the line-state contract,
  because no generated code will derive it.
- **Version drift** → `requirements.txt` pins and the deploy skill exist so "latest" never
  silently enters a student lab.
- **Hardware claims without hardware** → Level-4 checks stay human-gated; the harness reports
  "needs board" rather than pretending.

## The one-sentence version

For ND01: **the agent writes the tool; AGENTS.md protects the wire; the skill protects the
release; the harness protects the claim.** Your job is the spec and the gate.

## Check yourself

1. In the table above, which artifact would you update if `robotos_edge` bumped to 0.3.0?
2. Why does `--replay` matter *more* in agentic work than in human work?
3. A generated script opens `serial.Serial(port, 921600)` directly. Which two artifacts should
   have prevented it?
