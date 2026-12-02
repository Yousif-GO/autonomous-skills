---
name: offroad-perception-and-traversability
description: >-
  Degraded-environment off-road perception (76-81 GHz 4D imaging radar, thermal
  IR, shock-resilient digital LiDAR, monocular depth limits), self-supervised
  and foundation-vision traversability (DINOv3, SigLIP2, SAM3, Velociraptor,
  PIVOT, VAMOS, MAT, GaussianFormer3D), ICRA 2025/2026 GOOSE 2D/3D winning
  strategies (PTv3+PPT), and off-road datasets (ORAD-3D, STONE, GOOSE-Ex,
  GOOSELoc, FoMo, LiDARDustX, DigiForests, GrandTour).
---

# Off-Road Perception, Foundation Traversability & Datasets

<p align="center">
  <img src="../../../Media/tracks/track-offroad-terrain.svg" alt="Off-Road Degraded-Environment Sensing: 4D Radar Dust Penetration & PIVOT" width="100%">
</p>

> **Navigation:** [← Off-Road & Field Track README](../README.md) · [↑ All Skill Tracks](../../README.md) · [🏠 Repo Home](../../../README.md)

Use this skill when designing off-road sensor suites for dust/mud/smoke/darkness/GNSS-denial, building unstructured terrain segmentation or 3D occupancy models, implementing foundation/VLM-hybrid traversability, or choosing off-road datasets.

## Reference Manual
- [`../../../docs/08_OFFROAD_AUTONOMOUS_SYSTEMS.md`](../../../docs/08_OFFROAD_AUTONOMOUS_SYSTEMS.md)

## 1. Architect for Optical Blinding from Day One
- **Primary All-Weather Anchor:** **76–81 GHz 4D imaging radar** (Arbe Off-Highway, bitsensing AIR4D, Continental ARS 548, Sensrad Hugin A3) penetrates dust, mud, smoke, rain, and tall grass while delivering Doppler velocity with zero moving parts.
- **Shock & Darkness Resilience:** Pair shock-resilient digital LiDAR (**Ouster REV8**) with **thermal IR + MSO/SuperOdometry** for pitch darkness and dense smoke.
- **Monocular Depth Trade-Off (`LARIAD/Offroad-Nav`):** `Depth Anything V2` + ground-plane metric fit works on easy/medium terrain for low-cost UGVs, **but** sharing a single GPU cuts `elevation_mapping_cupy` from **16 Hz → 6 Hz** and drops success to **10%** on hard 30 m multi-turn slopes.
- **Pure-Vision Blind Spot:** Even the #1 ICRA 2026 DINOv3 ensemble dropped to **57.98% IoU on Water** (GOOSE-M2F fell to 33.9%) and ~0% on `moss`/`tree-root`. Never treat 2D segmentation as a standalone obstacle detector.

## 2. Six Proven Unstructured Perception Levers (ICRA 2025/2026 GOOSE)
1. **Self-Supervised / VLM Pretraining > Raw Parameter Count:** `DINOv3 ViT-L/16` (+13.12 mIoU over ConvNeXt), `DINOv3 ViT-H+` (840M, 74.68%), `SigLIP2-Giant` (72.90%), and `DINOv3-ConvNeXt-L` (200M, 70.40%) all beat a 3.0B ImageNet-22k `SwinV2-Giant` (66.05%).
2. **Coarse-Hierarchy Auxiliary Loss:** Supervise the `[CLS]` token over coarse terrain super-categories (+1.40 mIoU without destabilizing pixel decoders).
3. **Query-Based Mask Decoders + Large Crops:** `Mask2Former` beats `SegFormer` by +9.1 mIoU at 512×512; expanding crops to **1024×1024** adds another +5.9 mIoU.
4. **Long-Tail Hazard Balancing:** Aggressive photometric distortion (brightness/contrast/saturation/hue jitter) + **EMA weights (0.9995)** + rare-class Copy-Paste (85%) + Distribution-Balanced Loss rescue tiny safety hazards (`wire`, `debris`, `obstacle`, `human`).
5. **Inference Tiling & Distillation:** Overlapping windows + Gaussian/Hann logit blending + multi-scale flip TTA add +10 mIoU offline (~12× latency) → use as an offline teacher and distill for onboard real-time inference.
6. **Cross-Platform 3D LiDAR (`PTv3 + PPT`):** For heterogeneous fleets (excavator vs. car vs. quadruped), use platform-conditioned decoupled normalization + CLIP language-anchored class alignment (`PPT-LA`) or decoupled heads (`PPT-DA`) (82.0% mIoU, up to +22.59% gain).

## 3. Modern Traversability & OOD Patterns
- **Never use static height thresholds alone** (tall grass looks identical to boulders).
- **VFM Online Adaptation:** CMU `Velociraptor` (frozen DINOv2 in 3D voxels, −57% interventions; 1-min adaptation beats LiDAR-only +30%) and ETH `Wild Visual Navigation`.
- **Physically Grounded VLM + Geometric Hybrid:** `PIVOT` (nominal geometric planner + selective VLM local costmap revision → **59.6% → 97.0%** mixed-terrain autonomy, 0 false stops); `VAMOS` (PaliGemma2-3B + embodiment affordances → 3× success).
- **Velocity & 3D Gaussian Conditioning:** `MAT` (RSS 2026 velocity-conditioned truncated Gaussian costs → **−75% detours**); `GaussianFormer3D` (ICRA 2026 lower-VRAM LiDAR+camera 3D Gaussian occupancy); `PIETRA` / `ProTrav` / `CUSP` for OOD alarms.

## 4. Key Open Off-Road Datasets
| Need | Best Datasets |
|---|---|
| All-weather 3D occupancy + VLM + world models | `ORAD-3D` (57k frames), `STONE` (6-cam + LiDAR + **3× 4D radar**) |
| Multi-platform 2D/3D outdoor segmentation & GNSS-denied aerial loc | `GOOSE` / `GOOSE-Ex` (64 classes, 4 platforms), `GOOSELoc` (4-season + orthophotos) |
| Year-round snow/boreal SLAM & dusty mines | `FoMo` (64 km, >1 m snow, FMCW radar), `LiDARDustX` (30k frames w/ Dust/Ruts labels), `AutoMine-Nav` |
| Forestry, agriculture & active construction | `DigiForests` / `TreeScope`, `AG-LOAM` (150 GB), `Construction-Site-Traversability` (63k frames, 28 classes) |
| Legged wild ops, ATV dynamics & synthetic sim-to-real | `GrandTour`, `WildScenes`/`WildCross`, `TartanDrive 2.0`/`TartanGround`, `OffRoadSynth` (6,170 domain-matched frames) |
