# ND02 — Agentic Workflow for Service Work

> Applies the core spine to ND02's domain: FastAPI services, React frontends, WebSocket
> streams, and the contract tests that keep an agent honest.

## What changes for services

The agent loop is the same, but the *contracts* differ from ND01's serial boundary:

| ND01 boundary | ND02 boundary |
|---|---|
| USB Serial/JTAG lines, DTR/RTS | HTTP routes, WebSocket frames, port ownership |
| `robotos_edge` SDK hides wire details | FastAPI route signatures + `pydantic` schemas are the public contract |
| `ImuStream.lost` must stay visible | REST↔WS state duplication is the classic agent trap |
| Replay CSV proves determinism | Contract tests (recorded fixtures, schema validation) prove it |

```text
               ┌────────────────────────────────────┐
               │ DEVICE                             │
               │ board telemetry                    │
               │ truth source                       │
               └──────────────────┬─────────────────┘
                                  │ serial frames
               ┌──────────────────┴─────────────────┐
               │ FastAPI SERVICE                    │
               │ :8000 - truth owner                │
               │ REST + WS + schema                 │
               └──────────────────┬─────────────────┘
                                  │ schema-validated
               ┌──────────────────┴─────────────────┐
               │ REACT UI                           │
               │ :5173 - renders                    │
               │ only, no truth                     │
               └────────────────────────────────────┘



```

## The service-specific agent files

### `AGENTS.md` must answer: "which layer owns this state?"

From Week 10 you know: exactly one owner per datum. Encode it:

```markdown
## State ownership (do not duplicate)
- Device truth: the board. Never fabricate sensor values in the service.
- Canonical state: FastAPI `/api/v1/state` response (computed server-side).
- UI state: React derives from the WS stream; it must not invent fields.
- Ports: backend 8000, Vite 5173. Check `netstat` before binding; never kill
  a process you did not start.
```

An agent that "helpfully" caches IMU data in React state now has an explicit rule
against it.

### Contract tests are your Hermes

For services, the highest-value harness level is **contract**: feed recorded frames
through the route handlers and assert the schema, not the implementation:

```yaml
# harness/checks/ws-frame-schema.yaml (concept)
- feed samples/ws_handshake.jsonl through /ws/telemetry
- assert every frame validates against TelemetryFrame schema
- assert sequence numbers are monotonic within a session
```

This catches the agent's most common service bug: *changing a response shape to make a
frontend test pass*, which silently breaks every other consumer.

### Port and process discipline

Services have a failure mode ND01 doesn't: **port squatting**. An agent that starts a
dev server, forgets it, and starts another gets `EADDRINUSE` — then "fixes" it by
killing a stranger's process. Put it in `AGENTS.md` and a rule:

> Before binding a port, check it is free. If occupied, report — never kill.

## Prompt craft for services

The Week 10 spec maps almost 1:1 onto the prompt. For a service task, the five parts
become:

1. **Goal** — the route/feature, e.g. "add `GET /api/v1/devices/{id}/history`"
2. **Context** — files: router, schema, existing tests; *and* the WS contract if
   related
3. **Constraints** — state ownership rules, port discipline, no new deps without asking
4. **Acceptance checks** — schema validation, contract test passes, `curl` example
5. **Report** — files changed, which check proves each constraint

Bad service prompts produce the classic agent failure: a working endpoint whose response
shape doesn't match the frontend's expectation — because the prompt never said the
frontend exists.

## Where Hermes fits

| Level | Service check |
|---|---|
| L0 static | `pnpm tsc --noEmit`, `ruff check`, schema files parse |
| L1 unit | pytest route tests, vitest component tests |
| L2 contract | WS frame schema validation, OpenAPI snapshot diff |
| L3 integration | boot server, hit `/health`, replay a session fixture |
| L4 human | real board stream, real browser session |

The OpenAPI snapshot diff deserves emphasis: if the agent changed a response shape, the
diff shows it in review before merge — verification as a *diff*, not a claim.
