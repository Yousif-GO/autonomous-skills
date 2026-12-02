---
name: jetson-orin-nx-deployment
description: >-
  Hardware, thermal, power, JetLink USB 3, and dual-loop memory partitioning
  guide for pairing a comma four with an NVIDIA Jetson Orin NX 16GB (contrasted
  against Orin Nano 8GB and Chestnut eGPU).
---

# Jetson Orin NX 16GB Deployment (Setup 2 & Setup 3)

<p align="center">
  <img src="../../../Media/charts/compare-hardware-compute.svg" alt="Jetson Orin NX 16GB vs Orin Nano Super vs Chestnut eGPU vs Comma Four" width="100%">
</p>

> **Navigation:** [← Hardware & Openpilot Track README](../README.md) · [↑ All Skill Tracks](../../README.md) · [🏠 Repo Home](../../../README.md)

Use this skill when designing, provisioning, cooling, powering, or profiling an external **NVIDIA Jetson Orin NX 16GB** companion computer connected over USB 3 to a comma four.

## Reference Manuals
- [`../../../docs/01_HARDWARE_AND_OPENPILOT_BASELINE.md`](../../../docs/01_HARDWARE_AND_OPENPILOT_BASELINE.md)
- [`../../../docs/05_DESIGN_AND_TRAINING_PIPELINE.md`](../../../docs/05_DESIGN_AND_TRAINING_PIPELINE.md)

## Critical Hardware Clarifications
- **Orin Nano ≠ 16 GB:** Jetson Orin Nano caps at **8 GB RAM** (67 TOPS INT8 sparse, **no hardware video encoder**).
- **Jetson Orin NX 16GB (Super Mode, JetPack 6.2+/7.2):** **157 TOPS (INT8 sparse)**, **102.4 GB/s** memory bandwidth, **16 GB unified LPDDR5**, **2× NVDLA v2**, hardware H.265/AV1 enc/dec, configurable up to **40 W MAXN SUPER**. No onboard eMMC (requires NVMe SSD).
- **Vs. Comma Chestnut eGPU (RX 9060 8GB, $899):** Chestnut has higher bandwidth (288 GB/s) and official tinygrad support, but its 8 GB VRAM ceiling and AMD-only stack make Orin NX 16GB far superior for TensorRT, ROS 2, Frenetix, and multi-model VLM + planner research.

## Automotive Thermal, Power & Cabling Rules
1. **Thermal Derating at 40 W:** Fanless industrial Orin NX enclosures rated to 55 °C at 15–25 W drop to **35 °C ambient at 40 W**. Use an **actively cooled** enclosure (e.g., Seeed reComputer Robotics J4012, −20 °C to 60 °C, 19–54 V DC) and fall back to **25 W** in peak summer heat.
2. **Isolated Automotive Power:** Dedicated 12 V → 19–24 V (≥60 W) ignition-managed DC-DC converter, completely separate from comma four's OBD-C power.
3. **USB 3 Data Cable:** Shielded USB-A (Jetson) → USB-C (comma four AUX). Charge-only cables fail.

## Setup 2: Turnkey 880M Models via `zoompilot/jetlink`
1. Flash **JetPack 7.2** (preferred; ~12% faster than 6.2) or **JetPack 6.2** onto NVMe SSD.
2. Run the `zoompilot/jetlink` installer while parked with internet; **disable desktop GUI** to free RAM; build default ONNX engine via `zoompilot/jetlink-model-index`.
3. Install `zoompilot/main` (or JetLink StarPilot) on comma four, enable **MADS**, set `Settings > Models > Jetlink` → **USB**.
4. Verify `< 1.0 s` fallback to on-device small model by unplugging USB 3 in an empty lot.

## Setup 3: Custom Dual-Loop 16 GB Unified RAM Budget (Profile On-Device)
- **OS + USB 3 `msgq`/Cereal Bridge (GUI disabled):** ~2–3 GB
- **Fast Reactive Loop (10–20 Hz GPU/DLA):** ~2–4 GB (`SparseWAM` TRT FP16/INT8, front-adapted `AutoE2E` 79.9M, or JetLink 880M)
- **Deterministic Kinematic Shield (20–50 Hz 8-Core CPU):** `< 0.5 GB` (`TUM-AVS/Frenetix`)
- **Slow Gated VLM (0.5–1 Hz GPU):** ~4–6 GB (4-bit `Qwen-Drive-1.0-4B` via GGUF/`llama.cpp` or TRT-LLM, gated by `ActThinkAbstain` → `multimodal-BT` → `Desire`)
