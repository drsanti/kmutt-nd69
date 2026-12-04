# Week 10 Self-Check — ND01

![track](https://img.shields.io/badge/track-ND01-0e7490?style=flat-square)
![week](https://img.shields.io/badge/week-10-334155?style=flat-square)
![kind](https://img.shields.io/badge/kind-self--check-2e8b57?style=flat-square)

[Week 10 index](README.md)

For you, not for a grade: try each question in your head or on paper, then open **Answer** to check.

**1.** Your script opens the serial port with `serial.Serial(port, 921600)` and streams "fine" —
until the board reboots every few minutes. Which layer owns the fix, and what is the fix?
<details><summary>Answer</summary>The SDK layer: use `robotos_edge`'s stream (or the documented line states `rts=False, dtr=True` set before `open()`). The raw constructor asserts both lines and resets the ESP32-S3's USB Serial/JTAG. Apps never own the wire.</details>

**2.** The wire protocol versions from v2 to v3. Which components must change, and which must not?
<details><summary>Answer</summary>Firmware (emits v3) and SDK (speaks v3) change. Applications keep working because they only see typed samples — that is the point of the boundary.</details>

**3.** Why ship `robotos_edge` as a compiled wheel with both a CLI and an importable library?
<details><summary>Answer</summary>One implementation, two curated faces: CLI for humans/scripts, library for programs. Compiling hides internals so consumers depend on the API contract, not on implementation that may change.</details>

**4.** A gesture model uses a 100×6 window at 50 Hz. What is the model's input contract, and what
decision does it force on your application?
<details><summary>Answer</summary>Input = 2 s × 6 channels, normalized units, ~50 Hz. Your app must buffer a full window before inferring — so minimum decision latency is ~2 s and you must handle partial/pending states honestly.</details>

**5.** `--replay` exists so labs run without a board. Name two *other* benefits it creates.
<details><summary>Answer</summary>Testability (record once, replay deterministically — CI-friendly) and demonstration/reproducibility (share a recording, everyone sees the same data).</details>

**6.** An AI agent generates a tool that streams IMU data and "just works" in your demo. List three
things the spec should have pinned down that the demo probably did not verify.
<details><summary>Answer</summary>Any of: behavior on disconnect/reconnect, handling of `lost` samples, `--replay` offline mode, pinned SDK version, draw-command budget for screen updates, behavior when the model file is missing.</details>

**7.** Why is "the human owns the spec" the correct division of labor in the AI-code era?
<details><summary>Answer</summary>AI collapses the cost of producing code, not the cost of knowing what correct means. Constraints (50 Hz, <25 KiB, never assert RTS) are empirical and live in specs/ADRs; generated code defaults to the happy path unless the spec names the failures.</details>
