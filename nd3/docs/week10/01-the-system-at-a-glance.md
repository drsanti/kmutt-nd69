# 01 — The system at a glance

[Week 10 index](README.md) | [Next: Layers and contracts](02-layers-and-contracts.md)

## Why a map first

Over nine weeks you did not build nine separate exercises. You built **one system**, one piece at
a time: a sensor, a firmware image, a wire protocol, two SDKs, a model pipeline, a web service and
a screen. Each lab worked because the layers underneath it already existed and held their
contracts.

This chapter is the map. Every later chapter — and every design you will make — is a walk on this
map.

## The whole system

```
┌──────────────────────────────────────────────────────────────────┐
│ THE WORLD - motion, sound, light, tilt, voice                    │
└─────────────────────────────────┬────────────────────────────────┘
                                  │ measured by
                                  ▼
┌──────────────────────────────────────────────────────────────────┐
│ DEVICE - ESP32-S3 running robotos-fw                             │
│ inputs: IMU 50 Hz - mic 16 kHz                                   │
│ outputs: 320x240 touchscreen - stack light - telemetry           │
└─────────────────────────────────┬────────────────────────────────┘
                                  │ USB serial - protocol v3
                                  ▼
┌──────────────────────────────────────────────────────────────────┐
│ SDK - the vendor libraries you build on                          │
│ robotos_edge (Python wheel: CLI + library)                       │
│ robotos-board (TypeScript: IMU, display, gesture)                │
└─────────────────────────────────┬────────────────────────────────┘
                                  │ Python / TS APIs, streams
                                  ▼
┌──────────────────────────────────────────────────────────────────┐
│ APPLICATION - the programs you write and run                     │
│ CLI tools - FastAPI :8000 - React :5173 - lab scripts            │
└──────────────────────────────────────────────────────────────────┘
```

Beside the live path sits the **model lifecycle**, which runs offline on the PC and produces the
`.tflite` files the applications load:

```
┌──────────────────────────────────────────────────────────────────┐
│ MODEL LIFECYCLE (offline, on the PC)                             │
│ collect -> window/features -> train -> quantize int8 -> export   │
│ -> verify -> deploy: SDK inference, or C arrays in firmware      │
└──────────────────────────────────────────────────────────────────┘
```

## What each layer owns

| Layer | What it is | Where you touched it | Who should change it |
|---|---|---|---|
| World | Physics: acceleration, sound pressure, light | Everywhere — it is the input | Nobody; you design *for* it |
| Device | ESP32-S3 + `robotos-fw`: sampling, framing, display | `robotos flash-firmware`, `check-imu`, screen labs | Firmware team (rarely you) |
| Wire | Serial frames, protocol v3, checksums, seq numbers | Implicitly, in every SDK call | SDK/firmware authors — **never** app code |
| SDK | `robotos_edge`, `robotos-board`: typed API over the wire | `pip install`, `npm install`, every lab script | SDK authors; you consume it |
| Application | Your scripts, services, UIs, future tools | Weeks 08–09 labs, Week 11 workshop | **You** — this is your layer |
| Model | Trained `.tflite` + the contract of what it expects | `collect → train → evaluate → export` | You design the data; the pipeline trains |

The rule that makes the whole thing maintainable: **code only talks to the layer directly
beneath it.** Your application never parses serial bytes; the SDK never knows what a "gesture"
means; the model never knows a USB port exists.

## Which week built which layer

| Week | What it added to the map |
|---|---|
| 01–03 | The device: board hardware, ESP-IDF, first firmware |
| 06–07 | The theory: sensors → DSP → TinyML foundations (shared chapters) |
| 08 | The model lifecycle end-to-end: collect → train → quantize → export → verify |
| 09 | The application layer made visible: plots, live screen, model decisions on the display |
| 10 | This map — and how to design on it |
| 11 | On-site workshop: you build a tool on the application layer |

## Two paths through the system

Notice there are **two** flows, and confusing them is the most common design mistake:

- **Live path** (top to bottom): the world is measured *now*, streamed *now*, decided *now*,
  drawn *now*. Latency matters in milliseconds.
- **Model path** (offline loop): data is collected *once*, turned into a model *once*, and the
  model is *deployed* into the live path. Quality matters, latency does not.

A good design names which path each component serves. A training script has no business inside
an inference loop; a live dashboard has no business parsing WAV files.

## Check yourself

1. Your script calls `robotos check-imu`. Which layers does that command pass through?
2. A student wants their tool to "detect shakes". Which layer should contain the shake
   detector — and why not the firmware layer?
3. The `.tflite` file moves from the model path into the live path. Through which interface
   does it cross?
