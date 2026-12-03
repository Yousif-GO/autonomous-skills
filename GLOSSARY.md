# Autonomous Driving Domain Glossary

<p align="center">
  <img src="./Media/tracks/track-core-navigator.svg" alt="Autonomous Skills Navigation Map" width="100%">
</p>

> **Navigation:** [🏠 Repo Home](./README.md) · [🧭 Skills Map](./skills/README.md) · [📚 Reference Manuals](./docs/README.md)

Canonical vocabulary shared across all skills in `autonomous-skills`.

- **ActThinkAbstain:** Complexity-aware adaptive VLA inference framework (PoliMi AIRLab, MIT) that classifies each scene into **Act** (fast reactive loop), **Think** (wake gated VLM), or **Abstain** (conservative fallback / alert).
- **Chestnut eGPU:** comma.ai's official external GPU dock (ASM2464PD USB-to-PCIe + AMD RX 9060 8GB, 288 GB/s GDDR6) for running 880M openpilot models via tinygrad.
- **Closed-Loop Reality Gap:** The documented collapse of policies scoring high on open-loop metrics (ADE/FDE, non-reactive NAVSIM PDMS/EPDMS 88.6–91.7) down to 9–68% turn pass rates in closed-loop simulators due to covariate shift and compounding steering errors.
- **comma four:** comma.ai's compact automotive windshield computer (Snapdragon 845 MAX, dual OX03C10 2.5 MP 140 dB HDR road cameras [wide + narrow], interior IR DM camera, integrated Red Panda CAN FD, auxiliary USB 3.1 Gen 2 port, 128 GB storage).
- **`Desire` Vector:** Openpilot `modeld` input vector (100 values representing 5 seconds of maneuver intent such as keep lane, lane change, or turn) — the safest interface for injecting slow VLM or Behavior Tree navigation decisions.
- **Frenetix:** High-performance C++/Fortran Frenet trajectory planner and single-track kinematic feasibility checker from TUM-AVS (`pip install frenetix`), used as a 20–50 Hz CPU safety shield on Jetson Orin NX.
- **JetLink (`zoompilot/jetlink`):** Community USB 3 transport and inference server allowing comma devices running `zoompilot` or `StarPilot` to offload 880M openpilot driving models to Jetson, Mac, Linux, or mobile hosts with `< 1.0 s` fallback.
- **MADS (Modular Assistive Driving System):** Community openpilot lateral-only decoupling (sunnypilot / zoompilot; equivalent to FrogPilot's Always-On Lateral) keeping automated steering independent of longitudinal speed control (human pedals or stock ACC).
- **`mapd`:** Offline OpenStreetMap tile layer (`@pfeiferj`) providing road geometry, curve lookahead, fork topology, and speed limits without cloud HD maps.
- **NR-RFT (Negative-Recovery Reinforcement Fine-Tuning):** Post-training recipe (Motional `SpanVLA`) that pairs suboptimal ("negative") pre-intervention trajectories with expert recovery trajectories to fix covariate-shift drift.
- **Panda (`opendbc/safety/`):** Hardware-enforced CAN safety gate aligned with **ISO 11270** and **ISO 15622** (steering torque ceilings, torque ramp rates, driver override detection, watchdog timeouts, max 0.9 s per 1 m lateral deviation). Never weakened or bypassed.
- **PDMS / EPDMS:** Predictive Driver Model Score / Extended PDMS from NAVSIM v1/v2 (non-reactive simulation benchmarks).
- **SD-Map Prior:** Lightweight Standard-Definition map geometry (e.g., OpenStreetMap / Mobileye REM ~10 KB/km) fused with forward cameras to stabilize lane centering on unmarked roads and highway splits.
- **VLA / WAM:** Vision-Language-Action model (`Qwen-Drive-1.0`, `Alpamayo`, `SpanVLA`) / World-Action Model (`SparseWAM`, `Huawei WEWA`).
- **A2RL Vmax:** IROS 2026 long-range (300 m) autonomous racing 3D benchmark (305k LiDAR, 386k radar, 38,545 3D boxes, Yas Marina); omits public RGB streams.
- **Asymmetric Recurrent Actor-Critic:** Sony AI vision-only racing RL architecture where the simulator critic sees privileged global state while the deployed actor uses only ego-centric RGB, IMU/telemetry, and recurrent memory.
- **AutoMoT:** Asynchronous Mixture-of-Transformers VLA (4B Understanding + 1.6B Action Expert via KV-cache) decoupling slow strategic reasoning from fast waypoint decoding.
- **BETTY Dataset:** MIT-PITT-RW 32 TB multi-camera + LiDAR full-scale racing dataset across 6 tracks including 63 m/s crashes and GPS-denied zones.
- **FlashDrive:** Z Lab inference acceleration stack cutting `Alpamayo-1.5-10B` latency 4.7× (717 ms → 151 ms on RTX PRO 6000; still ~10.5 m blind travel at 250 km/h).
- **RLPP (`ForzaETH/rlpp`):** Residual RL controller trained atop pure pursuit for zero-shot sim-to-real RoboRacer transfer.
- **RoRaTrack:** Multi-camera IAC road segmentation benchmark capturing high-speed motion blur and single-camera hardware failure adaptation.
- **SPARK (`TUMFTM/SPARK-camera-det`):** TUM 45 Hz unrectified FP16 TensorRT YOLO-keypoint + EPnP/SQPnP monocular 3D pose estimator exploiting identical spec-car geometry for low-covariance opponent heading.
- **tkDNN (`ceccocats/tkDNN`):** UNIMORE Racing's custom TensorRT inference library executing batched 7-camera 2D detection in 4.5 ms on RTX 6000 Ada.
- **4D Imaging Radar (76–81 GHz):** Solid-state all-weather off-road sensor measuring range, azimuth, elevation, and Doppler velocity through dust, mud, smoke, rain, and vegetation (e.g., Arbe Off-Highway, bitsensing AIR4D, Continental ARS 548, Sensrad Hugin A3).
- **Bekker Pressure-Sinkage Monitor:** Lightweight runtime terramechanics assurance monitor with analytical upper-confidence bounds verifying sinkage and rollover margins independently of the primary planner.
- **CVaR-MPPI (Posterior-Function Sampling):** Risk-aware sampling controller holding online GP dynamics residual functions fixed across the full horizon via Random Fourier Features and minimizing Conditional Value-at-Risk (CVaR) of obstacle-clearance shortfall.
- **FFM (Field Foundation Model):** FieldAI's embodiment-agnostic, physics-grounded Belief World Model reasoning over 3D affordances under uncertainty without maps or GPS.
- **GOOSE / GOOSE-Ex / GOOSELoc:** Fraunhofer IOSB / UniBW Munich / Koblenz multi-platform outdoor segmentation (64 fine / 11 coarse classes across MuCAR-3, Liebherr excavator ALICE, Spot v1/v2) and 4-season aerial cross-view localization benchmarks.
- **MAT (Motion-Aware Traversability):** SAIR Lab (RSS 2026) velocity-conditioned truncated Gaussian terrain cost model evaluated analytically online, enabling dynamic ditch-jumping and −75% path detours.
- **PIVOT:** Barfoot Group (Sept 2026) hybrid off-road architecture keeping fast geometric planning nominal while selectively invoking a physically grounded VLM to revise local C-BIT* costmaps (raising mixed-terrain autonomy from 59.6% to 97.0%).
- **PTv3 + PPT (Point Prompt Tuning):** EARTHBRAIN ICRA 2025 GOOSE 3D winning method pairing Point Transformer v3 with platform-conditioned decoupled normalization and CLIP language-anchored alignment across heterogeneous LiDAR fleets.
- **VAMOS:** Hierarchical outdoor navigation architecture pairing a PaliGemma2-3B VLM planner with embodiment-specific affordance critics (3× higher single-robot navigation success).
- **Verti-Bench / Verti-WM:** GMU RobotiXX Project Chrono benchmark (100 real-boulder worlds × 10 tasks, 9 vehicle scales) and physics-aided exteroceptive world model accelerating off-road RL by 23.6×.
- **Autoware 2.0 Generator–Selector:** Autoware 2.0 (Nov 2026) hybrid planner architecture running rule-based, pure E2E (`AutoE2E`, `Meteor`, `OnePlanner`, `LatentDrive`), and hybrid trajectory generators concurrently under a deterministic selector.
- **Eclipse `iceoryx2`:** Rust-written, thread-less true zero-copy shared-memory IPC delivering constant sub-microsecond latency across >4 GB/s multi-camera streams (intra-host; pair with `Zenoh` across ECUs/networks).
- **`GLIM` (MIT):** GPU-accelerated, sensor-agnostic multi-scan factor-graph SLAM (`v1.2.2`, CUDA 12/13 & Jetson Orin) serving as a commercially permissive alternative to GPL `FAST-LIVO2` and `ORB-SLAM3`.
- **Lichtblick / Rerun / MCAP:** Open-source multimodal data flywheel core — `MCAP` (default ROS 2 / Isaac ROS chunked log container), `Lichtblick` (open-source BMW-backed Foxglove fork), and `Rerun v0.44` (Rust `.rrd` columnar temporal DB with SQL, dataloaders & MCP log inspection).
- **`Omniverse NuRec` / `AlpaSim`:** NVIDIA's open-source 3D Gaussian Splatting (`3DGUT` / `NCore`) neural reconstruction and closed-loop E2E policy testing microservices stack.
- **`acados` / `ad-rss-lib`:** Real-time embedded nonlinear MPC compiler (`acados`, BLASFEO/HPIPM/OSQP + `leap-c`) and Intel's LGPL-2.1 Responsibility-Sensitive Safety (`ad-rss-lib`) mathematical Doer-Checker.
- **AD-MLP (Open-Loop Evaluation Fallacy):** Zhai et al. (`arXiv:2305.10430`) demonstration that a blind ego-kinematics-only MLP matches complex E2E planners on nuScenes open-loop L2 error (~75% straight driving), proving open-loop L2 must never gate deployment.
- **ANSI/UL 4600 & Live SPIs:** Goal-based autonomous vehicle safety-case standard (Goal Structuring Notation: Claims → Arguments → Evidence) requiring live fleet Safety Performance Indicators (SPIs) to falsify assumptions before harm accumulates.
- **ISO 21448 (SOTIF) & ISO 34503 (ODD):** Zero-fault safety standard partitioning scenarios into 4 Areas to eliminate triggering conditions and foreseeable misuse (paired with ISO 34503 machine-readable Scenery / Environmental / Dynamic ODD taxonomies).
- **Micro Lie Theory ($SO(3), SE(3), S^3$):** Singularity-free manifold algebra ($\text{Exp}/\text{Log}$, $\oplus/\ominus$, Adjoint $\text{Ad}_X$) required for all 3D rotation/pose estimation, IESKF (`FAST-LIO2`), `ORB-SLAM3`, `GTSAM`, and `manif`.
- **Patchwork++ / `FAST-LIO2` / `ORB-SLAM3`:** Canonical geometric perception/SLAM modules — >40 Hz adaptive LiDAR ground segmentation (`Patchwork++`), native 6-axis IMU direct IESKF odometry (`FAST-LIO2`), and multi-map Atlas visual-inertial SLAM (`ORB-SLAM3`).
- **`RAF-VLA` / `DriveDPO` / `GRPO`:** 2025–2026 VLA/E2E post-training alignment suite — future-latent representation alignment dropped at inference (`RAF-VLA`, 1 ms overhead), preference optimization (`DriveDPO`/`TakeAD`), and Group Relative Policy Optimization (`GRPO`).
