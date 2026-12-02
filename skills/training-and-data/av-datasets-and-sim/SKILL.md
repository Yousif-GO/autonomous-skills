---
name: av-datasets-and-sim
description: >-
  Select, license-check, and selectively download autonomous driving datasets
  and Hugging Face models (commaVQ, commaSteeringControl, comma2k19, comma10k,
  KITScenes, PhysicalAI-AV, nuPlan, NAVSIM, Waymo WOD-E2E, WayveScenes101,
  LingoQA, Argoverse 2, INDUS-AD) and run closed-loop simulation (CARLA,
  CommonRoad, NVIDIA AlpaSim).
---

# Autonomous Driving Datasets, Hugging Face & Closed-Loop Simulation

<p align="center">
  <img src="../../../Media/tracks/track-training-nrrft.svg" alt="Autonomous Driving Datasets, Hugging Face & Closed-Loop Simulation" width="100%">
</p>

> **Navigation:** [← Training & Data Track README](../README.md) · [↑ All Skill Tracks](../../README.md) · [🏠 Repo Home](../../../README.md)

Use this skill when selecting public datasets, verifying licensing/gating, pulling shards without filling disk space, or setting up closed-loop evaluation.

## Reference Manual
- [`../../../docs/06_DATASETS_AND_HF_CATALOG.md`](../../../docs/06_DATASETS_AND_HF_CATALOG.md)

## Dataset Selection by Objective

| Objective | Best Datasets | License / Gating |
|---|---|---|
| **Highest-ROI local road & style adaptation** | Your own comma four `rlog.zst` + `fcamera.hevc` + `ecamera.hevc` | Private |
| **Native comma optics & steering system ID** | `commaai/commavq`, `commaai/commaSteeringControl`, `comma2k19`, `comma10k` | Open (MIT / comma) |
| **OSM SD-map fusion & European long-tail** | `KIT-MRT/KITScenes-Multimodal`, `kit-mrt/kitscenes-longtail` | Research (`longtail` gated on HF) |
| **Navigation-conditioned edge cases** | Waymo `WOD-E2E` (4,021 20-s segments, RFS scores) | Code: Apache-2.0; Data: NC |
| **Core E2E planning benchmarks** | `nuPlan v1.1` & `NAVSIM v1/v2` | CC BY-NC-SA 4.0 (NC) |
| **VLM driving QA & 3DGS novel-view sim** | `wayveai/LingoQA`, `wayveai/wayve_scenes` (WayveScenes101) | Code: MIT; Data: NC |
| **Stereo 3D & stale-map / roadwork** | `Argoverse 2` (`argoverse/av2-api`) | CC BY-NC-SA 4.0 (NC) |
| **Laneless / unstructured dense traffic** | `INDUS-AD` (Bengaluru, 4 TB) | CC BY-NC 4.0 (NC) |
| **Massive cloud pretraining / Alpamayo** | `nvidia/PhysicalAI-Autonomous-Vehicles` (133 TB) | Gated NVIDIA AV (NC) |

## Disk-Safe Download Rule
Never blindly download full multi-TB datasets. Fetch metadata/READMEs first, authenticate with `huggingface-cli login` for gated repos, and pull targeted shards only (`--include` filters).

## Closed-Loop Simulators (Gate 2)
1. **CARLA (`openpilot/tools/sim`):** Native openpilot bridge for closed-loop lateral testing.
2. **CommonRoad (`TUM-AVS/Frenetix-Motion-Planner`):** Multi-agent scenario testing + C++ Drivability Checker.
3. **NVIDIA AlpaSim (`NVlabs/alpasim`):** Closed-loop neural simulator (used to benchmark `Qwen-Drive-1.0-RL` at 0.37 at-fault vs. `Alpamayo 1.5` at 0.45).
