---
name: sim-and-data-flywheel
description: >-
  Select and integrate late-2026 physics, 3D Gaussian Splatting (3DGS), world,
  and traffic simulators (CARLA 0.10.0 UE5, tier4/AWSIM, NVIDIA Isaac Sim/Lab,
  Gazebo Harmonic/Jetty, AlpaSim + Omniverse NuRec, Cosmos 3, HUGSIM, NeuroNCAP,
  MetaDrive + ScenarioNet, SUMO, esmini, NAVSIM v2 / SimScale, Bench2Drive,
  Waymax), avoid retired simulators, and build the offline multimodal data
  flywheel (MCAP, Lichtblick, Rerun v0.44, PlotJuggler, CVAT, Xtreme1,
  SUSTechPOINTS, Potato, point_labeler, Label Studio, Voxel51 FiftyOne).
---

# Simulation Stack & Offline Multimodal Data Flywheel

<p align="center">
  <img src="../../../Media/charts/chart-middleware-and-licenses.svg" alt="Middleware & License Architecture" width="100%">
</p>

> **Navigation:** [← Full-Stack Track README](../README.md) · [↑ All Skill Tracks](../../README.md) · [🏠 Repo Home](../../../README.md)

Use this skill when building closed-loop verification pipelines (physics + 3DGS neural reconstruction + traffic/scenario CI) or setting up the offline logging, visualization, failure-mode mining, and 3D annotation data flywheel.

## Reference Manual
- [`../../../docs/10_E2E_FULL_STACK_BLUEPRINT.md`](../../../docs/10_E2E_FULL_STACK_BLUEPRINT.md)

## 1. Retired / Archived Simulators — NEVER Propose for New Stacks
- **Gazebo Classic 11:** EOL January 29, 2025 → use **Gazebo Harmonic** (LTS 2029) or **Jetty** (LTS 2031).
- **`autowarefoundation/AWSIM-Labs`:** Archived read-only January 11, 2026 (single-ego VPP license limit) → use **`tier4/AWSIM`** (+ Zenoh `DMAVA`/`D-AWSIM` for multi-AV).
- **LGSVL / SVL Simulator:** Suspended January 2022.
- **Microsoft AirSim:** Superseded by Project AirSim (Colosseum carries Ubuntu 22.04 Vulkan Docker caveats).

## 2. Multi-Engine Closed-Loop Simulation Matrix (Late 2026)

| Verification Need | Recommended Engines | Key Late-2026 Capabilities |
|---|---|---|
| **3D Physics & Sensor Sim** | **`CARLA 0.10.0+` (UE5.5)**, **`tier4/AWSIM`** (HDRP), **`Isaac Sim 5+/6.x` + `Isaac Lab`**, **`Gazebo Harmonic/Jetty`** | CARLA UE5: Nanite/Lumen/Chaos, Mine01, native `--ros2`, ≥12–16 GB VRAM. Isaac Sim: Apache-2.0 repo (closed Kit binaries), NuRec 3DGS. Gazebo: headless CI (`gz-sim10-server`). |
| **3DGS Neural Re-Rendering & World Sim** | **`NVIDIA AlpaSim` + `Omniverse NuRec`**, **`Cosmos 3 Nano`** (16B, OpenMDW-1.1), **`HUGSIM`**, **`NeuroNCAP`**, **`Vista`** | Re-renders real drives from novel ego poses (`NCore`/`3DGUT`/`Harmonizer NIM`). `HUGSIM` 103 Extreme scenarios remain largely unsolved (0.14–0.16 HD-Score). |
| **Traffic, Standards CI & Leaderboards** | **`MetaDrive + ScenarioNet`**, **`Eclipse SUMO v1.28`**, **`esmini`**, **`scenario_simulator_v2`**, **`NAVSIM v2` + `SimScale`**, **`Bench2Drive v0.0.4`**, **`Waymax`**, **`Halos SAFE`** | `esmini` executes OpenSCENARIO 1.0–1.3 + OSI; `Bench2Drive` spans 1,100 CARLA v2 routes (`-Robust`, `-Speed`, `-VL`); `NAVSIM v2` `navhard` EPDMS + `SimScale` co-training. |

## 3. Offline Multimodal Data Flywheel (Fix the 59% Bad-Label Bottleneck)
In Voxel51's 2026 survey, **68%** of teams fuse ≥3 modalities, **59%** cite bad labels as #1 pain, and **36%** use `<50%` of labeled data in production. Mine failures *before* labeling:
1. **Storage:** **`MCAP`** (default ROS 2 & Isaac ROS 3.0; append-only, LZ4/Zstd chunked, indexed).
2. **Visualization & Log Querying:**
   - **`Lichtblick`** (open-source Foxglove fork backed by BMW after Foxglove 2.0 went closed-source).
   - **`Rerun v0.44.0`** (Apache-2.0/MIT Rust `.rrd` temporal DB: imports MCAP/URDF, SQL/dataframe slices → training dataloaders, WebRTC, MCP agent inspection).
   - **`PlotJuggler`** for dense MPC/torque/IMU time-series debugging.
3. **Failure-Mode Curation First:** **`Voxel51 FiftyOne`** (+ FiftyOne–Rerun plugin) slices weather, occlusion, and model failures before paying for annotation.
4. **3D/2D/VLA Annotation:**
   - 3D Cuboids + Multi-Cam: **`CVAT Community`** (MIT, SAM 2/3, lacks point-wise 3D seg), **`Xtreme1`** (Apache-2.0), **`SUSTechPOINTS`** (GPL-3.0).
   - Point-Wise 3D Semantic Segmentation: **`Potato`** & **`point_labeler`** (MIT).
   - VLA Text / Chain-of-Causation / QA Preference: **`Label Studio`** (Apache-2.0; note OSS lacks 3D LiDAR tag).
