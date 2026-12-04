---
name: ws-debug
description: Diagnose a broken or stale WebSocket telemetry stream in fleetboard — use when frames stop, look stale, or schema validation fails.
---

# WS debug procedure

Goal: determine *which side* of the contract broke — producer, schema, or consumer.

## Steps

1. **Is the socket alive?** Check `GET /api/v1/health` returns `{"ok": true}` and the
   device list is non-empty. If health fails, the problem is upstream of the UI —
   stop here and report; do not touch the frontend.
2. **Capture frames.** Run the harness replay fixture:
   `pytest server/tests/test_ws_replay.py -q` feeds `samples/ws_session.jsonl`
   through the real handler. If replay passes, the contract is intact and the bug
   is live-data or timing.
3. **Schema-check live frames.** Pipe a short live capture through the validator:
   every frame must match `shared/telemetry_frame.json`. Report the first
   non-conforming frame verbatim.
4. **Check sequence numbers.** Within one WS session, `seq` must be monotonic.
   Gaps mean dropped frames upstream; repeats mean a reconnect without reset.
5. **Frontend last.** Only after steps 1–4 pass, look at the React subscriber —
   and remember it must not be inventing fields (see AGENTS.md state ownership).

## Report format

Which step failed, the evidence (frame dump / pytest output / health response),
and the layer you believe owns the bug. Never report "fixed" without the failing
check now passing.
