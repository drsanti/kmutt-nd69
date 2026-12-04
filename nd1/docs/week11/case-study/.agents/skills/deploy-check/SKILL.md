---
name: deploy-check
description: Verify a greenhouse-buddy release before it ships — checks the pinned
  robotos_edge wheel, requirements, replay determinism, and package metadata.
  Use when bumping versions, preparing a release, or auditing what students would install.
---

# Deploy check

Run before any release or version bump. Report each step's result verbatim.

## 1. Version consistency

- `pyproject.toml` version == `src/ghbuddy/__init__.py` `__version__` == git tag (if any).
- `requirements.txt` pins `robotos_edge==X.Y.Z` — exact version, no `>=`.

## 2. Wheel presence

- `dist/` contains exactly one `robotos_edge` wheel for this platform
  (`win_amd64` on Windows, `macosx_11_0_arm64` on macOS).
- No `.py` sources of `robotos_edge` internals (`wire.py`, `kws_common.py`, `robotos_edge/`)
  anywhere under `src/` or `dist/` — compiled wheel only.

## 3. Functional smoke (offline)

```bash
python -m ghbuddy status --replay samples/demo.csv
python -m ghbuddy record --replay samples/demo.csv -o /tmp/out.csv
```

Both must succeed with no board attached. `record` output must be byte-identical across two
runs (replay determinism).

## 4. Report

Print a table: check | command | result | evidence (exit code / diff / file hash).
End with `DEPLOY-CHECK: PASS` or `DEPLOY-CHECK: FAIL (<first failing check>)`.
