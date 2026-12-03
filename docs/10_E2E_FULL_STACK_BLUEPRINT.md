# Open-Source Blueprint for Designing an End-to-End Autonomous Driving Stack (Late 2026)

<p align="center">
  <img src="../Media/tracks/track-8layer-fullstack.svg" alt="8-Layer Open-Source End-to-End Autonomous Driving Stack & Offline Data Flywheel" width="100%">
</p>

> **Navigation:** [📚 All Manuals](./README.md) · [🏗️ Full-Stack Track](../skills/full-stack-architecture/README.md) · [🏠 Repo Home](../README.md)

Following the November 2026 release of **Autoware 2.0**, the open-sourcing of **NVIDIA Isaac Sim**, **AlpaSim**, **Omniverse NuRec**, and the **Alpamayo** VLA family, alongside **comma.ai openpilot's** shift to world-model planning, the open-source ecosystem has converged on **hybrid end-to-end architectures**. A learned E2E or VLA policy generates driving trajectories directly from multi-camera/multi-modal streams, while deterministic zero-copy middleware, mathematical safety checkers (`ad-rss-lib`, `CommonRoad`), nonlinear MPC (`acados`), and drive-by-wire (DBW) safety firmware enforce kinematic feasibility and functional safety.

> **Three Late-2026 Operational Caveats:**
> 1. **Code vs. Weight/Dataset Licensing:** Permissive MIT/Apache-2.0 code routinely sits beside non-commercial weights (`DiffusionDrive` HF metadata says `apache-2.0` while its Model Card says Non-Commercial; `Alpamayo 1` weights = non-commercial OpenMDW-1.1) and non-commercial corpora (`nuScenes`, `Waymo Open`, `Argoverse 2`).
> 2. **Open-Loop L2 Is Unreliable for Safety:** Photorealistic reactive closed-loop simulation (3DGS / UE5 / HDRP) is mandatory before on-vehicle deployment.
> 3. **Retire Deprecated Simulators:** Do **not** base new stacks on **Gazebo Classic 11** (EOL Jan 29, 2025), **LGSVL/SVL** (suspended Jan 2022), **Microsoft AirSim** (superseded), or **`autowarefoundation/AWSIM-Labs`** (archived read-only Jan 11, 2026 — use `tier4/AWSIM`).

---

## 1. The 8-Layer Architecture & Real-Time vs. Offline Split

Separating the **On-Vehicle Real-Time Stack (Layers 1–7)** from the **Offline Data & Simulation Flywheel (Layer 8)** prevents treating a neural checkpoint as a deployable vehicle system. Six raw camera streams (~35 MB/frame @ 20 fps) push **>4 GB/s** across inter-process memory, overwhelming serialized transports and demanding zero-copy IPC (`iceoryx2`, `dora-rs`, `Zenoh`).

---

## 2. Full Open-Source Autonomous Driving Platforms

| Platform | Late-2026 Release / Status | Paradigm | Middleware / Runtime | Compute & OS Targets | License | Primary Use Case & Caveats |
|---|---|---|---|---|---|---|
| **Autoware (Core, Universe & 2.0)** | Core v1.9.0 (Jun 2026); **Autoware 2.0** (Nov 2, 2026) | Modular, Pure E2E & **Hybrid Generator–Selector** | ROS 2 (Humble, Jazzy, Lyrical); DDS / Zenoh | Ubuntu 22.04/24.04/26.04; NVIDIA, Renesas, multi-vendor | **Apache 2.0** | L2++ to L4 shuttles, buses, robotaxis. Core installs via `apt`; Universe needs source build. Includes AD API (14 function groups), Index CLI, OpenODD Reference Designs & HF/S3 AI model manifests. |
| **Baidu Apollo** | **Apollo 11.0** (Jan 30, 2026); GitHub tags stop at `v9.0.0` | Modular (reported ASIL D framework cert. Jan 2025) | C++ / Docker runtime | Ubuntu 18.04–22.04; NVIDIA CUDA 11.8, AMD ROCm 5.1, ARM/Orin | **Apache 2.0** | Low-speed functional AVs (11.0) & single-Orin L4 (10.0, −50% compute). Heavy multi-10 GB Docker; newer weights tied to Baidu cloud. |
| **comma.ai openpilot** | Rolling releases (Oct 2026 880M model) | Camera-only E2E World Model + `acados` MPC | Custom IPC + C safety firmware (`panda`) | comma four (\$999) + optional eGPU/Jetson | **MIT** | L2/L2+ on 300–325+ cars. GPS-free localizer, ISP offload (−0.5 W), ISO 26262-guided C safety SIL on every commit. Not for multi-LiDAR L4 urban robotaxis. |
| **USDOT CARMA3** | Active (hybrid ROS 1/2 migration) | Cooperative Driving Automation (CDA) on Autoware | Hybrid ROS 1 Noetic + ROS 2 Humble | Ubuntu Linux | Open-source (FHWA) | SAE L2–L3+ V2X / Cooperative infrastructure (pairs w/ CARMA Streets & CARMA XiL). |
| **F1TENTH / DonkeyCar / `dora-drives`** | Active community repos | RL, MPC, or modular E2E prototyping | ROS 2 (F1TENTH) / `dora-rs` (`dora-drives`) | Edge boards / desktop GPU + CARLA | MIT / Apache 2.0 | 1/10th-scale sim-to-real validation (`F1TENTH`) and CARLA E2E prototyping (`dora-drives`). |

---

## 3. End-to-End, Diffusion & VLA Driving Models (Late 2026)

Two closed-loop empirical lessons dominate: (1) continuous diffusion/flow samplers trail rule-based/anchor policies on **closed-loop comfort** due to lack of cross-timestep kinematic consistency; (2) **vocabulary-based multi-target distillation** (`Hydra-MDP++` 91.0% NAVSIM over 4,096 trajectories; `Hydra-NeXt` direct control decoding **+22.98 Driving Score / +17.49 SR** on Bench2Drive CARLA v2) yields superior closed-loop transfer.

| Model Family | Paradigm & Mechanism | Sensors | License (Code / Weights) | Closed-Loop Readiness |
|---|---|---|---|---|
| **AutoE2E v1.0** (AWF / TIER IV, Nov 2026) | 79.9M hardware-agnostic reactive E2E (L2++ → L4) | Configurable multi-sensor | Apache-2.0 (code) / CC BY-NC-SA (nuPlan ckpts) | Integrated in Autoware 2.0; runs beyond NVIDIA |
| **Meteor / OnePlanner / LatentDrive** (TIER IV, Nov 2026) | Autoware 2.0 suite: `Meteor` (16M map-free, Cosmos Transfer trained), `OnePlanner` (6 s), `LatentDrive` (4 s) | Meteor/LatentDrive: Cam; OnePlanner: LiDAR | Open-source via Autoware 2.0 | `Meteor` targets NVIDIA/Renesas private cars; `OnePlanner` integrated; `LatentDrive` in vehicle validation |
| **UniAD 2.0** (OpenDriveLab, Oct 2025) | Hierarchical BEV (track, map, motion, occ, plan) | Multi-view cameras | Apache-2.0 | Migrated to `mmdet3d` 1.x & PyTorch 2.x; nuPlan, NAVSIM, HUGSIM, CARLA |
| **VAD / VADv2 / RAD** (HUST & Horizon) | Fully vectorized scene (no dense rasters); `RAD` adds 3DGS RL post-training | Multi-view cameras | Apache-2.0 (VAD repo) | Faster than dense BEV; Bench2Drive, HUGSIM, Senna VLM |
| **SparseDrive / V2** (Apr 2026) | Symmetric sparse perception + parallel planner w/ instance memory | Multi-view cameras | Open-source GitHub | Strong nuScenes efficiency & collision metrics |
| **DiffusionDrive** (CVPR 2025 Highlight) | Truncated diffusion policy for real-time multimodal planning | Camera & LiDAR | **MIT (code) / Non-Commercial (Model Card!)** | NAVSIM/nuScenes scripts; watch HF metadata vs. Model Card mismatch |
| **Hydra-MDP / ++ / NeXt** (NVIDIA Labs) | 4,096-trajectory vocab + human/PDM distillation; `NeXt` direct control decoder | Multi-cam + ego state | Open-source GitHub | 91.0% NAVSIM (`++`); +22.98 DS / +17.49 SR Bench2Drive (`NeXt`) |
| **Alpamayo 1 / 1.5 / 2 Edge / 2 Super** | Cosmos-Reason VLM + diffusion decoder w/ CoC traces | 2–6 RGB + ego + text | Apache-2.0 / OpenMDW-1.1 (1 = NC) | `2 Edge` (2B) runs closed-loop in Autoware 2.0; `2 Super` (34B) in CARLA UE5 |
| **OpenEMMA / ORION / AutoVLA / LVDrive** | VLM/VLA research models (Waymo EMMA repro, VAE+Chat-B2D, latent visual supervision) | Multi-cam + text | Permissive (`OpenEMMA`) / research | Long-tail QA & closed-loop Bench2Drive/NAVSIM testbeds |

---

## 4. Simulators, 3DGS Neural Reconstruction & Closed-Loop Benchmarks

- **3D Physics Simulators:**
  - **`CARLA 0.10.0+` (UE5.5):** Nanite, Lumen, Chaos suspension, potholes/camber, Mine01 off-road map, native `--ros2` (no bridge latency), Scenic 3.0, Inverted AI traffic, DLSS/NuRec/Cosmos/Autoware/Alpamayo 2 Super integrations. Needs ≥12 GB VRAM (16 GB rec.). Legacy UE4 (`0.9.16`) still maintained.
  - **`tier4/AWSIM` (Unity HDRP):** Official Autoware digital twin (`ROS2ForUnity`, GPU ray-traced LiDAR). *`AWSIM-Labs` was archived Jan 11, 2026 and VPP limited to 1 ego car — use `tier4/AWSIM` + Zenoh (`DMAVA` / `D-AWSIM`) for multi-AV.*
  - **`NVIDIA Isaac Sim 5.0+/6.x` & `Isaac Lab v2.2+`:** Open-sourced Apache-2.0 repo (Aug 2025; Omniverse Kit binaries remain closed), OpenUSD, PhysX/Newton, Replicator, native ROS 2 Jazzy & NuRec 3DGS.
  - **`Gazebo (gz-sim)` (Apache-2.0):** **Harmonic** (LTS May 2029) & **Jetty** (LTS May 2031) for headless CI (`gz-sim10-server`), SDF/URDF sensor plugins, `gz_ros2_control`. *(Gazebo Classic 11 EOL Jan 2025.)*
- **3DGS Neural Reconstruction & Generative World Simulators:**
  - **`NVIDIA AlpaSim`** (Apache-2.0, Python/gRPC) + **`Omniverse NuRec`** (`NCore` schema, `3DGUT` distorted cam/LiDAR/radar, `InstantNuRec`, `Harmonizer NIM`, `OmniDreams`/`FlashDreams`).
  - **`NVIDIA Cosmos 3 Nano`** (16B, OpenMDW-1.1; up to 11 synchronized cameras + LiDAR; used by TIER IV to train `Meteor`).
  - **`HUGSIM`** (436 3DGS scenarios; 103 Extreme unsolved @ 0.14–0.16 HD-Score), **`NeuroNCAP`** (crash-avoidance), **`Vista`** (OpenDriveLab world model).
- **Traffic, Scenario Engines & Benchmarks:**
  - `MetaDrive + ScenarioNet` (Gym + real Waymo/nuPlan/nuScenes/Argoverse scenes + native openpilot/ROS bridge), `Eclipse SUMO v1.28.0` (TraCI/`libsumo`, V2X w/ OMNeT++/ns-3, CARMA XiL), `esmini` (MPL-2.0 OpenSCENARIO 1.0–1.3 / OpenDRIVE / OSI), `scenario_simulator_v2`, `qc-openscenarioxml`.
  - **`NAVSIM v2`** (CoRL 2025 `navhard` EPDMS) + **`SimScale`** (Jan 2026 reactive co-training), **`Bench2Drive v0.0.4`** (1,100 routes, `-Robust`/`-Speed`/`-VL`), **`Waymax`** (JAX WOSAC 32× parallel rollouts, non-commercial), **`NVIDIA Halos SAFE`**.

---

## 5. Middleware, Zero-Copy IPC & OS/ROS 2 Lifecycle

<p align="center">
  <img src="../Media/charts/chart-middleware-and-licenses.svg" alt="Zero-Copy Middleware Comparison & 3-Layer Commercial License Audit Firewall" width="100%">
</p>

- **OS & ROS 2 LTS Alignment:** **ROS 2 Jazzy** (Ubuntu 24.04) has the widest package coverage in late 2026; **ROS 2 Lyrical Luth** (May 2026, Ubuntu 26.04, LTS May 2031; full Autoware support slated Jan 2027) adds `EventsCBGExecutor` (**−10–15% CPU**), swappable logging, programmatic Python bag APIs, circular bag recording (`--max-bag-files`), and URDF accel/decel/jerk limits.

| Middleware / IPC | Mechanism | Primary Strength for E2E AD | Maturity & Caveats (Late 2026) |
|---|---|---|---|
| **Fast DDS / Cyclone DDS** | OMG DDS pub/sub | Default ROS 2 RMW; universal compatibility | Multicast discovery issues on Wi-Fi/VPN; CPU serialization hit at >4 GB/s |
| **Zenoh (`rmw_zenoh_cpp`)** | Session pub/sub + query (`rmw_zenohd`) | Multi-subnet, wireless, cloud-edge & multi-AV sim (`DMAVA`) | Native RMW requires Jazzy/Lyrical (Humble uses external bridge) |
| **Eclipse `iceoryx2`** | Rust thread-less true zero-copy shared memory | Constant **sub-µs** latency at dozens of GB/s raw multi-cam | Core reliable; `rmw_iceoryx2` wrapper alpha; intra-host only (pair w/ Zenoh) |
| **`dora-rs` (v1.0)** | Rust dataflow DAG w/ Apache Arrow & CUDA IPC | Low-latency Python/Rust AI graphs + Zenoh clustering | Smaller AV ecosystem than ROS 2; includes `DORA_NAV` & `dora-drives` |
| **Eclipse `eCAL`** | C++ pub/sub + embedded `iceoryx2` | Proven automotive prototyping | Requires custom ROS 2 adapters |

---

## 6. Core Modular Libraries, Inference Runtimes & DBW Interfaces

- **3D Perception & Geometry:** `MMDetection3D` (107 vs 44 samples/s on PointPillars vs `OpenPCDet`; backbone of UniAD/VAD), `OpenPCDet` (v0.6.0+, VoxelNeXt/PV-RCNN++), `Open3D v0.20.0` (MIT, native 3DGS + Intel GPU), `PCL`, `fast_gicp`/`small_gicp`.
- **SLAM, Calibration & Solvers:**
  - `FAST-LIO2` (>100 Hz; hardware time-sync strongly recommended), **`GLIM v1.2.2` (**MIT**, GPU multi-scan factor-graph SLAM on CUDA 12/13 & Jetson Orin)**, `FAST-LIVO2` (**GPL-2.0 copyleft warning!**), `KISS-ICP` / `Kinematic-ICP` (no loop closure), `LIO-SAM` / `Interactive SLAM`, `ORB-SLAM3` (**GPLv3 copyleft warning!**), `direct_visual_lidar_calibration` (targetless).
  - Solvers: `GTSAM`, **`Ceres Solver`** (~3× faster than `g2o` on Manhattan3500 due to autodiff Jacobians), `g2o`.
- **HD Maps, Planning, Control & Formal Safety:** `Lanelet2` (BSD-3), `OpenDRIVE`, `CommonRoad` + `CR2AW-2.0` (2026), `BehaviorTree.CPP v4.9` (MIT) / `BehaviorTree.ROS2`, **`acados`** (C core + BLASFEO/HPIPM/OSQP + `leap-c` differentiable MPC; field-proven in openpilot & F1TENTH) + `CasADi` (LGPL/GPL; watch OSQP 0.5 vs 0.6 ABI clash), **`ad-rss-lib v5.x`** (LGPL-2.1 RSS Doer-Checker; research reference, no native occlusion modeling).
- **Edge AI Runtimes:** `TensorRT 10.8+` & `TensorRT Edge-LLM` (FP8/FP4 peak efficiency; lowest B200 token cost ~\$0.26/M vs ~\$0.32 ONNX Runtime), **`ONNX Runtime v1.22`** (chip-agnostic: 95%+ CUDA, ~90% OpenVINO, ~85% ROCm — ideal for Autoware 2.0), `OpenVINO 2026.2`, `Apache TVM`, `Triton Inference Server`, `tinygrad`.
- **DBW Actuation:** `opendbc` + `panda` (`SAFETY_SILENT` C firmware) + `cabana` (300+ passenger cars); `Linux SocketCAN` + `ros2_canopen` (CiA 402 — active dev, not unverified production-ready); Autoware `raw_vehicle_cmd_converter` + `redundancy_switcher_interface` + MRM stop handlers.

---

## 7. Offline Multimodal Data Flywheel

Voxel51's 2026 survey: **68%** of physical AI teams fuse ≥3 modalities, **59%** cite bad labels as #1 pain (47% harmful samples, 43% coverage gaps), and **36%** report **<50%** of labeled data reaches production.

- **Logging & Visualization:** **`MCAP`** (default ROS 2 & Isaac ROS 3.0, chunked LZ4/Zstd, indexed), **`Lichtblick`** (open-source Foxglove fork backed by BMW after Foxglove 2.0 closed source in Mar 2024), **`Rerun v0.44.0`** (Apache-2.0/MIT Rust `.rrd` columnar temporal DB, SQL/dataloaders, WebRTC, MCP agent inspection), **`PlotJuggler`** (control/MPC/IMU plotting).
- **Annotation & Curation:** `CVAT Community` (MIT, 3D cuboids + SAM 2/3, no native point-wise 3D seg), `Xtreme1` (Apache-2.0, LiDAR–cam fusion), `SUSTechPOINTS` (**GPL-3.0**, 9-DoF cuboids), `Potato` & `point_labeler` (MIT, point-wise 3D seg), `Label Studio` (Apache-2.0, VLA text/QA — OSS lacks 3D LiDAR tag), **`Voxel51 FiftyOne`** (+ FiftyOne-Rerun plugin for failure-mode slicing before paying for labels).

---

## 8. Three Reference Stack Assembly Recipes & 3-Layer License Audit

| Layer | Blueprint 1: Commercial Hybrid L2++ → L4 | Blueprint 2: Academic Pure E2E / VLA Lab | Blueprint 3: Car ADAS or 1:10th Prototyping |
|---|---|---|---|
| **Full Stack & OS** | **Autoware 2.0** (Core + Universe via Index CLI) on Ubuntu 24.04 / ROS 2 Jazzy (2027 Lyrical) | Standalone PyTorch / `MMDetection3D` or `dora-rs` on Ubuntu 22.04/24.04 | **comma.ai openpilot** (MIT) on comma four, or `F1TENTH` / `dora-drives` |
| **Middleware & IPC** | `rmw_zenoh_cpp` across ECUs + `iceoryx2` zero-copy cameras | `dora-rs` (Arrow + CUDA IPC) or native Python/gRPC | openpilot IPC (`panda` C safety) or ROS 2 Jazzy (`F1TENTH`) |
| **E2E / VLA Policy** | `AutoE2E v1.0` or `Meteor` / `OnePlanner` in Autoware 2.0 Generator–Selector | `Alpamayo 1/1.5`, `UniAD 2.0`, `VADv2`/`RAD`, `DiffusionDrive`, `Hydra-NeXt` | openpilot World Model (or 880M Big Model on eGPU/Jetson) |
| **SLAM, Control & Safety** | `GLIM` (MIT) + `Lanelet2` + `acados` NMPC + Autoware MRM + `ad-rss-lib` | `CommonRoad` + NAVSIM PDM / `Halos SAFE` | `acados` NMPC + `opendbc/safety/` C firmware on `panda` |
| **Sim & Benchmarks** | `tier4/AWSIM` + `scenario_simulator_v2` + `AlpaSim`/`NuRec` + Gazebo Harmonic CI | `CARLA 0.10.0 UE5` + `Bench2Drive v0.0.4` + `HUGSIM` + `NAVSIM v2`/`SimScale` + `Waymax` | `MetaDrive + ScenarioNet` (native openpilot bridge) or CARLA |
| **Inference & DBW** | `ONNX Runtime` or `TensorRT 10.8+` → `SocketCAN` / `ros2_canopen` / Autoware VI | PyTorch / TensorRT / Triton (offline eval) | On-device / JetLink → `opendbc` + `panda` + `cabana` |
| **Data Flywheel** | `MCAP` + `Lichtblick`/`Rerun` + `CVAT` + `FiftyOne` + `PhysicalAI-AV` & fleet logs | `Rerun` + `FiftyOne` + nuScenes, Waymo, Argoverse 2, nuPlan | `PlotJuggler` + `cabana` + `commaCarSegments` |

### Mandatory 3-Layer Commercial License Audit
1. **Binary Copyleft Check:** Never inadvertently link **GPL** packages (`ORB-SLAM3`, `FAST-LIVO2`, distributed mods of `SUSTechPOINTS`) into proprietary binaries; satisfy **LGPL** dynamic-linking terms for `ad-rss-lib` and `CasADi`.
2. **Code vs. Weight Separation:** Verify model cards, not just GitHub/HF headers (`DiffusionDrive` MIT code vs. Non-Commercial model card; `Alpamayo 1` Apache-2.0 code vs. non-commercial OpenMDW-1.1 weights).
3. **Training Data Provenance:** Train commercial production checkpoints exclusively on internal fleet data, synthetic simulation, or datasets whose terms explicitly permit commercial AV development (respecting `PhysicalAI-AV` no-redistribution / Section 3 confidentiality clauses; never use NC-only `nuScenes`, `Waymo Open`, or `Argoverse 2` for commercial weights).
