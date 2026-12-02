---
name: offroad-control-commercial-and-competitions
description: >-
  Off-road high-speed dynamics, terramechanics runtime safety (Bekker
  pressure-sinkage monitor, CVaR-MPPI with GP posterior-function sampling,
  Dynamic Parabolic CBFs, Verti-WM, elevation_mapping_cupy v2.2.0, Project
  Chrono 10.0, Verti-Bench), live competition strategies (BARN classical
  dominance, DARPA RACER, FRE, ELROB, IGVC), and commercial off-road vertical
  playbooks (retrofit-first agriculture, mining, construction, forestry, defense).
---

# Off-Road Control, Terramechanics, Competitions & Commercial Playbooks

<p align="center">
  <img src="../../../Media/charts/chart-offroad-traversability.svg" alt="Off-Road Traversability, Terramechanics Control & Competition Benchmarks" width="100%">
</p>

> **Navigation:** [← Off-Road & Field Track README](../README.md) · [↑ All Skill Tracks](../../README.md) · [🏠 Repo Home](../../../README.md)

Use this skill when building off-road mapping/control stacks, enforcing terramechanics and OOD safety barriers, preparing for live field robotics trials (BARN, DARPA RACER, FRE, IGVC), or designing commercial off-road autonomy architectures.

## Reference Manual
- [`../../../docs/08_OFFROAD_AUTONOMOUS_SYSTEMS.md`](../../../docs/08_OFFROAD_AUTONOMOUS_SYSTEMS.md)

## 1. Production Open-Source Off-Road Software Stack (ROS 2 Jazzy)
- **GPU 2.5D Elevation Mapping:** `leggedrobotics/elevation_mapping_cupy` **v2.2.0** (deterministic GPU kernels, 55.3–64.2% p95 latency reduction on RTX 4090; 602×602 dilation in **0.59 ms**; ROS-free `_core` for Isaac Sim/Gazebo).
- **Odometry & SLAM:** `PRBonn/kiss-icp` (+ `FusionCore` UKF), `UCR-Robotics/AG-LOAM` (farm LiDAR SLAM), `cocel-postech/genz-lio` (degenerate off-road LIO), `ntnu-arl/mimosa` (radar velocity factors).
- **Sampling & Risk-Aware Control:** `Nav2 MPPI (mppic)`, `UM-ARM-Lab/pytorch_mppi` (KMPPI), `ZJU-FAST-Lab/seb_naver` (uneven SE(2)).
- **Deformable-Soil Multi-Physics Simulation:** **`Project Chrono 10.0.0`** (SCM deformable soil, SPH granular terrain, ray-traced LiDAR/cameras) + **`RobotiXX/Verti-Bench`** (100 real-boulder worlds × 10 tasks, 9 vehicle scales).

## 2. High-Speed Dynamics, Terramechanics & Runtime Safety Barriers
- **Coherent Dynamics Uncertainty (`CVaR-MPPI`, Dec 2026):** Do not sample i.i.d. stepwise noise — it underestimates persistent off-road dynamics mismatch. Hold online-updated **GP residual functions** fixed across the entire horizon via Random Fourier Features and minimize parallel GPU **CVaR** of obstacle-clearance shortfall.
- **Fast Online System ID & World Models:** 1-lap semi-parametric + variational GP identification cuts lateral velocity / yaw-rate error by **54.0% / 59.4%** on real hardware; GMU `Verti-WM` cuts prediction error 34.6% and accelerates RL **23.6×**.
- **Runtime Terramechanics Assurance:** Run a decoupled **Bekker pressure-sinkage monitor** with analytical upper-confidence bounds to verify sinkage/rollover margins and trigger a certified slow-down or firm-ground fallback under uncertain soil strength; pair with **Dynamic Parabolic CBFs** (ICRA 2026) and kinematics-vs-odometry slip detection (148/148 slip events detected).

## 3. Live Zero-Shot Physical Competition Playbook
- **BARN Challenge Lesson (ICRA 2025 & 2026):** For two consecutive years, **100% of physical cold-trial finalists used classical, non-ML navigation stacks** (`S³-FISVFH`; 2026 winner `IN2BOT` = **A\*** + **Corner-Aware Lookahead** + **VFH\*** on raw LiDAR clearance + fuzzy velocity + **safety barrier**). Keep **100% onboard execution** to survive venue/field RF interference.
- **DARPA RACER Lesson (395.8 km up to 40.2 km/h):** Decouple autonomy software from vehicle iron (porting cleanly from light side-by-sides to 12-ton tracked RHPs) and support **rapid in-field perception retraining** as "soft" alternative PNT when GNSS drops.
- **FRE 2026 & IGVC Lesson:** Now that AI coding lowers software generation effort, winners differentiate via **multidisciplinary systems integration** (mechanical tolerances, sensor timestamping, ISOBUS/E-stop timing, and field recovery drills).

## 4. Commercial Architecture Patterns by Vertical
- **Retrofit-First Wedge:** Reversible bolt-on kits dominate near-term adoption (55.11% tractor share in 2026; Bedrock \$4.1B val same-day 20–80t excavator retrofit; Gravis RACK across 6 OEMs; Pronto + SafeAI ASIL-D mixed-fleet quarry haulage; Sabanto; Carbon AutoTractor).
- **High-Ratio Remote Exception Handling:** Pair autonomous execution with remote operators (15:1 mine truck supervision at Barrick; Carbon Robotics live remote exception handlers; Caterpillar 1:4 dozer supervision) to capture >70% software gross margins while accumulating physical interaction training data.
- **Canopy & Subterranean Adaptation:** Add LiDAR under dense orchard/forest canopies (John Deere 5ML, Kodama, NFA) and deploy **3D LiDAR SLAM** for underground-to-surface mine haulage (Epiroc Deep Automation, Sandvik AutoMine) recovering 3–4 hrs/day during post-blast re-entry.
