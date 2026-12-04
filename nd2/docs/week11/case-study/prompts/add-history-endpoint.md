# Prompt: add device history endpoint (GOOD example)

The five-part spec, applied to a service task.

---

**Goal:** add `GET /api/v1/devices/{device_id}/history?limit=50` returning the last N
telemetry frames for one device, oldest→newest.

**Context:** read `AGENTS.md`, `.agents/rules/api-contract.md`,
`server/app/routers/devices.py`, `server/app/models.py`, and
`shared/telemetry_frame.json` first. The React app will consume this — check how
`ui/src/api.ts` calls existing endpoints.

**Constraints:**
- Response items must validate against `shared/telemetry_frame.json` — no reshaping.
- State comes from the service's existing telemetry buffer; do not add a second store.
- Additive only: do not change any existing route or frame field.
- No new dependencies.

**Acceptance checks:**
- `pytest server/tests/test_contract.py -q` passes, including a new test asserting
  each history item validates against the shared schema.
- `curl http://127.0.0.1:8000/api/v1/devices/<id>/history?limit=5` returns 200 and
  an array ordered oldest→newest.
- OpenAPI snapshot regenerated via the documented flag; the diff is additive-only.

**Report:** files changed, which check proves each constraint, anything unverifiable.
