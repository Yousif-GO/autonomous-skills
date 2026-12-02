---
name: university-av-stacks
description: >-
  Integrate open-source European and global university robotics stacks into a
  comma four + Jetson Orin NX 16GB system: TUM (Frenetix, CommonRoad,
  EthicalTrajectoryPlanning, SPARK, FM-AD-Survey), Politecnico di Milano AIRLab
  (ActThinkAbstain, BTGenBot-2, multimodal-BT, ROAMFREE), KIT-MRT (KITScenes,
  SDTagNet), and OpenDriveLab.
---

# University Autonomous Driving Stacks

<p align="center">
  <img src="../../../Media/tracks/track-research-ecosystem.svg" alt="University Robotics Stacks, Frontier Models & Industry Convergence" width="100%">
</p>

> **Navigation:** [← Models & Research Track README](../README.md) · [↑ All Skill Tracks](../../README.md) · [🏠 Repo Home](../../../README.md)

Use this skill when adding **deterministic kinematic verification**, **complexity-aware VLM gating**, **structured Behavior Trees**, or **OSM SD-map priors** to a neural driving stack.

## Reference Manual
- [`../../../docs/03_UNIVERSITIES_AND_RESEARCH_STACKS.md`](../../../docs/03_UNIVERSITIES_AND_RESEARCH_STACKS.md)

## Key Stacks & Integration Roles

### 1. Technical University of Munich (TUM — AVS / CPS / FTM / CommonRoad)
- **Repos:** `TUM-AVS/Frenetix`, `TUM-AVS/Frenetix-Motion-Planner`, `TUM-AVS/Frenetix-RL`, `CommonRoad/commonroad-io`, `CommonRoad/commonroad-raceline-planner`, `TUMFTM/EthicalTrajectoryPlanning`, `TUM-AVS/FM-AD-Survey`.
- **On-Car Role (Orin NX 8-Core CPU, 20–50 Hz, `< 0.5 GB RAM`):**
  - Install via `pip install frenetix`.
  - Use neural reactive waypoints as the Frenet reference path.
  - Enforce vehicle wheelbase, max curvature, lateral accel, and lateral jerk via Frenetix's single-track kinematic feasibility checker before forwarding curvature to comma four.
- **Offline Role:** Closed-loop multi-agent testing (`commonroad-io` + C++ Drivability Checker) and minimum-curvature reference smoothing (`commonroad-raceline-planner`).

### 2. Politecnico di Milano — AIRLab (MIT-Licensed)
- **Repos:** `AIRLab-POLIMI/ActThinkAbstain` (`arXiv:2603.05147`), `AIRLab-POLIMI/BTGenBot-2` (`arXiv:2602.01870`), `AIRLab-POLIMI/multimodal-BT`, `AIRLab-POLIMI/ROAMFREE`.
- **On-Car Role:**
  - **`ActThinkAbstain`:** Dynamically gates between **Act** (fast 10–20 Hz reactive loop; VLM sleeps on straight roads), **Think** (wake 4-bit `Qwen-Drive-1.0` at 0.5–1 Hz near intersections/forks/hazards), and **Abstain** (conservative fallback/alert).
  - **`BTGenBot-2` & `multimodal-BT`:** Convert VLM outputs into structured Behavior Trees emitting discrete openpilot `Desire` commands — isolating 100 Hz steering stability from VLM latency and explanation–action drift.
- **AIDA / PoliMOVE (`aida.polimi.it`):** Operational reference for degraded-GPS hill climbs (Vallecamonica) and human-supervised urban edge cases (not drop-in public GitHub code).

### 3. Karlsruhe Institute of Technology (KIT-MRT) & OpenDriveLab
- **KIT-MRT (`KIT-MRT/kitscenes`, `KITScenes-Multimodal`, `KITScenes-LongTail`):** Proves OSM SD-map priors (`SDTagNet`) improve camera-only lane centerline perception (**19.4 vs. 18.0 AP** over MapTRv2) — directly justifying `mapd`/OSM SD-map fusion for comma four.
- **OpenDriveLab (`OpenDriveLab/End-to-end-Autonomous-Driving`):** Canonical IEEE T-PAMI reference for causal confusion, covariate shift, and distillation.
