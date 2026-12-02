---
name: comma4-openpilot-baseline
description: >-
  Comma four hardware specifications, openpilot 0.9.8-0.11.2 architecture
  (tinygrad, Qualcomm ISP offload, 880M chestnut-class models, USB 3 frame
  streaming), MADS lateral-only control, mapd offline OpenStreetMap tiles,
  Desire vectors, panda ISO 11270 safety, and fork selection (sunnypilot,
  FrogPilot, zoompilot, StarPilot).
---

# Comma Four & Openpilot Baseline

<p align="center">
  <img src="../../../Media/tracks/track-hardware-usb3.svg" alt="Comma Four + Jetson Orin NX 16GB Single-Cable USB 3 Architecture" width="100%">
</p>

> **Navigation:** [← Hardware & Openpilot Track README](../README.md) · [↑ All Skill Tracks](../../README.md) · [🏠 Repo Home](../../../README.md)

Use this skill for Setup 1 (standalone comma four), fork selection, MADS lateral-only configuration, `mapd` offline navigation, and interfacing with openpilot's `msgq`/Cereal, `modeld`, `plannerd`, `controlsd`, and `opendbc/safety/`.

## Reference Manual
- [`../../../docs/01_HARDWARE_AND_OPENPILOT_BASELINE.md`](../../../docs/01_HARDWARE_AND_OPENPILOT_BASELINE.md)

## Comma Four Hardware Facts
- **SoC / GPU:** Qualcomm Snapdragon 845 MAX (Adreno 630 GPU, ~29.9 GB/s peak internal bandwidth — ~9.6× lower than desktop RX 9060).
- **Cameras:** Dual forward road cameras (wide ~120° FOV + narrow long-range, OX03C10 2.5 MP 1920×1280 140 dB HDR) + 1 interior IR driver-monitoring camera. Strictly forward-looking; **not** a matched wide-angle binocular stereo pair.
- **Ports:** OBD-C (native CAN FD via SPI-connected integrated Red Panda) + auxiliary USB 3.1 Gen 2 port (supports 700 MB/s bulk DMA streaming / JetLink).
- **Storage & Sensors:** 128 GB (~10 hrs rolling `rlog.zst` + `fcamera.hevc` + `ecamera.hevc`), IMU, high-precision GPS (`locationd` PoseKalman), LTE, Wi-Fi.

## Openpilot 0.9.8 → 0.11.2 Milestones
- **0.9.8:** `tinygrad` replaced SNPE/thneed; Qualcomm ISP processes both road cameras in 0.1 ms (−10 ms latency, −500 mW).
- **0.10.0–0.11.2:** Shifted from pure behavioral cloning to world-model RL; 0.11.2 introduced **880M-parameter** chestnut-class models (~15× params, ~55× compute of 0.11.1) and USB 3 full-frame road camera copying (PR `#38684`).
- **ONNX Artifact Note:** Commits after openpilot `#38930` often ship only `.pkl` tinygrad binaries; use `zoompilot/jetlink-model-index` to match `.pkl` tensor fingerprints back to ONNX models.

## Fork Selection for Lateral-Only + Navigation
| Fork | Lateral-Only | Offline Maps / Nav | External Compute |
|---|---|---|---|
| **sunnypilot** (`release.sunnypilot.ai`) | MADS + NNLC | `@pfeiferj` `mapd` (SLA, MTSC) | 80+ on-device models |
| **FrogPilot** | Always-On Lateral | Nav/map toggles & UI switcher | FrogPilot-Resources hub |
| **zoompilot** (`zoompilot/main`) | MADS + 7–9 band Speed-Dependent Self-Tune | `mapd` (`map_ways.py`) | Native **JetLink** USB 3 client |
| **StarPilot** | Community openpilot features | Galaxy UI management | Native JetLink protocol 3 + Chestnut |

## Control & Safety Interfaces
- **`Desire` Vector:** 100-value input (5 s maneuver intent) into `modeld` — preferred injection point for high-level navigation decisions.
- **`controlsd` (100 Hz) + Red Panda (`opendbc/safety/`):** Enforces ISO 11270 / ISO 15622 steering torque ceilings, ramp rates, driver overrides, and watchdogs (0.9 s per 1 m max lateral actuation). **Never weaken or bypass.**
