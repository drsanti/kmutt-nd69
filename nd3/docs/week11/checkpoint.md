# Week 11 Self-Check — ND03

![track](https://img.shields.io/badge/track-ND03-0f766e?style=flat-square)
![week](https://img.shields.io/badge/week-11-334155?style=flat-square)
![kind](https://img.shields.io/badge/kind-self--check-2e8b57?style=flat-square)

[Week 11 index](README.md)

For you, not for a grade: try each question, then open **Answer** to check.

**1.** Why does `cellpilot`'s AGENTS.md list safety invariants instead of saying
"be careful with the robot"?
<details><summary>Answer</summary>Invariants are checkable contracts: "every state has a timeout → FAULT" can be linted and tested; "be careful" cannot. The agent needs constraints it can verify against, not vibes.</details>

**2.** An agent adds a `PAUSED` state but forgets the timeout. Which artifact *should*
have caught it, and at which harness level?
<details><summary>Answer</summary>The L0 static FSM lint ("every state has a timeout") — that's why transition-table linting exists as the cheapest check. The `fsm-safety` rule also states it, but rules guide; harness checks enforce.</details>

**3.** In Week 10 you learned "AI detected ≠ safe to act." How does that appear in the
`cellpilot` agent files?
<details><summary>Answer</summary>Three places: AGENTS.md says "model says GO is not permission" (transition legality lives in `TRANSITIONS`); the `decision-vs-action` rule requires a guard check between inference and actuation; the harness keeps a human-gated L4 because detection confidence never substitutes for a safe-motion review.</details>

**4.** Why is the cell-changeover procedure a *skill* and not a *rule*?
<details><summary>Answer</summary>Rules are always-on constraints; skills load on demand. Changeover steps are needed only for that task type — loading them always would waste context, and they're a procedure to follow, not an invariant to obey.</details>

**5.** The bad prompt "make the arm move faster" could produce unsafe code. Name two
things a good robotics prompt must add.
<details><summary>Answer</summary>Failure-mode requirements (what happens on fault/timeout/e-stop during the faster motion) and explicit constraint that the change stays inside the FSM contract (new state or guarded transition, never direct actuation).</details>

**6.** Your teammate says "all harness levels passed, ship it." What's missing for a
motion change?
<details><summary>Answer</summary>L4 — the human-gated real-cell check. Green machine checks prove behavior, not safety judgment. For anything that moves, a human with an e-stop in reach is part of the definition of done.</details>

**7.** Compare the three case studies: what is the *same* across ND01/ND02/ND03 agent
files, and what is genuinely different?
<details><summary>Answer</summary>Same: AGENTS.md anatomy, rule/skill/doc split, five-part prompts, L0–L4 harness, human gates for irreversible actions. Different: the contract being protected — serial lines, API schemas, or FSM transitions + safety invariants.</details>
