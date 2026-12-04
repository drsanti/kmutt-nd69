# Week 11 Self-Check — ND02

![track](https://img.shields.io/badge/track-ND02-1d4ed8?style=flat-square)
![week](https://img.shields.io/badge/week-11-334155?style=flat-square)
![kind](https://img.shields.io/badge/kind-self--check-2e8b57?style=flat-square)

[Week 11 index](README.md)

For you, not for a grade: try each question, then open **Answer** to check.

**1.** In `fleetboard`, why must the React UI never compute telemetry fields itself?
<details><summary>Answer</summary>State ownership: the FastAPI service is the only source of device truth. If the UI computes fields, two layers can disagree about the same datum — the Week 10 "one owner per fact" rule applied to services.</details>

**2.** An agent "fixes" a failing frontend test by renaming a WS frame field. Which
three artifacts now disagree, and which harness check catches it?
<details><summary>Answer</summary>`shared/telemetry_frame.json`, the contract test, and every consumer. The `ws-frame-schema` replay check fails because frames no longer validate — and the `api-contract` rule forbids the rename outright.</details>

**3.** Why is the OpenAPI snapshot diff called "verification as a diff, not a claim"?
<details><summary>Answer</summary>It doesn't ask the agent whether the API changed — it shows the human reviewer exactly what changed. Reshaping a response becomes visible in review instead of hiding inside a green test run.</details>

**4.** The `ws-debug` skill starts by checking `/api/v1/health`, not the frontend.
Why that order?
<details><summary>Answer</summary>Cheap upstream checks first: if the service or device layer is broken, UI debugging is wasted effort. The skill encodes the layered diagnosis order — contract before consumer.</details>

**5.** `pnpm dev` prints `localhost:5174` instead of 5173. What does AGENTS.md tell
the agent to do — and why is killing the squatter wrong?
<details><summary>Answer</summary>Check the printed URL and use it; never kill a process you didn't start. Port squatting is a shared-machine hazard — the "fix" could destroy a classmate's server.</details>

**6.** Which harness level would catch "the agent added a field to a WS frame and
updated the schema but forgot the frontend types"? Explain.
<details><summary>Answer</summary>L0 static — `tsc --noEmit` fails because the generated TS types no longer match usage. This is why static checks run first: cheapest signal, earliest.</details>

**7.** Compare ND01's `serial-safety` rule with ND02's `api-contract` rule. What is
the common shape?
<details><summary>Answer</summary>Both encode a boundary contract that code alone can't enforce: "don't touch the wire details / don't reshape the schema." The rule exists because the constraint comes from measurement and consumers, not from what the compiler can check.</details>
