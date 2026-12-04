# Theory 02 — The SDK as a product

[Week 10 index](../README.md) | Previous: [The device boundary](01-the-device-boundary.md) | Next: [From samples to decisions](03-samples-to-decisions.md)

## You did not install a script — you installed a product

`robotos_edge` arrives as a compiled wheel. That single fact tells you it was designed like a
product, not a homework script:

- **One artifact, many entry points.** The same wheel provides the `robotos`, `robotos-kws` and
  `robotos-edge` CLIs *and* the importable `robotos_edge` library. CLI and library share one
  implementation — so a bug fix helps both.
- **Compiled, not source.** Cython wheels hide the implementation. You get the API contract
  (`ImuStream`, `Display`, the CLI surface) without being able to depend on internals that might
  change.
- **Versioned and distributed.** `pip install -U --no-index -f ../dist robotos_edge` is a
  release pipeline: the `dist/` folder is the artifact store, `requirements.txt` is the bill of
  materials, and `publish_to_students.py` is the release manager.

Treat it that way: the SDK is a dependency with a version, a changelog and a compatibility
promise — not a folder of code you own.

## The CLI is a product surface too

The `robotos` command set — `detect`, `devices`, `flash-firmware`, `check-imu`, `check-board` —
is an interface designed for *humans and scripts both*:

- `robotos detect` answers "what is plugged in?" in one line — a machine-readable-ish answer a
  human can read.
- `robotos flash-firmware --board ws28p` encodes a safety rule in its interface: the `--board`
  flag exists *because* auto-detect alone was dangerous (it would flash IMU firmware onto a mic
  board). **The interface carries the lesson.**
- Subcommand separation (`robotos` for hardware, `robotos-kws` for ML) is information
  architecture: a user discovers capabilities by which binary they typed.

When you build your own tool (Week 11 workshop), its CLI deserves the same care: commands named
for what they do, flags for the footguns, output that is readable by humans and parseable by
scripts.

## Versioning is a contract across time

The wheel filename pins everything: `robotos_edge-0.2.9-cp311-cp311-win_amd64.whl` says the
version, the Python ABI and the platform. `pip install -U` exists because students kept stale
versions — a reminder that **a version number is a promise about behavior**, and floating
installs break reproducibility.

Two rules fall out for your own tools:

1. **Pin what you depend on.** `requirements.txt` with `robotos_edge==0.2.9` (or the wheel
   filename) means "I tested against this". "Latest" means "I hope".
2. **Bump deliberately.** When the SDK changes, the pipeline rebuilds *all three tracks* — a
   reminder that your tool is downstream of a contract someone else versions.

## Library vs CLI: two faces of one contract

```
┌──────────────────────────────────────────────────────────────────┐
│ ONE WHEEL, TWO FACES - robotos_edge 0.2.9                        │
│                                                                  │
│ import robotos_edge            CLI: robotos / robotos-kws /      │
│ ImuStream, Display,           robotos-edge                       │
│ collect/train/evaluate        same implementation underneath     │
│                                                                  │
│ wire protocol - framing - DSP - ML - model files                 │
└──────────────────────────────────────────────────────────────────┘
```

The CLI is a *thin, curated* face over the library — it exposes the safe, common paths
(`check-imu` does the right serial line states for you). The library is the *full* face for
programs. Both are contracts; neither exposes the wire.

## What this means for your code

- Import the library; do not vendor or copy its internals (the repo rules forbid copying
  `wire.py`-style modules into student dirs for exactly this reason).
- Depend on the documented API surface — if you need something it does not expose, that is a
  feature request against the SDK's contract, not something to monkey-patch around.
- Your tool will be distributed the same way someday: a wheel or npm package, a version, a
  `requirements.txt`. Design it like the product it will become.

## Check yourself

1. Why does `flash-firmware` require `--board` instead of just flashing whatever it finds?
2. What does the wheel filename tell you that `pip install robotos_edge` alone does not?
3. A lab script "temporarily" parses IMU frames itself to get a field the SDK does not expose.
   Which contract is it breaking, and what is the right fix?
