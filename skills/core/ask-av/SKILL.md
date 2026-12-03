---
name: ask-av
description: >-
  Router skill for autonomous driving engineering. Ask which autonomous-skills
  module, architecture tier, and safety workflow fits your task across comma four,
  Jetson Orin NX 16GB, openpilot/MADS, frontier VLAs/WAMs, university stacks,
  industry patterns, and training pipelines.
---

# Ask AV — Autonomous Driving Skill Router

<p align="center">
  <img src="../../../Media/tracks/track-core-navigator.svg" alt="Autonomous Skills Navigation Map" width="100%">
</p>

> **Navigation:** [← Core Track README](../README.md) · [↑ All Skill Tracks](../../README.md) · [🏠 Repo Home](../../../README.md)

Use this skill to route any autonomous vehicle question, design session, or implementation task to the exact right skill and reference manual.

## 1. Pick Your Architecture Tier First

| Goal | Tier | Primary Skills to Load |
|---|---|---|
| Daily lateral-only driving + collecting local `rlog.zst`/HEVC data ($0 extra HW) | **Setup 1: Standalone Comma Four** | `comma4-openpilot-baseline`, `comma4-training-pipeline` |
| Turnkey 880M openpilot RL models over USB 3 without Chestnut eGPU | **Setup 2: Comma Four + Orin NX via JetLink** | `jetson-orin-nx-deployment`, `comma4-openpilot-baseline`, `av-safety-gate` |
| Custom camera-only navigation + VLM reasoning + deterministic kinematic shield | **Setup 3: Custom Dual-Loop Stack** | `jetson-orin-nx-deployment`, `frontier-ad-models`, `university-av-stacks`, `av-architecture-review`, `av-safety-gate` |
| Offline auto-labeling, NR-RFT intervention mining, or teacher-student distillation | **Workstation Teacher → Edge Student** | `comma4-training-pipeline`, `frontier-ad-models`, `av-datasets-and-sim` |
| High-speed (200–300+ km/h) or scaled (F1TENTH/FSD/Drone) autonomous racing | **Motorsport & Edge Racing** | `autonomous-racing-perception`, `offline-racing-rl-and-sim`, `university-av-stacks` |
| Unstructured off-road (ag, mining, construction, forestry, defense, DARPA RACER, BARN, GOOSE) | **Off-Road & Field Autonomy** | `offroad-perception-and-traversability`, `offroad-control-commercial-and-competitions`, `university-av-stacks` |
| Designing a complete 8-layer L2++→L4 stack (Autoware 2.0, Apollo 11, zero-copy IPC, 3DGS sim, data flywheel, license audit) | **Full-Stack E2E Systems** | `e2e-stack-blueprint`, `sim-and-data-flywheel`, `av-architecture-review` |
| Deriving/choosing AV math, Lie/ESKF/SLAM/BEV/MPC/RL algorithms, ISO 26262/SOTIF/UL 4600 safety cases, or auditing against crash post-mortems & 10 invariants | **Foundations, Safety Cases & Forensics** | `av-math-and-algorithms`, `av-safety-standards-and-vmodel`, `av-failure-postmortems-and-invariants` |
| Creating or updating animated GitHub SVG docs, diagrams, charts, or READMEs | **Animated Visual Docs** | `av-svg-docs` |

## 2. Skill Directory Map

- **Core Governance, Safety & Visual Docs:**
  - `skills/core/av-architecture-review/SKILL.md` — Audit any AD architecture against the 7 safety invariants, RAM/thermal budgets, and licenses.
  - `skills/core/av-safety-gate/SKILL.md` — Mandatory 4-Gate Pre-Road Validation & ISO 11270 / panda / MADS / Frenetix review.
  - `skills/core/av-svg-docs/SKILL.md` — Permanent AutoE2E-style animated GitHub SVG design system, gotcha guards & visual QA.
- **Hardware & Openpilot:**
  - `skills/hardware-and-openpilot/comma4-openpilot-baseline/SKILL.md` — Comma four specs, openpilot 0.9.8–0.11.2, MADS, `mapd`, `Desire`, forks.
  - `skills/hardware-and-openpilot/jetson-orin-nx-deployment/SKILL.md` — Orin NX 16GB vs. Nano 8GB vs. Chestnut, JetLink USB 3, thermal/power, dual-loop RAM budgets.
- **Models, Universities & Industry:**
  - `skills/models-and-research/frontier-ad-models/SKILL.md` — Qwen-Drive-1.0, AutoE2E, Alpamayo 1.5/2-Edge, SparseWAM, BADAS-3.0, SpanVLA, ReCogDrive, Hydra-MDP.
  - `skills/models-and-research/university-av-stacks/SKILL.md` — TUM (`Frenetix`, `CommonRoad`), PoliMi AIRLab (`ActThinkAbstain`, `BTGenBot-2`, `multimodal-BT`), KIT-MRT (`KITScenes`), OpenDriveLab.
  - `skills/models-and-research/industry-av-patterns/SKILL.md` — Tesla, Waymo, Baidu Apollo, Wayve, XPeng, Zhuoyu/DJI, BYD, Mobileye, Huawei, Li Auto + 6 transferable lessons.
- **Training, Data & Simulation:**
  - `skills/training-and-data/comma4-training-pipeline/SKILL.md` — `rlog.zst`/HEVC → `openpilot.distill` → `openpilot-local-finetune` → NR-RFT → teacher distillation.
  - `skills/training-and-data/av-datasets-and-sim/SKILL.md` — Dataset & HF catalog + CARLA / CommonRoad / AlpaSim closed-loop sim.
- **Autonomous Racing (Full-Scale & Scaled):**
  - `skills/racing/autonomous-racing-perception/SKILL.md` — IAC/A2RL/RoboRacer/FSD/Drone camera perception, TUM SPARK, UNIMORE 7-cam tkDNN, RoRaTrack, event cameras, track failure modes.
  - `skills/racing/offline-racing-rl-and-sim/SKILL.md` — Offline RL/IL (AssettoCorsaGym, IQL, End2Race, RLPP), Sony AI asymmetric vision RL, TRI drift control, Cosmos 3 Nano, DiffDreamer, AutoMoT/FlashDrive, racing datasets.
- **Off-Road & Field Autonomy:**
  - `skills/offroad/offroad-perception-and-traversability/SKILL.md` — 76–81 GHz 4D imaging radar, thermal IR, DINOv3/SigLIP2/SAM3, PIVOT/VAMOS/MAT, GOOSE 2D/3D winning levers (PTv3+PPT), ORAD-3D/STONE/GOOSE-Ex/FoMo/LiDARDustX datasets.
  - `skills/offroad/offroad-control-commercial-and-competitions/SKILL.md` — `elevation_mapping_cupy` v2.2.0, CVaR-MPPI with GP residuals, Bekker pressure-sinkage monitor, Project Chrono 10.0 / Verti-Bench, BARN/DARPA RACER/FRE/IGVC strategies, commercial retrofit playbooks.
- **Full-Stack E2E Architecture, Middleware & Data Flywheel:**
  - `skills/full-stack-architecture/e2e-stack-blueprint/SKILL.md` — Autoware 2.0 Generator–Selector, Apollo 11.0, CARMA3, ROS 2 Jazzy/Lyrical, `Zenoh`/`iceoryx2`/`dora-rs`, `GLIM`/`acados`/`ad-rss-lib`, edge runtimes, DBW & 3-Layer Commercial License Audit.
  - `skills/full-stack-architecture/sim-and-data-flywheel/SKILL.md` — CARLA 0.10.0 UE5, `tier4/AWSIM`, Isaac Sim/Lab, `AlpaSim+NuRec`, `Cosmos 3`, `HUGSIM`, retired-sim guardrails, and `MCAP`/`Lichtblick`/`Rerun`/`CVAT`/`Potato`/`FiftyOne` data flywheel.
- **Foundations, Mathematics, Safety Standards & Failure Forensics:**
  - `skills/foundations-and-forensics/av-math-and-algorithms/SKILL.md` — Standardized `Input → Process → Output → Example → Production Usage` matrix across Lie theory, ESKF/IESKF, GTSAM/Ceres/OSQP/`acados`, SGM/`ORB-SLAM3`/`Patchwork++`/`FAST-LIO2`, `CenterPoint`/`BEVFormer`/`BEVFusion`/`MapTR`/`ByteTrack`, `VectorNet`/`QCNet`, Hybrid A\*/Frenet/EM Planner/CILQR/Stanley, `UniAD`/`DiffusionDrive`/`OmniRe`/`RAF-VLA`, and DAgger/MaxEnt IRL/DPO/GRPO/RAD.
  - `skills/foundations-and-forensics/av-safety-standards-and-vmodel/SKILL.md` — 40-year evolution (1985–2026), PTP/AVB time sync, Autoware/Apollo/openpilot safety boundaries, V-Model (MIL→SIL→PIL→HIL→VIL + Shadow Data Engine), and interlocking `ISO 26262` / `ISO 21448 SOTIF` / `ISO 34503 ODD` / `ANSI/UL 4600` / `RSS`.
  - `skills/foundations-and-forensics/av-failure-postmortems-and-invariants/SKILL.md` — Uber ATG (2018), Cruise SF (2023), Tesla Autopilot (2016/2018) crash post-mortems, 5 methodological anti-patterns (`AD-MLP`, causal confusion, L2 mode averaging, VLA mismatch, ABI rot), and the **10 Non-Negotiable Engineering Invariants**.

## 3. Master Reference

Always consult [`../../../docs/00_MASTER_GUIDELINES.md`](../../../docs/00_MASTER_GUIDELINES.md) and [`../../../GLOSSARY.md`](../../../GLOSSARY.md) before finalizing any architectural decision.
