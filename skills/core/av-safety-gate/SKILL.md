---
name: av-safety-gate
description: >-
  Enforce the mandatory 4-Gate Pre-Road Validation Protocol, panda ISO 11270 /
  ISO 15622 safety invariants, MADS lateral-only boundaries, sub-1-second USB 3
  fail-safe drills, and Frenetix kinematic feasibility checks before any model
  or bridge touches a public road.
---

# AV Safety Gate — Mandatory 4-Gate Pre-Road Validation Protocol

<p align="center">
  <img src="../../../Media/charts/flow-4-safety-gates.svg" alt="Mandatory 4-Gate Pre-Road Safety Validation Protocol" width="100%">
</p>

> **Navigation:** [← Core Track README](../README.md) · [↑ All Skill Tracks](../../README.md) · [🏠 Repo Home](../../../README.md)

No fine-tuned ONNX policy, external neural planner, or Jetson Orin NX navigation loop may be driven on a public road until it passes **all 4 gates sequentially**.

## Reference Manuals
- [`../../../docs/00_MASTER_GUIDELINES.md`](../../../docs/00_MASTER_GUIDELINES.md)
- [`../../../docs/05_DESIGN_AND_TRAINING_PIPELINE.md`](../../../docs/05_DESIGN_AND_TRAINING_PIPELINE.md)
- [`../../../docs/11_AV_ENGINEERING_MASTERY_AND_POSTMORTEMS.md`](../../../docs/11_AV_ENGINEERING_MASTERY_AND_POSTMORTEMS.md) (V-Model MIL→HIL→VIL, ISO 26262 / SOTIF / UL 4600 / RSS & forensic crash post-mortems)

## Why This Protocol Is Mandatory
- Late-2026 evaluations prove a severe **open-loop vs. closed-loop reality gap**: models achieving **88.6–91.7 EPDMS** on non-reactive NAVSIM v2 drop to **9–68% turn pass rates** in closed-loop simulators due to covariate shift and compounding steering errors.
- Openpilot remains a supervised Level 2 ADAS under active federal scrutiny (September 2026 NHTSA investigation into comma.ai).

## The 4 Sequential Validation Gates

### Gate 1 — Offline Shadow Replay (Workstation / Laptop)
- Run the candidate policy/stack offline against held-out local `rlog.zst` + `fcamera.hevc` + `ecamera.hevc` drives.
- Compare 1 s and 2 s lateral trajectory error against human steering and stock openpilot (`compare_models.py`).
- **Pass Criteria:** Lower or equal lateral error, zero oscillatory curvature spikes, no NaN/Inf outputs.

### Gate 2 — Closed-Loop Simulation
- Stress-test turns, forks, lane changes, and covariate-shift recovery in at least one closed-loop simulator:
  - **CARLA** (`openpilot/tools/sim`)
  - **CommonRoad** (`TUM-AVS/Frenetix-Motion-Planner` multi-agent sim)
  - **NVIDIA AlpaSim** (`NVlabs/alpasim`)
- **Pass Criteria:** Stable closed-loop turn completion and off-center recovery without lane departure or kinematic infeasibility.

### Gate 3 — On-Car Shadow Telemetry (Read-Only)
- Drive with the Jetson Orin NX plugged in over USB 3 while **stock openpilot or manual human steering** controls the car (external commands logged only, not actuated).
- Log and inspect:
  1. End-to-end USB 3 round-trip latency (p50 / p95 / p99).
  2. USB 3 frame drop count and disconnect events.
  3. Jetson Orin NX temperatures and throttling under **40 W MAXN SUPER vs. 25 W** cabin heat.
  4. TUM Frenetix kinematic feasibility rejection rate.
- **Pass Criteria:** Stable target frame rate, zero unhandled USB drops, safe thermal headroom, low Frenetix rejection rate on nominal roads.

### Gate 4 — Hardware Safety & Fail-Safe Drill (Empty Lot / Closed Course)
- Confirm `opendbc/safety/` (Red Panda ISO 11270 torque ceiling, ramp rate, override detection, 0.9 s / 1 m lateral bound) and IR driver monitoring are **100% unmodified**.
- Confirm **MADS** / Always-On Lateral is active with openpilot longitudinal **disabled**.
- **Physical Disconnect Drill:** While engaged at low speed in an empty lot, physically unplug the USB 3 cable between comma four and Jetson.
- **Pass Criteria:** Immediate `TAKE CONTROL` alert and seamless fallback to the comma four's on-device small model in **`< 1.0 s`**.

## Program-Level Safety Case & Post-Collision Hardening
For fleet/L4 deployments, anchor these 4 operational gates inside the full V-Model (`MIL → SIL → PIL → HIL → VIL`) and interlocking **ISO 26262 + ISO 21448 (SOTIF) + ISO 34503 (ODD) + ANSI/UL 4600 (live SPIs) + RSS** workflow documented in [`av-safety-standards-and-vmodel`](../../foundations-and-forensics/av-safety-standards-and-vmodel/SKILL.md) and [`av-failure-postmortems-and-invariants`](../../foundations-and-forensics/av-failure-postmortems-and-invariants/SKILL.md).
