---
description: API and WebSocket response shapes are frozen contracts
---

# API contract rule

`/api/v1` responses and `/ws/telemetry` frames are **contracts consumed by the UI,
by classmates' tools, and by recorded fixtures**. Changing a field name, type, or
envelope shape is a breaking change even if all current callers happen to still work.

## Rules

1. New fields are additive only (new key, never rename/remove).
2. Any contract change must update `shared/` schema + contract tests + the
   OpenAPI snapshot in the **same commit**, and say so in the PR description.
3. Never "fix" a frontend by loosening the backend schema. Fix the schema in
   `shared/` and regenerate — both sides move together.
4. If a consumer needs a shape the contract doesn't have, propose an additive
   field; do not fork a private endpoint.

## Why this exists

In Week 10 you saw the same principle at the serial layer: the wire format is a
contract. REST/WS is the same boundary, one layer up. Agents are especially prone
to violating this because "make the failing test pass" often means silently
reshaping a response.
