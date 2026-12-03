---
name: av-architecture-review
description: >-
  Audit and stress-test any autonomous driving system architecture, model
  selection, or edge compute plan against the 7 safety invariants, Jetson Orin
  NX 16GB memory/thermal budgets, camera geometry limits, licensing boundaries,
  and production industry lessons.
---

# AV Architecture Review

<p align="center">
  <img src="../../../Media/charts/arch-dual-loop-comma4.svg" alt="Dual-Loop Reference Architecture Audit Baseline" width="100%">
</p>

> **Navigation:** [← Core Track README](../README.md) · [↑ All Skill Tracks](../../README.md) · [🏠 Repo Home](../../../README.md)

Use this skill whenever reviewing a proposed autonomous driving stack, hardware BOM, model deployment plan, or openpilot integration.

## Reference Manuals
- [`../../../docs/00_MASTER_GUIDELINES.md`](../../../docs/00_MASTER_GUIDELINES.md)
- [`../../../docs/01_HARDWARE_AND_OPENPILOT_BASELINE.md`](../../../docs/01_HARDWARE_AND_OPENPILOT_BASELINE.md)
- [`../../../docs/02_FRONTIER_MODELS_AND_BENCHMARKS.md`](../../../docs/02_FRONTIER_MODELS_AND_BENCHMARKS.md)
- [`../../../docs/11_AV_ENGINEERING_MASTERY_AND_POSTMORTEMS.md`](../../../docs/11_AV_ENGINEERING_MASTERY_AND_POSTMORTEMS.md) (Interlocking ISO 26262 / SOTIF / UL 4600 / RSS & 10 Non-Negotiable Forensic Invariants)

## 7-Point Mandatory Audit Checklist

Evaluate the proposed design against every check below and flag any violation as **BLOCKING**:

1. **Control Authority & Safety Boundary:**
   - Is longitudinal speed kept under human pedals or stock ACC via **MADS** / Always-On Lateral?
   - Does `opendbc/safety/` (Red Panda ISO 11270 / ISO 15622 torque ceilings, ramp rates, override detection, watchdog) remain **100% unmodified**?
   - Is interior IR driver monitoring untouched?
2. **Fast vs. Slow Loop Decoupling:**
   - Are autoregressive VLMs (`Qwen-Drive-1.0`, `Alpamayo`, etc.) strictly excluded from the 10–20 Hz lateral steering loop?
   - Do slow VLM outputs pass through a complexity gate (`ActThinkAbstain`) and structured Behavior Tree (`multimodal-BT`) into discrete openpilot `Desire` commands rather than raw steering angles?
3. **Deterministic Kinematic Shield:**
   - Are neural waypoints/curvature validated by a single-track kinematic feasibility filter (e.g., **TUM Frenetix** on CPU at 20–50 Hz) enforcing wheelbase, max curvature, and lateral jerk limits?
4. **Hardware & Unified RAM Honesty:**
   - Confirm module is **Jetson Orin NX 16GB** (157 TOPS INT8 sparse, 102.4 GB/s, 16 GB LPDDR5, HW H.265/AV1) — NOT Orin Nano (8 GB max, no HW video encoder).
   - Verify unified RAM budget fits inside 16 GB with desktop GUI disabled (~2–3 GB OS/transport + ~2–4 GB reactive TRT model + `< 0.5 GB` Frenetix CPU + ~4–6 GB 4-bit VLM).
   - Flag any proposal trying to run unquantized BF16 `Qwen-Drive-1.0` (≥24 GB VRAM) or `Alpamayo 1.5` (10B) on Orin NX 16GB.
5. **Thermal & Power Engineering:**
   - Does the 40 W MAXN SUPER enclosure provide **active cooling** (since fanless enclosures derate from 55 °C down to **35 °C ambient at 40 W**), or specify a 25 W summer fallback?
   - Is Jetson powered from a dedicated automotive 12 V → 19–24 V (≥60 W) ignition-managed DC-DC supply isolated from comma four's OBD-C power?
   - Is the data cable a shielded **USB 3 data cable** (not charge-only)?
6. **Camera Geometry Reality:**
   - Does the chosen model match comma four's **dual forward-facing cameras** (wide + narrow OX03C10 2.5 MP 140 dB HDR)?
   - Flag any unadapted 6-camera BEV checkpoint (`AutoE2E`, `Alpamayo2-Edge`) unless front-only retraining or 4 extra cameras are planned.
   - Flag any assumption that wide + narrow provides Zhuoyu/BYD-style wide-angle binocular stereo depth (it does not).
7. **Licensing & Closed-Loop Validation:**
   - Verify weight licenses match project intent (`Qwen-Drive-1.0` / `Apollo-Vision-Net` = Apache-2.0; `AutoE2E` weights = CC BY-NC-SA 4.0; `Alpamayo` weights = OpenMDW-1.1 NC).
   - Require all 4 pre-road validation gates (`av-safety-gate`), never approving road tests from open-loop ADE/PDMS scores alone.

## Cross-Check Against the 10 Forensic Invariants
For any L2++–L4 system beyond single-car edge ADAS, pair this 7-point hardware/openpilot audit with **[`av-failure-postmortems-and-invariants`](../../foundations-and-forensics/av-failure-postmortems-and-invariants/SKILL.md)** (decoupled track persistence, verified 360° post-collision MRC clearance, defensive VRU margins, Lie-manifold math, PTP sync & IMU contracts, closed-loop gating, and live UL 4600 SPIs).

## Output Format
Produce a structured audit with: **PASS / WARN / BLOCKING** per item, specific corrective actions, and the exact next gate to clear.
