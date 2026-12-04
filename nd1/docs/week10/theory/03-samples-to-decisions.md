# Theory 03 — From samples to decisions

[Week 10 index](../README.md) | Previous: [The SDK as a product](02-the-sdk-as-a-product.md) | Next: [Designing under constraints](04-designing-under-constraints.md)

## The embedded signal chain, as a system

Strip away the labs and the signal chain is a pipeline of *contracts about numbers*:

```
┌──────────────────────────────────────────────────────────────┐
│ sensors: acceleration (m/s^2) + gyro (rad/s)                 │
└───────────────────────────────┬──────────────────────────────┘
                                │ sampled at
                                ▼
┌──────────────────────────────────────────────────────────────┐
│ fixed-rate samples - 50 Hz, timestamped                      │
└───────────────────────────────┬──────────────────────────────┘
                                │ buffered into
                                ▼
┌──────────────────────────────────────────────────────────────┐
│ window of N samples - you choose N and the hop               │
└───────────────────────────────┬──────────────────────────────┘
                                │ shaped as
                                ▼
┌──────────────────────────────────────────────────────────────┐
│ window shape e.g. 100 x 6 = 2 s                              │
└───────────────────────────────┬──────────────────────────────┘
                                │ fed to
                                ▼
┌──────────────────────────────────────────────────────────────┐
│ features or raw window - contract: units, shape, rate        │
└───────────────────────────────┬──────────────────────────────┘
                                │ consumed by
                                ▼
┌──────────────────────────────────────────────────────────────┐
│ model inference - contract: .tflite in, scores out           │
└───────────────────────────────┬──────────────────────────────┘
                                │ shaped by
                                ▼
┌──────────────────────────────────────────────────────────────┐
│ scores + your policy - threshold, smoothing, FSM             │
└───────────────────────────────┬──────────────────────────────┘
                                │ drives
                                ▼
┌──────────────────────────────────────────────────────────────┐
│ decision -> display / log / action                           │
└──────────────────────────────────────────────────────────────┘
```

Every arrow is a place a design decision lives. The sensor-to-window part is physics and
firmware; the window-to-decision part is entirely yours.

## The numbers that constrain everything

| Parameter | Value | Who chose it | Consequence |
|---|---|---|---|
| Sample rate | 50 Hz | firmware/hardware | Nyquist 25 Hz; window length sets frequency resolution |
| Window | 100 samples = 2 s | model contract | latency floor ~2 s for a full window |
| Channels | 6 (ax..az, gx..gz) | model contract | normalization must match training |
| Model size | int8, < 25 KiB arena | MCU budget | quantization is not optional on-device |
| Display | 320×240 RGB565 | hardware | full frame = 150 KB; only dirty rects are cheap |

The deep point: **the model contract reaches backwards.** Choosing a 2 s window means your
dataset needed 2 s gestures, your live inference lags 2 s, and your UI must show "pending"
state honestly. Requirements flow upstream through the architecture — a design insight, not a
coding detail.

## PC inference vs MCU inference: same model, different system

```
PC path (weeks 08-09)                 MCU path (firmware)
SDK stream -> Python window           sensor -> firmware window
          -> .tflite (any size)                 -> .tflite int8 (< 25 KiB)
          -> scores (fast, spare RAM)           -> scores (tight arena)
          -> your policy -> screen via USB      -> policy maybe on-chip
```

Same contract (window → scores), radically different budgets. This is why the pipeline exports
*both* a `.tflite` for the PC/SDK path and C arrays (`model_data.cc`) for firmware: the model
contract is stable, the deployment target is not.

## Where YOUR design sits

Between "scores" and "action" is the application layer — and it is where most real systems are
won or lost:

- **Policy:** threshold alone? hysteresis? a state machine? (Week 09's FSM is the pattern.)
- **Timing:** infer every window? every Nth? on-demand? Each choice trades latency vs CPU vs
  battery.
- **Honesty:** show confidence, show `lost`, show "model unsure" — a dashboard that hides
  uncertainty teaches users to trust it wrongly.
- **Failure:** what does the tool do when the port disconnects mid-gesture? When `lost` spikes?
  When the model file is missing? Each is a designed behavior, not an accident.

An embedded engineer's instinct — "what happens when X fails?" — is exactly the systems-thinking
this week is about. The AI-era version: write those failure behaviors into the spec *before*
generating code, because generated code defaults to the happy path.

## Check yourself

1. A gesture model uses a 2 s window. What is the minimum latency between "user finishes the
   gesture" and "system can possibly know"?
2. Why does the pipeline export both `.tflite` and C arrays — what differs between the two
   deployment targets?
3. Name three failure behaviors a live IMU tool should specify up front.
