# Prompt: fix-lost-samples (BAD example — annotated)

This prompt looks reasonable and produces a plausible wrong fix. Keep it as the counter-example
to `add-replay-flag.md`.

---

```text
fix the lost samples bug in ghbuddy, it's dropping data sometimes
```

## Why this fails

| Missing part | What goes wrong |
|---|---|
| No goal | agent guesses "fix" = suppress the `lost` counter or retry forever |
| No context pointers | agent reads whatever it finds first, maybe the wrong layer |
| No constraints | agent may open the serial port directly "to get the raw count" — violating the SDK boundary and the DTR/RTS contract |
| No acceptance checks | "fixed" is unfalsifiable; agent reports success on the happy path |
| No report spec | you cannot tell what it changed or how it verified |

## The same task, done right

Rewrite it using the five-part structure from `add-replay-flag.md`: name the symptom
(`ImuStream.lost` increments during USB-busy replay), point at the stream layer, forbid raw
serial, and require the determinism + `lost`-count checks as acceptance criteria.
