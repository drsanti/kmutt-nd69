# Theory 01 — The device boundary

[Week 10 index](../README.md) | [Core foundations](../README.md) | Next: [The SDK as a product](02-the-sdk-as-a-product.md)

For ND01 the most important boundary in the whole system is the one you cannot see: **between
the host and the chip**. Everything below it — USB lines, frames, checksums, timing — exists so
that everything above it can pretend none of it exists.

## What lives on the device

The ESP32-S3 runs `robotos-fw`, a firmware whose whole job is to be a *good neighbor* to the
sensors and a *simple servant* to the host:

- **Sample on time.** The IMU is read at a fixed 50 Hz; audio is captured in frames; nothing is
  allowed to jitter the schedule.
- **Frame honestly.** Each reading is packed with a sequence number, a timestamp and a checksum,
  so the host can detect loss and corruption instead of trusting silence.
- **Draw pixels.** The touchscreen is a memory-mapped grid; the firmware exposes drawing
  commands, not a GUI framework.
- **Refuse gracefully.** A malformed frame is dropped, not crashed on; a missing sensor reads
  as "no data", not as garbage.

Notice what the firmware does **not** do: it does not know what a gesture *means*, which model
is loaded, or what your dashboard looks like. That ignorance is the design.

## The wire is a contract too

Between firmware and SDK sits the binary protocol (v3): fixed-size headers, typed payloads,
sequence numbers, checksums. It is a contract in the purest sense — both sides were written
against it, and both can be tested against it without the other present.

```text
┌──────────────────────┐         ┌──────────────────────┐
│   robotos-fw         │         │   robotos_edge       │
│   (ESP32-S3)         │         │   (host SDK)         │
│                      │         │                      │
│  knows: bytes,       │  frames │  knows: bytes,       │
│  timing, pixels      │ ──────► │  timing, reconnect   │
│                      │         │                      │
│  does NOT know:      │         │  does NOT know:      │
│  Python, models, UI  │         │  gestures, UI, WHY   │
└──────────────────────┘         └──────────────────────┘
```

When the protocol versioned to v3, the change was contained: firmware emitted v3, the SDK spoke
v3, and every application above kept working untouched. That is what a boundary buys.

## The DTR/RTS lesson: contracts are discovered, not declared

The serial rules in AGENTS.md — `rts=False, dtr=True`, never the PySerial default — are the
perfect case study in this chapter. The USB Serial/JTAG peripheral on the ESP32-S3 resets the
chip in response to line states, and the *measured* behavior (DTR low → reboot after ~4 s; DTR
high + RTS low → stable stream) is now a rule.

Three design lessons:

1. **The contract includes the physical layer.** "Open a serial port" is not one operation; on
   this hardware it is a sequence of line states with timing consequences. The SDK hides this —
   which is exactly why you must never bypass it with a raw `serial.Serial(port, baud)`.
2. **Some contracts are empirical.** No datasheet fully described the 4-second reboot; it was
   measured on a real board. Good interface docs record *observed* behavior, including the
   unexplained ("the 4 s delay is not explained by the documented reset trigger").
3. **Bypass is the enemy.** Every "shortcut" that opens the port directly re-imports all the
   problems the SDK already solved — resets, buffering, framing. The boundary exists because
   someone already paid for the knowledge.

## Who owns the boundary

| Side | Owns | You interact via |
|---|---|---|
| Firmware | sampling, framing, display, sensors | `robotos flash-firmware`, `check-imu` |
| Wire protocol | byte layout, versioning | nothing — it is invisible by design |
| SDK | line states, framing, reconnect, typed samples | `ImuStream`, `Display`, CLI commands |

For an embedded engineer the design question is never "should I touch the wire?" — it is "is the
contract above me strong enough for what I want to build?" If yes, build. If no, the fix belongs
in the SDK or firmware, proposed as a change to *their* contract, not hacked around in your app.

## Check yourself

1. Why does the firmware refuse to know what a "gesture" is?
2. A teammate's script uses `serial.Serial(port, 921600)` directly and works "most of the time".
   What is intermittently breaking, and which layer should fix it?
3. The protocol went v2 → v3. Which files *should* have changed, and which should not have needed
   to?
