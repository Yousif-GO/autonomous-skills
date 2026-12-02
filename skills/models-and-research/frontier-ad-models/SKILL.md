---
name: frontier-ad-models
description: >-
  Evaluate, select, quantize, or adapt 2026 frontier open-source autonomous
  driving models (Qwen-Drive-1.0, Autoware AutoE2E, NVIDIA Alpamayo 1.5 &
  Alpamayo2-Edge, SparseWAM, BADAS-3.0, SpanVLA, ReCogDrive, Hydra-MDP) for
  comma four + Jetson Orin NX 16GB or workstation distillation.
---

# Frontier Open-Source Autonomous Driving Models

<p align="center">
  <img src="../../../Media/charts/chart-vla-latency-blind-distance.svg" alt="Perception and VLA Inference Latency vs Blind Travel at 250 km/h" width="100%">
</p>

> **Navigation:** [← Models & Research Track README](../README.md) · [↑ All Skill Tracks](../../README.md) · [🏠 Repo Home](../../../README.md)

Use this skill when comparing or integrating 2026 VLAs, camera-first BEV reactive planners, or single-camera world-action models.

## Reference Manual
- [`../../../docs/02_FRONTIER_MODELS_AND_BENCHMARKS.md`](../../../docs/02_FRONTIER_MODELS_AND_BENCHMARKS.md)

## Quick Selection Matrix

| Model | Params | Cameras | Orin NX 16GB Role | License |
|---|---|---|---|---|
| **Qwen-Drive-1.0** (`QwenLM/Qwen-Drive-1.0`) | ~5B (4B VLM + 1.1B planner) | Single or multi-view | **4-bit VLM gated at 0.5–1 Hz** (~3–4 GB + KV) OR workstation BF16 teacher (≥24 GB VRAM) | **Apache-2.0** (code & weights) |
| **Autoware AutoE2E** (`autowarefoundation/auto_e2e`) | 79.9M Reactive | 6 surround (needs front-only retrain for C4) | **10 Hz TRT FP16 curvature planner** (emits 6.4 s accel + curvature; works cameras-only or +OSM raster) | Code: Apache-2.0; Weights: **CC BY-NC-SA 4.0** |
| **SparseWAM** (`AutoLab-SAI-SJTU/SparseWAM`) | 16 register tokens/frame MoT | **1 front camera** | **Top single-camera candidate** (92.6 PDMS, 90.1 EPDMS, 164 ms PyTorch ref → convert to TRT FP16/INT8) | Check repo license |
| **BADAS-3.0** (`arXiv:2611.26294`) | 1B video encoder + 4 heads | **1 camera** | Real-time single-camera perception & planning candidate | Check paper/repo |
| **Alpamayo2-Edge** (`nvidia/Alpamayo2-Edge`) | 2.65B VLA | 6 cameras (Wide+Tele+4 side/rear) | Reference only (12.06 GiB BF16 on H100; Thor target; Orin unvalidated) | Code: Apache-2.0; Weights: **OpenMDW-1.1** (NC) |
| **Alpamayo 1.5** (`NVlabs/alpamayo1.5`) | 10B VLA | Multi-camera | Workstation/server benchmark only | Code: Apache-2.0; Weights: **OpenMDW-1.1** (NC) |
| **SpanVLA** (`motional/SpanVLA`) | Sparse-KV flow-matching | Multi-camera | **NR-RFT training recipe** (3K negative + 3K expert recovery trajectories) | Public research repo |
| **Hydra-MDP** (`NVlabs/Hydra-MDP`) | Compact Transformer | Camera-first / BEV | **Multi-target teacher → edge student distillation blueprint** | Open-source research |

## Mandatory Caveats to Surface
1. **Closed-Loop Reality Gap:** Models scoring 88.6–91.7 EPDMS on NAVSIM v2 drop to 9–68% turn pass rates in closed-loop simulators. Always validate in CARLA / CommonRoad / AlpaSim.
2. **Qwen-Drive-1.0 Explanation–Action Drift:** `generate_text` inspects only passed images and omits ego history/navigation commands; never trust text explanations as proof of trajectory safety.
3. **No 6-Camera Drop-In:** Never drop 6-camera checkpoints unchanged onto comma four's dual forward cameras.
