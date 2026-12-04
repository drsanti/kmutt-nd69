# Week 11 Self-Check — ND01

![track](https://img.shields.io/badge/track-ND01-0e7490?style=flat-square)
![week](https://img.shields.io/badge/week-11-334155?style=flat-square)
![kind](https://img.shields.io/badge/kind-self--check-2e8b57?style=flat-square)

[Week 11 index](README.md)

For you, not for a grade: try each question, then open **Answer** to check.

**1.** An agent keeps "fixing" `ImuStream.lost` by hiding the counter. Which artifact should
have prevented this, and what would it say?
<details><summary>Answer</summary>AGENTS.md + the serial-safety rule: `lost` must stay visible — silent loss is a bug. The constraint lives in the repo's contract files, not in the prompt.</details>

**2.** In `greenhouse-buddy`, which file fires only when a task involves releasing?
<details><summary>Answer</summary>`.agents/skills/deploy-check/SKILL.md` — a skill loads on description match (release/version bump), unlike AGENTS.md which is always in context.</details>

**3.** Why does the harness run `--replay` checks on every commit but the live-stream check only
with a human?
<details><summary>Answer</summary>Replay is deterministic and needs no hardware (L2, auto). Live stream needs a physical board and measured evidence — L4 stays human-gated, matching the course rule that hardware claims require real measurement.</details>

**4.** The `fix-lost-samples.md` bad prompt produced a plausible wrong fix. Name two missing
parts and what each would have prevented.
<details><summary>Answer</summary>Missing constraints (agent might open serial directly, violating the SDK boundary/DTR-RTS contract) and missing acceptance checks ("fixed" unfalsifiable — no replay determinism or lost-count proof required).</details>

**5.** A teammate says "the agent broke the build — just re-prompt it". Using the loop, where
could the failure have originated?
<details><summary>Answer</summary>Context (rule/spec missing or wrong), the agent's plan/tool use, or the verification step (no harness check caught it). Re-prompting only helps if the root cause was an unclear task.</details>

**6.** `requirements.txt` pins `robotos_edge==0.2.9`. Which two artifacts enforce that pin?
<details><summary>Answer</summary>AGENTS.md states it as a hard rule, and the deploy-check skill verifies exact-version pins during release audit.</details>

**7.** Why is "the agent said it works" not a verification result?
<details><summary>Answer</summary>Claims are not evidence. The harness runs the acceptance checks and reports exit codes, hashes and diffs — the Week 10 lesson that verification beats assertion, now automated.</details>
