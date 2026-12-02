# Offline and Autonomous Racing Research (2024–2026): Camera Perception, Competitions, Datasets & Models

<p align="center">
  <img src="../Media/tracks/track-racing-apex.svg" alt="07_AUTONOMOUS_RACING_RESEARCH" width="100%">
</p>

> **Navigation:** [📚 All Manuals](./README.md) · [🏎️ Racing Track](../skills/racing/README.md) · [🏠 Repo Home](../README.md)

Between 2024 and late 2026, autonomous racing moved from single-car oval time trials to multi-car, wheel-to-wheel competition on Formula 1 and road-course circuits at **250–300+ km/h** across the **Indy Autonomous Challenge (IAC)**, **Abu Dhabi Autonomous Racing League (A2RL)**, **RoboRacer (F1TENTH)**, and **Formula Student Driverless (FSD)**. While LiDAR and radar remain the primary range backbones on full-scale racecars, cameras play a critical complementary role in **low-latency heading estimation**, **semantic disambiguation**, **surround-view redundancy**, and **end-to-end vision policy learning**.

---

## 1. Three Structural Caveats (Late 2026)

1. **No Single Open Dataset Solves Full-Scale Camera Racing Perception:** Flagship **A2RL Vmax** (IROS 2026) releases 305,531 LiDAR and 386,006 radar point clouds with 38,545 expert 3D boxes, yet **omits the 7 onboard Sony IMX728 RGB camera streams** from its public release. Vision researchers must combine **BETTY**, **RoRaTrack**, **RACECAR**, or simulator renderings (`AssettoCorsaGym`, `AWSIM`, `AutoDRIVE`).
2. **General-Purpose Driving VLAs Are Too Slow for 250+ km/h Closed-Loop Control:** Even after Z Lab's `FlashDrive` cuts `NVIDIA Alpamayo-1.5-10B` latency 4.7× (717 ms → **151 ms** on RTX PRO 6000), 151 ms still equals **~10.5 m of blind forward travel at 250 km/h**. VLAs today belong in **offline auto-labeling**, **scenario generation**, and **asynchronous 5–12 Hz strategic reasoning** (`AutoMoT`, `DualAD`), never in the 50–100 Hz control loop.
3. **Zero-Shot Urban-to-Racetrack Transfer Fails:** `VoxelNeXt` trained on nuScenes/Argoverse scores **near-zero AP** on A2RL Vmax, and mainstream monocular 3D baselines (`MonoDTR`, `MonoDETR`) suffer severe AP degradation on racing imagery without domain-specific training.

---

## 2. Competitions, Hardware Platforms & Winning Team Findings

| Competition & Platform | Chassis & Performance | Camera Suite | Complementary Sensors & Compute | Key 2024–2026 Milestones & Winners |
|---|---|---|---|---|
| **IAC AV-24** (successor to AV-21) | Dallara IndyCar-class; Honda 2.0 L turbo (>500 hp); ~300 km/h | 6× Allied Vision Mako G-319C RGB (2064×1544 @ 37 fps; ~360°) | 3× Luminar Iris LiDARs (~295° HFoV), up to 4 radars (front Continental ARS540, rear ZF FRGen21), dual GNSS/INS, Kistler optical | CES Jan 2024 (night oval): **1st TUM**, 2nd Cavalier. Goodwood Jul 2024: **PoliMOVE-MSU** hill-climb (66.37 s, 111.2 mph). IMS Sep 2024: **1st Cavalier** (UNIMORE 293 km/h). CES Jan 2025 (4-car oval): **1st UNIMORE**. Laguna Seca Jul 2025: **1st PoliMOVE-MSU**. Laguna Seca Sep 2026 (passing): **1st UNIMORE** (3 Corkscrew overtakes). |
| **A2RL EAV-24 / EAV-25** | Dallara SF23 Super Formula; Honda K20C1 (~500–550 hp); >3 G; >250 km/h | 7× Sony IMX728 8.4 MP 4K HDR GMSL2 (3856×2176 @ 30 fps, 120° HFoV; TUM logged 16-bit 4K Bayer scaled to 1080p up to 45 Hz) | 3× Seyond Falcon Kinetic LiDARs, 4× ZF ProWave radars, Kistler optical slip/speed, dual GNSS/INS; Neousys RGS-8805GC + **NVIDIA RTX 6000 Ada** (~65 kg stack, ~300 GB/lap) | Yas Marina Apr 2024 (4-car): **1st TUM**, Pole PoliMOVE, Fastest Lap UNIMORE. Yas Marina Nov 2025 (6-car, \$2.25M): **1st TUM** (58.183 s, within 0.61 s of ex-F1 Daniil Kvyat), 2nd TII Racing, 3rd PoliMOVE. Imola Sep 2026 (5-car EU debut): **1st Kinetiz (UAE)**, Pole UNIMORE. |
| **IAC Production Record Car** | Autonomous Maserati MC20 Coupé (PoliMOVE-MSU / AIDA) | Multi-sensor streetcar adaptation (undisclosed) | High-speed streetcar autonomy transferred from IAC | Nov 2024 (Piacenza): **285 km/h** autonomous production car record. Mar 2025 (KSC): **318 km/h (197.7 mph)** absolute autonomous land speed record. |
| **RoboRacer (F1TENTH)** | 1:10 Traxxas Slash 4x4; >90 universities | Optional RGB, RGB-D (RealSense), or event cameras (Prophesee GenX320, iniVation mDAVIS 346) | Hokuyo UTM-30LX 2D LiDAR or Livox MID-360 3D LiDAR, VESC, IMU; **NVIDIA Jetson Orin** | ETH Zurich open-source **ForzaETH Race Stack** (ROS 2/1); RL/IL competitions at ICRA 2026, IV 2026, IROS 2026. |
| **Formula Student Driverless (FSD)** | Student electric single-seaters; unknown cone tracks (≥3 m wide, ≤5 m spacing) | Stereo (Stereolabs ZED2) & monocular RGB for blue/yellow/orange cone color & 3D localization | Ouster OS1 / Velodyne / Livox LiDAR, IMU/wheel odometry; **Jetson AGX Orin / Orin Nano** | **AMZ Racing (ETH Zurich)** benchmark winner (incl. FSG 2026); sub-5 ms cone perception (BME FRT **3.13 ms**, 98.33% F1). |

### Winning Team Architectural Divergence
- **UNIMORE Racing (Modena, Prof. Marko Bertogna):** Most published camera-integrated full-scale stack — **4.5 ms** batched 2D detection across all 7 A2RL cameras on RTX 6000 Ada via `ceccocats/tkDNN`, late-fused with LiDAR (8.4 ms) and radar (<3 ms) into a Frenet dynamic-velocity tracker. Powered CES 2025 4-car win, Imola 2026 pole, and Laguna Seca Sep 2026 passing win (3 Corkscrew overtakes).
- **TUM Autonomous Motorsport:** Won CES 2024 and back-to-back Yas Marina A2RL crowns (2024, 2025) with heavily pruned LiDAR–radar fusion (200k → 4k points for modified PointRCNN in **19.8 ms**, tracking to 200 m at 70 m/s) + corner-by-corner grip maps + traction/ABS control; subsequently added **SPARK** (45 Hz monocular 3D keypoint pose) to tighten opponent heading covariance.
- **PoliMOVE-MSU (PoliMi + MSU + Alabama):** LiDAR-first / LiDAR–radar tracking (`arXiv:2608.26669`), track-constrained LiDAR registration, proactive slipstream/overtake-zone planning; won Laguna Seca Jul 2025, Goodwood 2024, and set the 318 km/h KSC record.
- **Cavalier Autonomous Racing (UVA):** Won IMS Sep 2024 (171–184 mph); pioneered formal fault-tolerant supervision (**Halo**, ACM TCPS 2024) and adversarial RL safety hardening (**CRASH**, ML4AD 2025).
- **TII Racing & Kinetiz (UAE):** TII took 2nd at A2RL 2025 car final and won A2RL AI Multi-Drone (12.032 s lap Jan 2026) via fast sim-to-track loops and online grip-aware speed planning; Kinetiz won Imola Sep 2026 by prioritizing software resilience on an unfamiliar technical circuit.

---

## 3. Camera-Based Perception Algorithms & Real-World Track Failure Modes

<p align="center">
  <img src="../Media/charts/chart-vla-latency-blind-distance.svg" alt="Perception & VLA Latency vs Blind Travel at 250 km/h" width="100%">
</p>

At 200 km/h (55.6 m/s), 100 ms latency = **5.5 m** travel; at 250 km/h (69.4 m/s), a 20 Hz LiDAR scan (50 ms) = **3.5 m** travel, with closing speeds up to 60–80 m/s against a spun car. On A2RL Vmax (`arXiv:2607.17813`), standard 3D LiDAR AP collapses past 80 m (best model `CenterPoint Voxel` hits only **32.9% AP** past 130 m; transformer/SSM models `DSVT`, `Voxel-Mamba`, `LION`, `PV-RCNN` breach 50 ms latency at 70–186 ms) and carries 0.157–0.295 rad orientation error.

### Four Specialized Camera Perception Fronts
1. **Known-Geometry Monocular 3D Keypoints — TUM `SPARK` (`TUMFTM/SPARK-camera-det`, `arXiv:2606.17936`, Apache):** Exploits identical spec-car 3D geometry. Runs FP16 TensorRT YOLO keypoints directly on **unrectified** 1080p frames (up to **45 Hz**, >2× LiDAR rate) → `EPnP`/`SQPnP` solver. Open-sources LiDAR-to-2D-keypoint auto-labeling. Trade-off: larger range error than LiDAR, but **significantly lower orientation error** + tight azimuth/elevation → assign low orientation covariance to camera and low range covariance to LiDAR/radar inside the EKF.
2. **Batched 7-Camera Late Fusion — UNIMORE (`arXiv:2609.08338`, `ceccocats/tkDNN`):** 7-cam 2D boxes in **4.5 ms** + LiDAR 8.4 ms + radar <3 ms, ArUco camera-LiDAR calibration, velocity-based radar calibration. Against a stopped car while closing at ~60 m/s (~216 km/h): first detection at **80 m**, active track at **68.81 m** (+150 ms), velocity converged to ~0 m/s at **57.35 m** (+350 ms, 1.0 s TTC), max init errors 1.03 m lon / 0.25 m lat / 0.90° yaw. *Limitation:* close side-by-side partial observations bias center estimates without 3D semantic shape priors.
3. **Missing-Camera Track Segmentation — `RoRaTrack` (`arXiv:2611.39878`):** Dual-camera cross-camera geometric attention (7 weighted losses) + Stage-2 missing left/right camera adaptation, improving both full-camera and single-camera-failure Road IoU under motion blur.
4. **Scaled Ground (FSD / RoboRacer) & Aerial Drone Vision:**
   - **FSD:** Tilting Stereolabs ZED2 upward **+3° to +4°** (with Ouster OS1 at +2° to +3°) maximizes 3–20 m cone depth without front-body occlusion or sky glare; pair TensorRT YOLOv8s with BME FRT's **3.13 ms** (98.33% F1) LiDAR classifier; avoid particle-filter FastSLAM (>2 m error).
   - **RoboRacer:** 2D LiDAR + fine-tuned YOLOv8 RGB-D inside UKF (`arXiv:2603.27207`), or **event cameras** (Prophesee GenX320 >140 dB / µs latency; iniVation mDAVIS 346 +130% VIO accuracy at high speed; `arXiv:2409.19356` & `arXiv:2602.02236`).
   - **A2RL Drone (Monocular RGB + IMU + Jetson Orin NX):** TU Delft MAVLab beat 3 world-champion FPV pilots (16.56 s lap, 100 km/h); best pipelines pair OpenVINS MSCKF (with online camera-IMU time-offset calibration) + deep gate-corner PnP + dual pose-graph semantic SLAM (>50% ATE drop: 1.075→0.412 m ellipses, 1.367→0.327 m lemniscates).

### Documented Real-World Track Failure Modes
- **Camera driver regressions, flawed >150 mph point-cloud motion compensation, and loose outlier rejection** (MIT-PITT-RW, `arXiv:2408.15425`).
- **Planar RANSAC ground segmentation collapse** on road-course elevation/camber changes (Laguna Seca Corkscrew 2025, Purdue AI Racing).
- **Multi-rate buffering delays** syncing 45 Hz cameras with 10–20 Hz LiDARs; **rear aerodynamic wing blind spot** requiring rear radar + camera coverage.
- **Extreme lighting** (CES 2024 night oval) and **cross-camera domain gaps** (FSOCO models without target-camera fine-tuning).

---

## 4. Offline RL, Vision Policies, Corporate Breakthroughs & World Models

- **Offline RL & Online Adaptation:**
  - `AssettoCorsaGym` (NeurIPS 2024): Offline SAC from human demos yields smoother control/lower jitter than scratch SAC, **but** human laps are heavily skewed (**49.1% Barcelona [455/927]** vs. **0.4% Indianapolis oval [4/927]**).
  - ICRA 2026 (`arXiv:2607.24320`): On physical RoboRacer, offline IQL retains 0% dead neurons (high plasticity) yet lags Continual Backpropagation (`CBP-n`) during rapid track shifts.
  - `End2Race` (`arXiv:2509.16894`): 94.2% safety rate, 59.2% overtake rate over 2,400 F1TENTH 8 s overtaking trials; `MEGA-DAgger` (IEEE 2024) beats individual imperfect experts; `ForzaETH/rlpp` learns residual RL over pure pursuit for zero-shot sim-to-real; `Gym-Khana` PPO (`arXiv:2610.20873`) transfers unchanged to physical 1:10 minimum-time spinout recovery.
- **Sony AI (Vision-Only Competitive Racing):** `GT Sophy` vision-only multi-car (`arXiv:2504.09021`, IEEE RA-L 2025) wins from last place against 19 opponents using **asymmetric recurrent actor-critic** (critic gets privileged global state in sim; deployed actor uses only ego RGB + IMU + recurrent memory, regularized by image aug + periodic network reinit). Followed by `SimBa` (ICLR 2025) and `SPARC` (AAAI 2026, 100 unseen cars with 1 policy).
- **Toyota Research Institute (TRI) & Stanford:** Autonomous tandem drift (Jul 2024), Reference-Free Formula Drift RL (10 cm waypoint error at up to **63° sideslip** on GR Supra / LC 500), physics-informed conditional diffusion (*One Model to Drift Them All*), and nonlinear MPC (`arXiv:2607.19484`) where high-sideslip drifting emerges naturally for ice collision avoidance without mode switching.
- **NVIDIA Physical AI Suite:** `Cosmos 3 Nano` (16B, OpenMDW 1.1: `Sim-Auto` streaming cam+LiDAR sim; `Sim-Transfer` sim depth/seg/edge → photorealistic RGB), `Alpamayo 2 Edge` (2.45B + 0.41B SigLIP2 + 0.2B diffusion expert), `Alpamayo 2 Super` (32B, AlpaGym RL on AlpaSim — offline teacher & auto-labeler), and Z Lab's `FlashDrive` (4.7× speedup on Alpamayo-1.5-10B: 717 → 151 ms).
- **World Models & Fast-Slow VLA Decoupling:** `DiffDreamer` (`arXiv:2610.31617`, 0.381 m tracking error vs 1.003 m DreamerV3; passes 16/12/8 dynamic gates vs 12/4/1 for MPC); TUM Adaptive Rollout Truncation (Sep 2026); `AutoMoT` (`Oscar-Huang/AutoMoT`, 4B Understanding + 1.6B Action Expert via KV-cache → **89.42 Driving Score / 74.09% SR** on Bench2Drive); TUM `DualAD` (ITSC 2025); `Scene-Adaptive VLA` (>50% compute savings).

---

## 5. Open Racing Datasets, GitHub Repos & Hugging Face Models

### Datasets
- **A2RL Vmax** (HF `a2rl-vmax/a2rl-vmax`, CC BY-NC 4.0): 297 scenes, 305k LiDAR / 386k radar, 38,545 3D boxes, Yas Marina (**no public RGB**).
- **BETTY** (`pitt-mit-iac.github.io/betty-dataset/`): 32 TB, >13 hrs, 6 tracks (incl. Monza, Goodwood, IMS, 63 m/s crashes & GPS-denied zones), multi-camera RGB + LiDAR + full stack.
- **RoRaTrack** (`arXiv:2611.39878`): Motion-blurred multi-camera IAC road segmentation + missing-camera splits.
- **RACECAR:** 6× Mako G-319C RGB + 360° LiDAR + radar + RTK-GNSS/IMU on 2 IAC ovals.
- **AssettoCorsaGym** (HF `dasgringuen/assettoCorsaGym`, CC BY 4.0): 64M steps (927 human laps, 50 Hz telemetry + FPV renders).
- **FSOCO & `coneScenes`:** Multi-team FSD RGB + 3D LiDAR cones.
- **TII-RATM & UZH-FPV:** >21 m/s RGB + event-camera agile drone racing.

### Key GitHub Repos & Hugging Face Checkpoints
- **GitHub:** `TUMFTM/SPARK-camera-det`, `TUMFTM/DPFT`, `TUMFTM/TAM__msgs`, `ceccocats/tkDNN`, `ForzaETH/race_stack`, `forzaeth/rlpp`, `dasGringuen/assetto_corsa_gym`, `NVlabs/alpamayo2`, `z-lab/flashdrive`, `tier4/AWSIM-Labs-with-prediction`, `Tinker-Twins/AutoDRIVE-F1TENTH-Sim-Racing`, `Jiaaqiliu/Awesome-Training-Ecosystem-for-E2E-AD`.
- **Hugging Face:** `nvidia/Alpamayo2-Edge`, `nvidia/Alpamayo2-Super`, `Cosmos3-Nano-Sim-Auto`/`Sim-Transfer`, `z-lab/Alpamayo-1.5-10B`, `Oscar-Huang/AutoMoT`, `SerValera/RaceVLA_models`, `Eachannn/VLArena`, `facebook/dinov3-vits16` (21.6M) / `convnext-small` (29M), `depth-anything/Depth-Anything-V2-Small-hf` (24.8M), `nvidia/segformer-b0-finetuned-ade-512-512`.

---

## 6. Three-Step Camera-Centric Racing Architecture Blueprint

1. **Match the Camera Primitive to the Speed Regime:** At >200 km/h, skip monolithic monocular 3D regression (`MonoDTR`/`MonoDETR`) and deploy **known-geometry 2D keypoints + PnP** (`TUMFTM/SPARK-camera-det`, low heading covariance) or **batched TensorRT 2D boxes** (`tkDNN`, 4.5 ms / 7 cams) late-fused with LiDAR + rear radar (covering the rear-wing blind spot). On FSD/RoboRacer, use FP16 TensorRT YOLOv8 / SegFormer-B0 (or event cameras) with +3°–4° ZED2 tilt and target-camera fine-tuning.
2. **Pair Real-World Camera Logs with Asymmetric Closed-Loop Pretraining:** Combine `BETTY` + `RoRaTrack` (motion-blurred RGB) and `A2RL Vmax` (300 m tracking) with **Sony AI's asymmetric recurrent actor-critic** in `AssettoCorsaGym`/`AWSIM`/`AutoDRIVE` (privileged critic, ego RGB+IMU actor) plus `Cosmos3-Nano-Sim-Transfer` for domain variation — correcting AssettoCorsaGym's 49.1% Barcelona vs. 0.4% oval skew.
3. **Confine Heavy VLAs to Offline Data Engines & Asynchronous Strategy:** Until VLA decoders run `< 20 ms` onboard, use `Alpamayo 2 Super` / `VLArena` offline for causal auto-labeling and adversarial scenarios, or run `AutoMoT`/`DualAD` asynchronously at 5–12 Hz for strategic overtake decisions while sub-10 ms camera/fusion trackers + MPC/RL handle vehicle stabilization.
