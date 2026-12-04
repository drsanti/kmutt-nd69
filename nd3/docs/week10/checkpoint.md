# Week 10 Self-Check — ND03

![track](https://img.shields.io/badge/track-ND03-6d28d9?style=flat-square)
![week](https://img.shields.io/badge/week-10-334155?style=flat-square)
![kind](https://img.shields.io/badge/kind-self--check-2e8b57?style=flat-square)

[Week 10 index](README.md)

For you, not for a grade: try each question in your head or on paper, then open **Answer** to check.

**1.** Place MEASURE / ESTIMATE / DECIDE / ACT on the Week 09 digital-twin cell, and name the
contract at each arrow.
<details><summary>Answer</summary>MEASURE = IMU stream via robotos_edge (samples, timestamps, lost); ESTIMATE = 100×6 window → .tflite scores (shape, units, rate); DECIDE = FSM RUN→PICK→CARRY→RETURN + guards (your policy); ACT = display commands within draw budget (SDK contract).</details>

**2.** Why is "AI detected a gesture" not sufficient authorization to move a machine?
<details><summary>Answer</summary>The model outputs a statistical opinion about a past window; motion needs a present-tense guarantee. The FSM adds deterministic guards — current state, relevance, interlocks, overrides — that an opinion alone cannot provide.</details>

**3.** List the three properties that make an emergency stop real rather than decorative.
<details><summary>Answer</summary>(1) reachable from every state with no precondition; (2) independent — not routed through model, SDK reconnect, or PC liveness; (3) recovery is a deliberate explicit reset to a known state, not "detections stopped."</details>

**4.** A digital twin and its machine must never disagree. What architectural choice makes that
impossible by construction?
<details><summary>Answer</summary>One shared state object read by both the behavior logic and the drawing — the twin is a view of the same state, not a second copy that can drift.</details>

**5.** Why is `pos += v * dt` correct animation but `pos += 2` per frame wrong?
<details><summary>Answer</summary>px/s × seconds is frame-rate independent — the motion speed is a physical quantity. px/frame ties speed to refresh rate; drop to 20 fps and the machine moves at half speed.</details>

**6.** Your spec says the cell must "stop safely on any fault". Name three faults and the state
each must reach.
<details><summary>Answer</summary>e.g. port loss → SAFE/STALE; stale telemetry (>500 ms) → treat inputs as absent; model file missing → FSM continues on manual inputs; any → E-STOP latched until explicit reset.</details>

**7.** An AI agent generates a working cell demo. What is the single most dangerous thing it
likely did *not* specify — and how do you check for it?
<details><summary>Answer</summary>Defined behavior on the paths the demo never exercised: illegal state combinations, e-stop during every state, stale/disconnected telemetry, missing model. Check by enumerating states × faults against the spec's transition table — not by watching the demo.</details>
