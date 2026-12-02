---
name: offline-racing-rl-and-sim
description: >-
  Offline RL, imitation learning, asymmetric vision-only RL (Sony AI GT Sophy,
  SimBa, SPARC), limit-of-handling drift control (TRI), generative world models
  (Cosmos 3 Nano, DiffDreamer), fast-slow VLA decoupling (AutoMoT, DualAD,
  FlashDrive), and open racing datasets (A2RL Vmax, BETTY, RoRaTrack,
  AssettoCorsaGym, RACECAR, FSOCO, TII-RATM).
---

# Offline Racing RL, World Models, Vision Policies & Simulation

<p align="center">
  <img src="../../../Media/tracks/track-racing-apex.svg" alt="Offline Racing RL, Vision-Only Policies, World Models & Sim-to-Real" width="100%">
</p>

> **Navigation:** [← Autonomous Racing Track README](../README.md) · [↑ All Skill Tracks](../../README.md) · [🏠 Repo Home](../../../README.md)

Use this skill when training vision-only or multi-modal racing policies offline, bridging sim-to-real, selecting open racing datasets, or deciding how to use VLAs and world models without violating high-speed latency budgets.

## Reference Manual
- [`../../../docs/07_AUTONOMOUS_RACING_RESEARCH.md`](../../../docs/07_AUTONOMOUS_RACING_RESEARCH.md)

## 1. The VLA Latency Reality Check
- Even with Z Lab's `FlashDrive` (4.7× speedup on RTX PRO 6000), `Alpamayo-1.5-10B` takes **151 ms** (~10.5 m blind travel at 250 km/h).
- **Rule:** Never put 151–824 ms VLAs in the 50–100 Hz racing control loop.
- **Correct Roles for VLAs:**
  1. **Offline Data Engine:** Use `Alpamayo 2 Super` (32B) or `VLArena` for Chain-of-Thought auto-labeling and closed-loop scenario generation.
  2. **Asynchronous Fast-Slow Strategy (5–12 Hz):** Follow `AutoMoT` (`Oscar-Huang/AutoMoT`, 4B Understanding + 1.6B Action Expert via KV-cache → 89.42 Driving Score / 74.09% SR on Bench2Drive) or TUM `DualAD` for overtake/strategy selection while sub-10 ms perception + MPC/RL handles vehicle stabilization.

## 2. Proven Offline & Sim-to-Real Training Recipes
1. **Asymmetric Recurrent Actor-Critic (Sony AI `arXiv:2504.09021`):**
   - Supply privileged global state (track geometry + exact opponent poses) to the **critic** during simulation (`AssettoCorsaGym`, `AWSIM`, `AutoDRIVE`).
   - Restrict the deployed **actor** strictly to ego-centric RGB frames + onboard IMU/telemetry + recurrent memory (handling opponent occlusions), regularized with image augmentation and periodic network reinitialization.
   - Use `NVIDIA Cosmos3-Nano-Sim-Transfer` (16B, OpenMDW 1.1) to turn simulator depth/seg/edge maps into photorealistic RGB for sim-to-real vision generalization.
2. **Offline-to-Online Adaptation & Plasticity:**
   - Offline SAC (`AssettoCorsaGym`) yields smoother control than scratch SAC, **but always rebalance track skew** (49.1% Barcelona vs. 0.4% Indianapolis oval in human laps).
   - For rapid physical track-layout shifts, note ICRA 2026 (`arXiv:2607.24320`): offline IQL keeps 0% dead neurons yet lags Continual Backpropagation (`CBP-n`) during fast adaptation.
   - For lightweight sim-to-real, use residual RL over pure pursuit (`ForzaETH/rlpp`), offline BC + online `RTRRL` (`arXiv:2602.02236`), or `End2Race` (`arXiv:2509.16894`, 94.2% safety in 2,400 overtaking trials).
3. **Limit-of-Handling & World Models:**
   - **Beyond Tire Saturation (TRI):** Reference-Free Formula Drift RL (10 cm error at 63° sideslip) and nonlinear MPC (`arXiv:2607.19484`) where drifting emerges naturally for ice collision avoidance without mode switching.
   - **Physics-Synchronized World Models:** `DiffDreamer` (`arXiv:2610.31617`, 0.381 m error vs 1.003 m DreamerV3) and TUM Adaptive Rollout Truncation (epistemic uncertainty).

## 3. Open Racing Dataset Selection (Mind the RGB Gap!)

| Dataset | Public RGB? | Best For | Caveat |
|---|---|---|---|
| **A2RL Vmax** (`a2rl-vmax/a2rl-vmax`, CC BY-NC 4.0) | **No** (LiDAR+radar only) | 300 m 3D detection, tracking, multi-car interaction (38,545 boxes) | Must pair with BETTY/RoRaTrack/sim for vision |
| **BETTY** (MIT-PITT-RW) | **Yes** (multi-cam) | 32 TB full-stack perception, 6 tracks, 63 m/s crashes, GPS-denied | Large archive; pull targeted segments |
| **RoRaTrack** (`arXiv:2611.39878`) | **Yes** (multi-cam) | Motion-blur track segmentation & missing-camera resilience | Segmentation masks (not 3D opponent boxes) |
| **AssettoCorsaGym** (`dasgringuen/assettoCorsaGym`, CC BY 4.0) | **Yes** (sim FPV) | 64M steps offline RL/BC/MPC benchmarks (up to 280 km/h) | Rebalance 49.1% Barcelona vs. 0.4% oval skew |
| **RACECAR / FSOCO / TII-RATM** | **Yes** | Oval baseline (`RACECAR`), FSD cones (`FSOCO`), >21 m/s event/RGB drones (`TII-RATM`) | Fine-tune `FSOCO` on target camera rig |
