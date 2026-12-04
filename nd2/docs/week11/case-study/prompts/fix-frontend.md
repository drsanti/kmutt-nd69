# Prompt: fix-the-frontend (BAD example — annotated)

```text
the dashboard telemetry looks wrong, fix it so it updates properly
```

## Why this fails

| Missing part | What goes wrong |
|---|---|
| No goal | "updates properly" is undefined — agent guesses at refresh rate, polling, or state shape |
| No context | agent doesn't know a WS stream exists; may add polling that fights the socket |
| No constraints | may "fix" it by having React compute fields the schema doesn't guarantee — violating state ownership |
| No checks | nothing proves frames still validate against `shared/telemetry_frame.json` |
| No report | you can't tell whether it changed UI, backend, or both |

## The same task, done right

A good version names the symptom precisely ("WS frames arrive but the list doesn't
re-render after reconnect"), points at `ui/src/telemetry.ts` + the WS hook, forbids
changing the backend contract, and requires: replay fixture still passes, `tsc
--noEmit` clean, and a manual check that reconnect re-subscribes.
