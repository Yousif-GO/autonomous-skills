---
name: e2e-stack-blueprint
description: >-
  Architect and assemble a complete 8-layer open-source end-to-end autonomous
  driving stack (late 2026): Autoware 2.0 Generator-Selector, Baidu Apollo
  10.0/11.0, comma.ai openpilot, USDOT CARMA3, zero-copy middleware (ROS 2
  Jazzy/Lyrical, Zenoh, Eclipse iceoryx2, dora-rs, eCAL), modular SLAM/MPC/RSS
  libraries (GLIM, FAST-LIO2, Lanelet2, CommonRoad, acados, ad-rss-lib), edge
  inference runtimes (TensorRT, ONNX Runtime, OpenVINO, TVM), DBW CAN
  interfaces, and the mandatory 3-Layer Commercial License Audit.
---

# 8-Layer Open-Source E2E Autonomous Driving Stack Blueprint

<p align="center">
  <img src="../../../Media/tracks/track-8layer-fullstack.svg" alt="8-Layer Open-Source End-to-End Autonomous Driving Stack & Offline Data Flywheel" width="100%">
</p>

> **Navigation:** [← Full-Stack Track README](../README.md) · [↑ All Skill Tracks](../../README.md) · [🏠 Repo Home](../../../README.md)

Use this skill when designing a complete L2++ to L4 autonomous vehicle software architecture, choosing a full-stack runtime, solving multi-camera IPC bottlenecks, selecting SLAM/control/safety libraries, or executing a commercial license audit.

## Reference Manual
- [`../../../docs/10_E2E_FULL_STACK_BLUEPRINT.md`](../../../docs/10_E2E_FULL_STACK_BLUEPRINT.md)

## 1. Pick Your Reference Blueprint First
- **Blueprint 1 — Commercial Hybrid L2++ → L4:** **Autoware 2.0** (Core `apt` + Universe via Index CLI, Ubuntu 24.04 / ROS 2 Jazzy → 2027 Lyrical) + `rmw_zenoh_cpp` + `iceoryx2` zero-copy cameras + `AutoE2E v1.0`/`Meteor`/`OnePlanner` inside the **Generator–Selector** + `GLIM` (MIT) + `Lanelet2` + `acados` NMPC + Autoware MRM + `ad-rss-lib` + `ONNX Runtime`/`TensorRT` → `SocketCAN`/`ros2_canopen`.
- **Blueprint 2 — Academic Pure E2E / VLA Lab:** PyTorch / `MMDetection3D` or `dora-rs` (Apache Arrow + CUDA IPC) + `Alpamayo 1/1.5`, `UniAD 2.0`, `VADv2`/`RAD`, `DiffusionDrive`, or `Hydra-NeXt` (4,096-vocab + direct control decoder, +22.98 DS Bench2Drive) + `CommonRoad` + `NAVSIM v2`/`SimScale`/`HUGSIM`.
- **Blueprint 3 — Production Car ADAS or 1/10th-Scale Prototyping:** **comma.ai openpilot** (MIT, 300+ cars, World Model + `acados` + `panda` C ISO 26262 safety) or **F1TENTH / `dora-drives`**.

## 2. Solve the >4 GB/s Multi-Camera IPC Bottleneck
Six raw cameras (~35 MB/frame @ 20 fps) exceed **4 GB/s** intra-host and saturate serialized DDS:
- **Intra-Host Zero-Copy:** `Eclipse iceoryx2` (Rust, thread-less, constant sub-µs latency; `rmw_iceoryx2` alpha) or **`dora-rs` v1.0** (Apache Arrow + CUDA IPC).
- **Inter-ECU / Multi-AV / Wireless:** **`Zenoh` (`rmw_zenoh_cpp`)** on ROS 2 Jazzy or **ROS 2 Lyrical Luth** (May 2026, Ubuntu 26.04, LTS 2031: `EventsCBGExecutor` −10–15% CPU, circular `--max-bag-files`, URDF jerk limits).

## 3. Core Modular Library Rules
- **SLAM:** Prefer **`GLIM v1.2.2`** (**MIT**, GPU multi-scan, CUDA 12/13 & Jetson Orin), `FAST-LIO2` (>100 Hz w/ HW time-sync), or `KISS-ICP` (odometry only). **Warn on GPL copyleft** for `FAST-LIVO2` (GPL-2.0) and `ORB-SLAM3` (GPLv3).
- **Optimization & Control:** `Ceres Solver` (~3× faster than `g2o` via autodiff), **`acados`** (real-time NMPC + `leap-c` differentiable MPC), `BehaviorTree.CPP v4.9` (MIT), `Lanelet2` (BSD-3), `CommonRoad` + `CR2AW-2.0`. Watch CasADi's bundled OSQP 0.5 vs. system OSQP 0.6 ABI clash.
- **Formal Safety:** `Intel ad-rss-lib v5.x` (LGPL-2.1 Doer-Checker; requires custom occlusion callbacks) + Autoware MRM / `panda` `SAFETY_SILENT` hardware gate.
- **Inference:** `TensorRT 10.8+` / `Edge-LLM` for peak NVIDIA FP4/FP8 efficiency; **`ONNX Runtime v1.22`** (95% CUDA / 90% OpenVINO / 85% ROCm) for chip-agnostic Autoware 2.0 deployments.

## 4. Mandatory 3-Layer Commercial License Audit
1. **Binary Copyleft Firewall:** Strip GPL libraries (`ORB-SLAM3`, `FAST-LIVO2`, distributed `SUSTechPOINTS`) from proprietary builds; honor LGPL dynamic-linking for `ad-rss-lib` and `CasADi`.
2. **Code ≠ Weight License:** Inspect Model Cards, not just repo/HF tags (`DiffusionDrive` MIT code vs. Non-Commercial model card; `Alpamayo 1` Apache-2.0 code vs. NC OpenMDW-1.1 weights).
3. **Data Provenance Isolation:** Never train commercial checkpoints on NC-only `nuScenes`, `Waymo Open`, or `Argoverse 2`; obey `PhysicalAI-AV` no-redistribution and Section 3 confidentiality clauses.
