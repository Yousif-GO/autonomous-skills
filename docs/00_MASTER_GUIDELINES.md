# Master Guidelines for Autonomous Driving Development (Comma Four + Jetson Orin NX 16GB)

> **Navigation:** [📚 All Manuals](./README.md) · [🧭 Skills Map](../skills/README.md) · [🏠 Repo Home](../README.md)

<p align="center">
  <img src="../Media/charts/flow-4-safety-gates.svg" alt="Mandatory 4-Gate Pre-Road Validation Protocol" width="100%">
</p>

> **Purpose:** This document is the canonical starting point and operating manual for **all future autonomous driving conversations, architecture designs, training pipelines, and on-car experiments** in this workspace (`/home/yousif/antigravity ws/f2`). Every engineer and AI assistant working in this repository MUST read and follow the invariants, hardware realities, licensing rules, and 4-gate safety validation protocol defined here.

---

## 1. Workspace Map & Knowledge Base Index

| Path | Contents |
|---|---|
| `docs/00_MASTER_GUIDELINES.md` | This file — core invariants, decision rules, safety gates, and conversation kickoff checklist |
| `docs/01_HARDWARE_AND_OPENPILOT_BASELINE.md` | Comma Four, Jetson Orin NX 16GB vs. Chestnut eGPU, thermal limits, openpilot 0.9.8–0.11.2, MADS, mapd, panda ISO 11270, fork matrix |
| `docs/02_FRONTIER_MODELS_AND_BENCHMARKS.md` | Qwen-Drive-1.0, Autoware AutoE2E, NVIDIA Alpamayo 1.5 / Alpamayo2-Edge, SparseWAM, BADAS-3.0, ReCogDrive, Hydra-MDP, SpanVLA, closed-loop reality gap |
| `docs/03_UNIVERSITIES_AND_RESEARCH_STACKS.md` | TUM (Frenetix, CommonRoad, EthicalTrajectoryPlanning, SPARK, FM-AD-Survey), PoliMi (AIRLab ActThinkAbstain, BTGenBot-2, multimodal-BT, ROAMFREE; AIDA/PoliMOVE), KIT-MRT (KITScenes, SDTagNet), OpenDriveLab, SJTU AutoLab |
| `docs/04_INDUSTRY_ARCHITECTURES.md` | Tesla FSD v13–v15, Waymo 6th-Gen/EMMA/WWM, Baidu Apollo, Wayve, XPeng, Zhuoyu/DJI, BYD God's Eye, Mobileye, Huawei ADS 4.0 WEWA, Li Auto MindVLA-U1, Motional SpanVLA — and transferable lessons |
| `docs/05_DESIGN_AND_TRAINING_PIPELINE.md` | Concrete 3-tier implementation blueprints (Standalone, JetLink, Custom Dual-Loop), comma four data/distillation/NR-RFT training pipeline, and mandatory 4-gate pre-road validation |
| `docs/06_DATASETS_AND_HF_CATALOG.md` | All public datasets & Hugging Face repos with exact URLs, licenses, sizes, gating status, and selective download commands |
| `docs/07_AUTONOMOUS_RACING_RESEARCH.md` | 2024–2026 IAC/A2RL/RoboRacer/FSD/Drone camera perception, TUM SPARK, UNIMORE tkDNN, Sony AI vision RL, TRI drift, Cosmos 3 Nano |
| `docs/08_OFFROAD_AUTONOMOUS_SYSTEMS.md` | 2025–2026 4D imaging radar, DINOv3/GOOSE 2D/3D, PIVOT/VAMOS/MAT, CVaR-MPPI, Bekker, Project Chrono 10.0, BARN/RACER, commercial retrofits |
| `docs/09_COMPLETE_2024_2026_RESEARCH_INDEX.md` | Master verified index of **127 GitHub repos**, **81 arXiv PDFs**, and **33 Hugging Face hubs** across every domain |
| `docs/10_E2E_FULL_STACK_BLUEPRINT.md` | Complete 8-layer open-source E2E stack (Autoware 2.0, Apollo 11.0, Zenoh/`iceoryx2`/`dora-rs`, `GLIM`/`acados`/`ad-rss-lib`, CARLA UE5/NuRec, `MCAP`/`Rerun`/`FiftyOne`, 3-layer license audit) |
| `docs/11_AV_ENGINEERING_MASTERY_AND_POSTMORTEMS.md` | 40-year AV blueprint (1985–2026), Lie/ESKF/SLAM/BEV/MPC/RL math matrix, ISO 26262/SOTIF/ISO 34503/UL 4600/RSS, Uber/Cruise/Tesla post-mortems & **10 Non-Negotiable Engineering Invariants** |
| `comma_recordings/` | Local comma four drive logs (`rlog.zst`, `fcamera.hevc`, `ecamera.hevc`, `turn_study`, `drive_*`) |
| `sunnypilot/`, `auto_e2e/`, `Qwen-Drive-1.0/` | Primary local source trees (also symlinked under `repos/`) |
| `repos/` | Shallow clones of all openpilot, frontier model, university, and industry GitHub repositories |
| `papers/` | Downloaded arXiv research paper PDFs for offline reference |
| `huggingface/` | Downloaded Hugging Face model & dataset cards (`README.md` + API metadata) |
| `scripts/` | Automation scripts for repo sync, paper downloads, and selective dataset/weight fetching |

---

## 2. Non-Negotiable Safety & Engineering Invariants

Every future design, code change, model export, or on-car experiment MUST obey these 7 hard rules:

1. **Lateral-Only Authority (MADS / Always-On Lateral):** Keep longitudinal speed control under the human driver's pedals or stock factory Adaptive Cruise Control (ACC). Do **not** couple experimental neural longitudinal control unless explicitly validating in a closed-loop simulator or closed course.
2. **Never Weaken `opendbc/safety/` (Panda ISO 11270 / ISO 15622):** The comma four's integrated Red Panda enforces vehicle-specific steering torque ceilings, torque ramp rates, driver override detection, and watchdog timeouts (constraining max lateral actuation to 0.9 s per 1 m lateral deviation). Never bypass, relax, or disable panda safety checks or interior IR driver monitoring. (Modifying `opendbc/safety/` also forfeits openpilot trademark usage and mandates passing the full safety test suite.)
3. **Sub-1-Second Fail-Safe to On-Device Small Model:** Any external compute link (Jetson Orin NX over USB 3 via JetLink or custom bridge) MUST trigger a `TAKE CONTROL` alert and fall back to the comma four's on-device small model within `< 1.0 s` if the USB 3 cable is unplugged or inference stalls.
4. **Never Put Autoregressive VLM Decoding in the 10–20 Hz Steering Loop:** Follow the industry consensus (Tesla, XPeng VLA 2.0, Huawei WEWA, Li Auto MindVLA-U1, PoliMi ActThinkAbstain): run a fast vision-to-curvature/trajectory model at 10–20 Hz, gate any quantized VLM to 0.5–1 Hz on complex maneuvers only, and emit discrete `Desire` commands or Behavior Tree states rather than raw steering angles.
5. **Wrap Neural Outputs in a Deterministic Kinematic Shield:** Always validate neural waypoints/curvature through a single-track kinematic feasibility filter (e.g., **TUM Frenetix** on the Orin NX 8-core CPU) enforcing vehicle wheelbase, maximum curvature, and lateral jerk limits before forwarding commands to comma four.
6. **Respect the Open-Loop vs. Closed-Loop Reality Gap:** Open-loop ADE/FDE and non-reactive NAVSIM PDMS/EPDMS scores do **not** guarantee closed-loop driving survival (models scoring 88.6–91.7 EPDMS drop to 9–68% turn pass rates in closed-loop simulators). No model goes on-car without passing **all 4 validation gates** (Offline Shadow Replay → Closed-Loop Sim → On-Car Shadow Telemetry → Hardware Fail-Safe Drill).
7. **Respect Hardware & Thermal Envelopes:**
   - **Jetson Orin Nano** caps at **8 GB RAM** (67 TOPS INT8 sparse, no hardware video encoder).
   - **Jetson Orin NX 16GB** delivers **157 TOPS INT8 sparse**, **102.4 GB/s** memory bandwidth, **16 GB unified LPDDR5**, 2× NVDLA v2, and hardware H.265/AV1 codecs in Super Mode (up to 40 W, JetPack 6.2+/7.2).
   - **Thermal Derating:** Fanless enclosures rated to 55 °C at 15–25 W derate to **35 °C ambient at 40 W**. In-cabin automotive installs MUST use active cooling (e.g., Seeed reComputer Robotics J4012, −20 °C to 60 °C, 19–54 V DC) or drop to the 25 W power mode in summer heat.
   - **Power Isolation:** Power the Orin NX from a dedicated automotive 12 V → 19–24 V (≥60 W) ignition-managed DC-DC supply, completely separate from comma four's OBD-C power.

---

## 3. Licensing & Compliance Quick-Check

Before incorporating weights or datasets into any pipeline, check the license boundary:

| Resource | Code License | Weights / Data License | Commercial OK? |
|---|---|---|---|
| **Qwen-Drive-1.0** (`Qwen/Qwen-Drive-1.0-4B`) | Apache-2.0 | Apache-2.0 | Yes |
| **Baidu Apollo-Vision-Net** | Apache-2.0 | Apache-2.0 | Yes |
| **TUM Frenetix / CommonRoad** | BSD / LGPL / MIT (per repo) | N/A | Check per repo |
| **PoliMi AIRLab** (`ActThinkAbstain`, `BTGenBot-2`, `multimodal-BT`) | MIT | MIT | Yes |
| **Autoware AutoE2E** | Apache-2.0 | **CC BY-NC-SA 4.0** (nuPlan/Motional) | Code only (weights NC) |
| **NVIDIA Alpamayo 1.5 / Alpamayo2-Edge** | Apache-2.0 | **OpenMDW-1.1** (non-commercial) | Code only (weights NC) |
| **NVIDIA PhysicalAI-AV** | Apache-2.0 | Gated NVIDIA AV (non-commercial) | No |
| **Waymo WOD-E2E / Wayve LingoQA & Scenes / nuPlan / Argoverse 2 / INDUS-AD** | Apache-2.0 / MIT | Non-commercial / CC BY-NC-SA 4.0 | Research only |

---

## 4. Architecture Selection Decision Matrix

| Goal | Recommended Setup | Primary Compute | Key Stack |
|---|---|---|---|
| Reliable daily lateral-only driving + collecting local training data | **Setup 1: Standalone Comma Four** | Comma Four (SD845 MAX) | `sunnypilot` / `FrogPilot` / `zoompilot` + MADS + `mapd` + `klebeer/openpilot-local-finetune` |
| Turnkey 880M RL driving models without buying Chestnut eGPU | **Setup 2: Comma Four + Orin NX via JetLink** | Comma Four + Orin NX 16GB (USB 3) | `zoompilot/main` (or StarPilot) + `zoompilot/jetlink` + `jetlink-model-index` + MADS |
| Custom camera-only navigation + VLM reasoning + kinematic safety | **Setup 3: Custom Dual-Loop Research Stack** | Comma Four + Orin NX 16GB (USB 3) | Fast 10–20 Hz (`SparseWAM` / front-adapted `AutoE2E` / JetLink 880M) + CPU 20–50 Hz (`TUM Frenetix`) + Gated 0.5–1 Hz (`4-bit Qwen-Drive-1.0` + `ActThinkAbstain` + `multimodal-BT` → `Desire`) |
| Offline auto-labeling & policy distillation | **Workstation Teacher → Edge Student** | Desktop GPU (≥24 GB VRAM) → Comma Four / Orin NX | Teacher (`Qwen-Drive-1.0` / `AutoE2E` / `Hydra-MDP`) → Distill onto local `comma_recordings/` + NR-RFT intervention mining |

---

## 5. Checklist for Starting Any New Autonomous Driving Conversation

When beginning a new task in this workspace, state or verify:
1. **Target Setup:** Setup 1 (Standalone Comma Four), Setup 2 (JetLink), Setup 3 (Custom Dual-Loop), or Offline Training/Evaluation?
2. **Camera & Sensor Scope:** Dual forward comma four cameras only (wide + narrow OX03C10 2.5 MP 140 dB HDR), or additional USB/CSI cameras on Orin NX?
3. **Target Control Output:** Openpilot `Desire` maneuver vector, bounded lateral curvature/path into `plannerd`, or offline evaluation metrics?
4. **Validation Gate:** Which of the 4 validation gates (Shadow Replay, Closed-Loop Sim, On-Car Shadow, Fail-Safe Drill) is the exit criterion for this task?
5. **Local Data Used:** Which segments under `comma_recordings/` (e.g., `turn_study`, `drive_6cc4d61`, `drive_9cf7383`, `last_drive`) are in scope?
