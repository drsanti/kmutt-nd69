# Rule: serial-safety — the wire is not yours

Scope: applies whenever a task touches serial ports, board communication, or `robotos_edge`
streaming code in this repo.

## The contract

- All board communication goes through `robotos_edge` (`ImuStream`, `Display`, CLI helpers).
  Application code never sees bytes, frames, or line states.
- If `robotos_edge` does not expose what you need, that is a feature request against the SDK —
  not a reason to open the port yourself.

## Why (measured on real hardware)

The ESP32-S3 USB Serial/JTAG resets the chip on certain DTR/RTS line states:

- DTR low while open -> board reboots ~4 s later, then every command fails.
- PySerial's default constructor asserts both lines on open -> immediate reset.
- Safe pattern (already inside the SDK): `rts=False, dtr=True` set *before* `open()`.

## Verification

After any change near board I/O, run:

```bash
python -m ghbuddy status --replay samples/demo.csv   # must not touch hardware
python -m pytest tests/ -q -k serial
```

If a test or command opens a port without `--replay`, the change is wrong — fix the layer,
not the test.
