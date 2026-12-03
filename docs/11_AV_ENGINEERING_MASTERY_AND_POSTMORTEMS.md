# Autonomous Vehicles Engineering Mastery Blueprint: History, Processes, Algorithms, Mathematics, Repositories, and Failure Post-Mortems (1985–2026)

<p align="center">
  <img src="../Media/tracks/track-40yr-evolution-and-vmodel.svg" alt="40-Year AV Architectural Evolution and Interlocking Safety Stack" width="100%">
</p>

> **Navigation:** [← Reference Manuals Hub](./README.md) · [🧭 Foundations & Forensics Track](../skills/foundations-and-forensics/README.md) · [🏠 Repo Home](../README.md)

This technical blueprint synthesizes the complete autonomous vehicle (AV) engineering curriculum—spanning four decades of architectural evolution (1985–2026), automotive hardware and V-Model safety-assurance lifecycles, formal mathematical and algorithmic specifications, verified open-source repositories and canonical papers, and forensic crash post-mortems. Every major library, probabilistic estimator, classical vision operator, deep perception model, motion planner, vehicle controller, world model, and post-training RL method is specified in a standardized **`Input → Process → Output → Concrete Example → Production Usage`** schema so engineers and AI agents can select, implement, debug, and audit systems without repeating historic failures.

### Two Overriding Realities & Explicit Evidence Boundaries
1. **Hybrid Convergence:** No single paradigm dominates every constraint. Production AVs through late 2026 combine scalable foundation models (E2E neural policies, generative world models, Chain-of-Thought VLAs) with deterministic manifold geometry, calibrated multi-sensor redundancy, and formally verifiable safety envelopes.
2. **Systems Failures Dominate Model Capacity:** Real-world fatalities and fleet groundings have stemmed far more from systems-level anti-patterns—resetting tracking history on class flicker, disabling fallback braking, executing unverified post-collision pullovers, and trusting open-loop metrics—than from insufficient neural parameter count.
3. **Explicit Evidence Boundaries:**
   - Proprietary platforms (Tesla FSD, Waymo's internal production checkpoints, Wayve GAIA-3) do not release full weights, compute budgets, or reward models; reported numbers rely on technical blogs, keynotes, press releases, or third-party engineering analyses and are labeled accordingly.
   - Classical foundations whose standalone derivations are omitted here—specifically **Zhang's (2000) planar checkerboard camera calibration** and standalone mathematical derivations of model-free RL baselines (**PPO**, **SAC**)—are explicitly flagged rather than extrapolated.

---

## 1. Historical Evolution and Architectural Paradigms (1985–2026)

Autonomous driving evolved through four distinct eras, oscillating between explicit geometric modeling and statistical learning before converging in 2025–2026 on hybrid reasoning systems.

### Era 1: Dynamic Vision Pioneers and Early Neural Road-Following (1985–1995)
- **Modular / Dynamic Vision Track:**
  - **ALV (1985–1986):** 7-ton, 4.2 m platform with dedicated real-time convolution processors completing road-following and obstacle-avoidance runs across the 4.2 km Martin Marietta test track up to 20 km/h.
  - **Ernst Dickmanns (UniBW München):** 4-D dynamic vision on the 5-ton **VaMoRs** van and twin 1994 passenger vehicles **VaMoRs-P** (Mercedes S-Class SEL500) and **VITA II**. Fusing forward/backward spatio-temporal vision to track road geometry and up to 5 vehicles out to 100 m, they drove >1,000 km in live highway traffic with autonomous lane changes/overtaking, followed in 1995 by a **1,600 km Munich-to-Odense** trip driven 95% autonomously.
- **Neural Track:**
  - **ALVINN (Pomerleau, CMU, 1989):** Deployed on the Navlab Chevy van; 3-layer MLP (one hidden layer) mapping camera and laser rangefinder retinas to 45 discrete road-curvature steering units (0.5 m/s along a 400 m wooded path), later followed by Navlab 5's *"No Hands Across America"* lateral tour.
  - **Core Lesson Exposed:** Pure imitation learning suffers from **compounding errors (covariate shift)**—tiny per-step steering errors drift the car out of the demonstrated state distribution into unseen states where the policy collapses.

### Era 2: The DARPA Challenges and the Classical Modular L4 Stack (2005–2023)
- **Stanford Stanley (2005 DARPA Grand Challenge Winner):** Probabilistic terrain estimation, self-supervised road learning, and the nonlinear front-axle **Stanley** path-tracking controller.
- **CMU Boss (2007 DARPA Urban Challenge Winner — 85 km in 4h 10m):** Chevrolet Tahoe with tightly coupled Applanix GPS/IMU, Velodyne HDL-64 3D LiDAR, SICK/IBEO LiDARs, Continental ARS 300 radar, and HDR cameras. Codified the canonical **5-tier modular stack**: Perception → Mission Planning → Behavioral Executive → Motion Planning (on-road + 4D unstructured parking) → Control, built via spiral regression testing.
- **Key Algorithmic Milestones:** Stanford **Junior** popularized **Hybrid A\*** for non-holonomic search; **Werling et al. (2010)** formalized Frenet-frame jerk-optimal trajectory generation.
- **Industrialized HD-Map Era (2015–2023):** Waymo, Cruise, Baidu Apollo, and Autoware (2015; Autoware Foundation 2018) anchored modular stacks on centimeter-accurate HD maps ("virtual range extenders") while upgrading modules with deep learning (`PointPillars`, `CenterPoint`, `BEVFormer`, `BEVFusion`, `MapTR`, `VectorNet`, `LaneGCN`, `QCNet`).
- **Two Scaling Ceilings:** (1) *Interface information loss* (compressing rich perceptual uncertainty into discrete bounding boxes consumed by brittle hand-coded C++ rules) and (2) *HD map maintenance cost* restricting operations to geofenced ODDs.

### Era 3: Planning-Oriented End-to-End Neural Networks (2023–2025)
- Built upon **NVIDIA PilotNet (2016)** and **Waymo ChauffeurNet (2018)**.
- **UniAD (CVPR 2023 Best Paper)** unified tracking, online mapping, forecasting, occupancy, and planning via differentiable transformer queries optimized around planning loss; **VAD (ICCV 2023)** vectorized scene representations for runtime speed.
- **Production ADAS Shift:** According to third-party technical analyses, **Tesla FSD v12** (early 2024) replaced ~300,000 lines of rules-based C++ planning with a fleet-trained end-to-end camera-to-occupancy-to-waypoint policy, iterating through v12.5, v13 (reportedly adding multi-trip route memory with an estimated 30–50% disengagement reduction over v12), and v14 (2025–2026).
- **Solving Mode Averaging:** **DiffusionDrive (CVPR 2025 Highlight)** introduced truncated denoising around multi-modal trajectory anchors, followed by RL-constrained **DiffusionDriveV2** (late 2025).

### Era 4: Generative World Models and Reasoning VLAs (2025–2026)
- **Generative World Models:** `DriveDreamer4D`, dynamic 3DGS (`Street Gaussians`, `OmniRe / DriveStudio`), and Wayve's **GAIA-3** enabled counterfactual "what-if" closed-loop testing and cross-embodiment synthetic edge-case generation.
- **Reasoning VLAs + RL Post-Training:** **Waymo EMMA** (Gemini), **DriveVLM-Dual**, **NVIDIA Alpamayo-R1**, and **RAF-VLA** pair Chain-of-Thought semantic reasoning with GRPO / DPO / RLHF post-training for rare long-tail traffic instructions.
- **Redundant Sensor Reality:** Waymo launched fully autonomous operations with its **6th-generation Waymo Driver** (February 2026: **13 cameras, 4 LiDARs, 6 radars, External Audio Receivers [EARs]**), proving that commercial L4 pairs cognitive AI with multi-modal sensing and formal safety boundaries.

| Architectural Era | Core Signal-Flow Topology | Landmark Systems | Primary Bottleneck Solved or Exposed |
|---|---|---|---|
| **Era 1: Early Vision & Neural Nets (1985–1995)** | Camera/rangefinder → 4-D dynamic vision or 3-layer MLP → steering curvature | ALV, VaMoRs / VaMoRs-P, VITA II, ALVINN | Proved highway/road feasibility; exposed imitation-learning compounding drift |
| **Era 2: Modular L4 & HD Maps (2005–2023)** | Multi-sensor → Localization + HD Map → Perception/Tracking → Prediction → Rule/Opt Planner → Control | Stanley, Boss, Junior, Autoware, Baidu Apollo, early Waymo/Cruise | Enabled auditable urban L4; exposed hand-coded rule ceilings & HD map costs |
| **Era 3: Planning-Oriented E2E (2023–2025)** | Multi-view sensors → Unified BEV / Occupancy encoder → Differentiable query or truncated diffusion planner → Waypoints | UniAD, VAD, Tesla FSD v12–v13, DiffusionDrive | Removed inter-module bottlenecks & mode averaging; exposed imitation ceiling & open-loop traps |
| **Era 4: World Models & Reasoning VLAs (2025–2026)** | Multimodal sensors + nav → VL Reasoning Expert + World-Model rollout → Flow/Diffusion Action Expert → Formal Safety Filter | Waymo EMMA, DriveVLM-Dual, Alpamayo-R1, RAF-VLA, GAIA-3, OmniRe | Adds long-tail reasoning & RL post-training; introduces explanation–action mismatch & latency trade-offs |

---

## 2. Engineering Processes, Hardware Architecture, and Safety Assurance

### 2.1 Sensor Suites, Compute Platforms, and Time Synchronization
- **TUM EDGAR Research Platform:** 360° camera ring, 4 LiDARs (minimizing close-range lateral blind spots while maximizing front/rear reach), 3D radars (up to 250 m range, 0.1° azimuth resolution, 0.1 km/h velocity accuracy, 10 m² RCS at 200 m), GNSS-IMU, and acoustic microphones.
- **Waymo 6th-Gen Waymo Driver (Feb 2026):** 13 cameras, 4 LiDARs, 6 radars, External Audio Receivers (EARs for out-of-line-of-sight emergency sirens), redundant steering/braking actuators, and climate-adapted sensor cleaning.
- **Compute & Network Fabric:** Onboard HPCs pair high-clock multi-core CPUs (deterministic planning/control) with GPUs (neural inference), CAN/CAN-FD vehicle buses, and automotive Ethernet switches supporting **PoE**, **AVB (IEEE 802.1Qav)**, and **PTP/gPTP** clock synchronization.
- **Critical Systems Invariant:** Geometric extrinsic calibration fails in dynamic traffic unless sensors share tight temporal synchronization; timestamp skew across moving cameras and LiDARs creates severe translational fusion errors.

### 2.2 Canonical Open-Source Stack Comparison

| Architectural Dimension | Autoware Core / Universe (Apache-2.0) | Baidu Apollo (`ApolloAuto`) | comma.ai `openpilot` (MIT) |
|---|---|---|---|
| **Target Scope** | Full L4 modular, hybrid, and E2E stacks (robotaxis, buses, trucks) | Geo-fenced L4 urban/highway robotaxis & research | Supervised L2 ADAS upgrade across 300+ car models |
| **Middleware & IPC** | ROS 2 (DDS); serialization/fragmentation unless tuned (Zenoh/`iceoryx2`) | Cyber RT; zero-copy SHM intra-host, INTRA in-process, RTPS cross-host; user-level scheduler | `cereal` (Cap'n Proto) + `msgq` (zero-copy SHM) single-publisher, multi-subscriber daemons |
| **Localization & Fusion** | LiDAR map matching + GNSS/IMU via EKF; visual `Yabloc` particle filter option | LiDAR map matching + GNSS/IMU via ESKF (lower linearization error) | Camera/IMU/GNSS (`laika`, `rednose` KF) + online mount-extrinsic calibration |
| **Perception & Planning** | Multi-sensor perception + parallel lane/parking scenarios selected by proximity; MRM stops | Multi-sensor perception + EM Motion Planner (Frenet DP + Piecewise-Jerk QP); active-stage execution | E2E `supercombo` (EfficientNet-B2, 9.2M params in `modeld`) → path/lanes/leads; `dmonitoringmodeld` gaze |
| **Control & Safety Boundary** | Separate lat/lon controllers; DataSpeed DBW CAN; redundancy switcher & MRM | Separate lat/lon + hybrid integrated controller; Dreamview HMI | `controlsd` (lat/lon MPC + `torqued` TLS) → `card.py` (`opendbc`) → **`panda` C firmware** enforcing ISO 26262/11270 independently of Python |
| **Primary Pitfall** | Untuned DDS serialization latency and bandwidth overhead | Unsynchronized SHM reads/writes risking race conditions or segment-remap bugs | Strict L2 ODD boundary; requires continuous human supervision |

### 2.3 Automotive V-Model, Virtual Testing Continuum & MLOps Data Engine
1. **MIL (Model-in-the-Loop):** Mathematical control laws tested against simulated plant dynamics before production code exists.
2. **SIL (Software-in-the-Loop):** Production-intent compiled binaries on host compute against virtual sensors/traffic faster than real time—primary engine for regression & SOTIF scenario coverage.
3. **PIL (Processor-in-the-Loop):** Compiled binaries executed on target embedded CPU architecture to verify instruction-level numerics and compiler artifacts.
4. **HIL (Hardware-in-the-Loop):** Physical ECUs (and safety MCUs like `panda`) interfaced with real-time plant simulators and electrical fault injection to catch timing overruns and bus faults invisible to SIL.
5. **VIL (Vehicle-in-the-Loop) & Closed-Course:** Real vehicle (real tires/brakes/steering) coupled with synthetic virtual traffic to safely validate extreme maneuvers.
6. **Closed-Loop Fleet Data Engine (MLOps):** Candidate policies run in **Shadow Mode** without actuator authority; divergences from human driving or onboard one-class anomaly triggers upload clips → unsupervised clustering → offline foundation/4D auto-labeling (e.g., offboard LiDAR detectors like `DetZero`) → retraining → closed-loop sim/world-model gating → OTA release.

### 2.4 Interlocking Safety Standards & Formal Behavioral Envelopes

| Standard / Model | Primary Risk Domain | Core Engineering Mechanism | Key Deliverable / Acceptance Criterion |
|---|---|---|---|
| **ISO 26262:2018 (FuSa)** | Random HW faults & systematic SW malfunctions in E/E systems | HARA assigning ASIL A–D; ASIL decomposition, HW redundancy, diagnostic coverage, fault injection | Verified functional/technical safety concepts eliminating unreasonable malfunction risk |
| **ISO 21448:2022 (SOTIF)** | No-fault hazards from sensor/AI performance limits & foreseeable misuse (SAE L1–L5) | 4-Area partition: Area 1 (Known Safe), Area 2 (Known Unsafe), Area 3 (Unknown Unsafe), Area 4 (Unknown Safe); triggering-condition analysis (glare, spray) shrinking Areas 2 & 3 | Clause 10 targeted V&V + Clause 11 statistical unknown-risk validation meeting ALARP, Positive Risk Balance, or MEM ($10^{-5}$ deaths/person-yr) |
| **ISO 34503 (ODD)** | Ambiguous or unbounded operating envelopes | 3 taxonomies: **Scenery** (roads, signals), **Environmental** (weather, lighting), **Dynamic** (movable actors) | Machine-readable, testable ODD specification feeding SOTIF and safety cases |
| **ANSI/UL 4600** | Assurance gaps across ML, infrastructure, human factors & driverless operations | Goal-based instrumented safety case (Goal Structuring Notation, GSN): Claims → Arguments → Evidence | Live **Safety Performance Indicators (SPIs)** paired to claims to falsify assumptions before harm accumulates |
| **Mobileye RSS** | Unsafe longitudinal/lateral planning & right-of-way conflicts | White-box math formalizing 5 rules (no rear-ending, no reckless cut-in, right-of-way given not taken, caution in occlusion, avoid crash without causing another) | Provable safe longitudinal/lateral distance bounds + mandatory "proper response" braking/steering |

> **Artifact Unification Pattern:** Anchor ISO 26262 and ISO 21448 to shared engineering artifacts—one item definition extended with the ISO 34503 ODD, joint HARA workshops asking both *"what malfunction causes this hazard?"* (FuSa) and *"what zero-fault performance limit causes it?"* (SOTIF), and shared SIL/HIL infrastructure—all governed inside an ANSI/UL 4600 GSN safety case.

---

## 3. Comprehensive Algorithm, Mathematics, Library, and Model Mastery Matrix

### 3.1 Mathematical Foundations, Probability, State Estimation & Optimization

| Algorithm / Math / Library | Input | Process | Output | Concrete Example | Where Used |
|---|---|---|---|---|---|
| **Micro Lie Theory ($SO(3), SE(3), S^3$) & `manif`** | Group element $X \in \mathcal{M}$ and tangent increment $\boldsymbol{\tau} \in \mathbb{R}^m$ (3 DoF $SO(3)$, 6 DoF $SE(3)$) | Hat $[\boldsymbol{\omega}]_\times \in \mathfrak{so}(3)$, $\text{Exp}/\text{Log}$, $X \oplus \boldsymbol{\tau} = X\cdot\text{Exp}(\boldsymbol{\tau})$, $Y \ominus X = \text{Log}(X^{-1}Y)$, Adjoint $\text{Ad}_X$ covariance propagation | Singularity-free 6-DoF updates, minimal residuals, analytical Jacobians free of gimbal lock | $\mathbf{R}_{k+1} = \mathbf{R}_k \exp([\boldsymbol{\omega}\Delta t]_\times)$ instead of naive Euler addition | Visual/LiDAR SLAM, IMU preintegration, IESKF (`FAST-LIO2`, `ORB-SLAM3`, `GTSAM`, `manif`) |
| **EKF / ESKF / IESKF** | Prior $(\hat{\mathbf{x}}_{k-1}, \mathbf{P}_{k-1})$, high-rate IMU $(\mathbf{a}_m, \boldsymbol{\omega}_m)$, async GNSS/LiDAR/odom | EKF linearizes full state; ESKF tracks small tangent error state (cleaner quaternion kinematics); IESKF iterates manifold Gauss-Newton until convergence | Optimal posterior 6-DoF pose, velocity, IMU biases $(\mathbf{b}_a, \mathbf{b}_\omega)$, extrinsics, covariance $\bar{\mathbf{P}}_k$ | Fusing IMU with 10–100 Hz LiDAR point-to-plane residuals in `FAST-LIO2`, or GNSS/IMU/LiDAR in Apollo ESKF | Autoware (EKF), Apollo (ESKF), `FAST-LIO2` (IESKF), openpilot (`rednose`) |
| **Particle Filter (PF / MCL / FastSLAM)** | Odometry controls, nonlinear/multi-modal observations (lanes, landmarks), prior map | Propagates $N$ weighted particles through motion dynamics, weights by observation likelihood, resamples | Non-parametric multi-modal pose posterior supporting global relocalization | Autoware `Yabloc` matching camera road markings to vector maps without LiDAR | Visual map localization (`Yabloc`), lane localization, FastSLAM |
| **Factor Graphs & iSAM2 (`GTSAM`)** | Sequential poses, IMU preintegration, LiDAR/visual odom, GNSS/RTK, loop closures | MAP inference over Factor Graph → Bayes Tree (`iSAM2`) for incremental sparse relinearization; continuous-time GP factors & GNC robust losses | Globally consistent, loop-closed 6-DoF trajectory & marginal covariances | `LIO-SAM` fusing IMU preintegration, LiDAR odom, GPS, and Scan-Context loops in GTSAM 4.1 | Global SLAM backends (`LIO-SAM`), multi-trip HD map alignment |
| **Nonlinear Least Squares (`Ceres Solver`)** | Parameter blocks (poses, 3D landmarks, extrinsics), residual functors, robust losses | Sparse Levenberg–Marquardt, Trust-Region, Gauss–Newton, or L-BFGS with auto/analytic differentiation | Globally refined poses, 3D landmarks, and sensor extrinsics/intrinsics | Jointly optimizing camera–LiDAR 6-DoF extrinsics & reprojection residuals | Visual-inertial BA/SfM, multi-sensor calibration, trajectory smoothing |
| **Convex QP (`OSQP`)** | PSD Hessian $P \in \mathbb{S}^n_+$, linear $\mathbf{q}$, constraint $A$, bounds $\mathbf{l} \le A\mathbf{x} \le \mathbf{u}$ | Custom ADMM with single sparse $LDL^\top$ factorization at setup; division-free iterations, warm-starting, infeasibility certification | Globally optimal $\mathbf{x}^*$ or certified infeasibility in library-free embeddable C | Solving Apollo Piecewise-Jerk lateral path $l(s)$ and speed $s(t)$ inside convex Frenet corridor | Path/speed QP smoothing, linear MPC, Autoware/Apollo planners |
| **Nonlinear MPC (`CasADi` + `acados`)** | Nonlinear dynamics $\dot{\mathbf{x}} = \mathbf{f}(\mathbf{x}, \mathbf{u})$, stage/terminal costs, constraints, $\mathbf{x}_0$ | `CasADi` symbolic expression graphs for exact algorithmic derivatives; `acados` compiles fast embedded C SQP solvers (`qpOASES`/`OSQP`/`Clarabel`) | Dynamically feasible optimal $(\mathbf{x}^*_{0:N}, \mathbf{u}^*_{0:N-1})$ + differentiable sensitivities | Real-time nonlinear bicycle-model tracking with slip & actuation constraints on embedded ECU | Nonlinear MPC, trajectory optimization, differentiable opt (`leap-c`) |
| **Formal RSS Math** | Ego/other $(v_r, v_f)$, latency $\rho$, $a_{\text{max,accel}}$, $(a_{\text{max,brake}}, a_{\text{min,brake}})$, friction $\mu$ | Worst-case kinematics assuming rear accelerates during $\rho$ while lead brakes at $a_{\text{max,brake}}$; derives minimal safe longitudinal/lateral clearance | Binary safety check + mandatory safe acceleration/steering bounds ("proper response") | Blocking an unsafe cut-in when clearance $< d_{\min}$ and enforcing $a_{\text{min,brake}}$ | Formal safety shields wrapping modular or E2E planners (`ad-rss-lib`, Mobileye) |

**Manifold IESKF Propagation (`FAST-LIO2`):**

$$\hat{\mathbf{x}}_{i+1} = \hat{\mathbf{x}}_i \boxplus \big(\Delta t \, \mathbf{f}(\hat{\mathbf{x}}_i, \mathbf{u}_i, \mathbf{0})\big), \qquad \hat{\mathbf{P}}_{i+1} = \mathbf{F}_{\tilde{\mathbf{x}}_i}\hat{\mathbf{P}}_i\mathbf{F}_{\tilde{\mathbf{x}}_i}^\top + \mathbf{F}_{\mathbf{w}_i}\mathbf{Q}_i\mathbf{F}_{\mathbf{w}_i}^\top$$

**Convex Trajectory QP (`OSQP`):**

$$\min_{\mathbf{x} \in \mathbb{R}^n} \; \frac{1}{2}\mathbf{x}^\top P \mathbf{x} + \mathbf{q}^\top \mathbf{x} \quad \text{subject to} \quad \mathbf{l} \le A\mathbf{x} \le \mathbf{u}$$

---

### 3.2 Classical Computer Vision, OpenCV & Geometric Point-Cloud Processing

> **Boundary Note:** Zhang's (2000) planar checkerboard calibration is standard in OpenCV, though its standalone derivation is omitted here; probabilistic 6-DoF camera–LiDAR–radar extrinsic calibration is handled via nonlinear least squares (`Ceres`).

| Algorithm / Library | Input | Process | Output | Concrete Example | Where Used |
|---|---|---|---|---|---|
| **OpenCV (Core Vision)** | Raw camera frames, intrinsics/extrinsics, calibration targets | Undistortion/rectification, keypoints, stereo matching, projections; **pin ABI strictly** (e.g., OpenCV 4.8.1 + NumPy 1.26.x) alongside CUDA/MMDetection3D & SLAM | Rectified images, features, transforms, debug overlays | Undistorting surround cameras before BEV projection | Universal utility across `ORB-SLAM3`, `LIO-SAM`, `MMDetection3D`, Autoware, Apollo |
| **SGM & LiDAR-SGM** | Rectified stereo pair (+ sparse projected LiDAR in LiDAR-SGM) | Pixelwise matching cost $C(p, d)$ (Census/MI) aggregated along 1D paths $r$ with smoothness penalties $(P_1, P_2)$ approximating 2D MRF optimization | Dense metric disparity/depth map resilient to low-texture surfaces | Recovering metric depth on a textureless white trailer where mono-depth drifts | Stereo ADAS depth, training-free LiDAR-stereo fusion |
| **`ORB-SLAM3`** | Mono/stereo/RGB-D video (pinhole/fisheye) + optional IMU | Parallel Tracking / Local Mapping / Loop Closing threads; tightly coupled MAP visual-inertial BA; **Atlas** multi-map system spawns/merges sub-maps | Metric 6-DoF trajectory (3.5–3.6 cm EuRoC stereo-inertial; 9 mm TUM-VI) + sparse 3D map | Surviving texture-poor tunnel/garage via Atlas sub-map creation & merge on revisit | Visual-inertial odometry, GPS-denied localization (`UZ-SLAMLab/ORB_SLAM3`) |
| **`Patchwork++`** | Raw 3D LiDAR scan $(x, y, z, \text{intensity})$ | Reflected Noise Removal (RNR) → polar Concentric Zone Model (CZM) → R-VPF vertical suppression → fast PCA ground planes (R-GPF) → A-GLE + Temporal Ground Revert (TGR) | Ground vs. non-ground segmentation at **>40 Hz** with adaptive thresholds | Separating steep hills/curbs from pedestrian legs without under-segmentation | LiDAR preprocessing for clustering, drivable area, SLAM (`url-kaist/patchwork-plusplus`) |
| **ICP-SVD / `NDT-OMP` / `FAST-GICP`** | Source scan, target scan or 3D point-cloud map, initial pose | ICP solves rigid $(\mathbf{R}, \mathbf{t})$ via SVD; NDT models map voxels as 3D Gaussians; FAST-GICP runs multithreaded plane-to-plane GICP | Refined $\mathbf{T} \in SE(3)$ scan-to-map registration | Localizing Autoware against a city point-cloud map in real time | Autoware & Apollo localization (`tier4/ndt_omp`, `SMRT-AIST/fast_gicp`) |
| **`FAST-LIO2`** | Sequentially timestamped LiDAR points (10–100 Hz) + 6-axis IMU | IMU backward propagation motion-deskews every point; registers raw points directly to map planes in IESKF with online extrinsics & incremental `ikd-Tree` | High-rate, low-drift 6-DoF odometry & bounded local map strictly on CPU | 0.349 m ATE RMSE on Newer College with native Ouster **6-axis IMU** (roughly half LIO-SAM RMSE when LIO-SAM lacks 9-axis orientation prior) | Spinning & solid-state LiDAR odometry (`hku-mars/FAST_LIO`) |
| **`LIO-SAM`** | 3D LiDAR scans, **9-axis IMU** (with orientation), optional GPS | IMU deskewing → edge/planar feature matching → GTSAM factor graph with IMU preintegration, LiDAR odom, GPS & Scan-Context loop closures | Globally loop-closed keyframe trajectory & consistent 3D point-cloud map | Eliminating city-block drift via Scan-Context loop closure during HD mapping | Mapping vehicles, global ROS SLAM (`TixiaoShan/LIO-SAM`) |

**SGM 1D Path Cost Recursion (pixel $p$, disparity $d$, direction $r$, penalties $P_1, P_2$):**

$$L_r(p, d) = C(p, d) + \min\Big(L_r(p-r, d),\; L_r(p-r, d-1) + P_1,\; L_r(p-r, d+1) + P_1,\; \min_i L_r(p-r, i) + P_2\Big) - \min_k L_r(p-r, k)$$

---

### 3.3 Deep Learning Perception, 3D Detection, Sensor Fusion, Online Mapping & Tracking

| Algorithm / Model | Input | Process | Output | Concrete Example | Where Used |
|---|---|---|---|---|---|
| **`PointPillars` / `VoxelNet` / `SECOND`** | Unordered 3D LiDAR $(x, y, z, r, \Delta t)$ | PointPillars encodes vertical pillars via PointNet → 2D BEV CNN; VoxelNet/SECOND uses 3D sparse convs skipping empty voxels → BEV | Dense 2D BEV features & 3D oriented boxes $(x,y,z,l,w,h,\theta)$ | Fast Car/Pedestrian/Cyclist KITTI/nuScenes detection | Autoware, Apollo, `MMDetection3D`, `BEVFusion` |
| **`CenterPoint`** | LiDAR via VoxelNet ($0.1\!\times\!0.1\!\times\!0.2$ m) or PointPillars ($0.2\!\times\!0.2$ m) | Anchor-free 2-stage: Stage 1 BEV center keypoint heatmap + dense size/yaw/velocity heads; Stage 2 face-center refinement + geometric-mean score $\hat{Q}_t = \sqrt{\hat{Y}_t \cdot \hat{I}_t}$ | High-recall 3D boxes, velocities & velocity-projected greedy tracks | Clean pedestrian/cyclist detection without axis-aligned anchor mismatch | `MMDetection3D`, `BEVFusion`, `tianweiy/CenterPoint` |
| **`LSS` & `BEVFormer`** | Multi-view RGB + calibrations + ego-motion history | LSS lifts pixelwise depth frustums forward into BEV; BEVFormer uses backward deformable Spatial Cross-Attention + Temporal Self-Attention over ego-aligned past BEV | Unified $\mathbf{F}_{\text{BEV}} \in \mathbb{R}^{H \times W \times C}$ | Camera-only 56.9% NDS on nuScenes test; **VRAM scaling:** tiny 35.4 NDS (6.5 GB) → base 51.7 NDS (28.5 GB) → V2-t8 55.3 NDS (40.4 GB) | Vision-centric perception, `UniAD` encoder (`fundamentalvision/BEVFormer`) |
| **`FB-BEV` & `FB-OCC`** | Multi-camera video + calibrations | Combines Forward (LSS depth lifting) + Backward (BEVFormer cross-attention) to cure projection sparsity & depth ambiguity; predicts 3D semantic occupancy | Dense 3D semantic voxel grid $(X \times Y \times Z \times \text{Classes})$ | Detecting arbitrary debris or overhanging cargo outside closed object classes (`FB-OCC`: 39.1 IoU, CVPR '23 Champion) | NVIDIA DRIVE TRT (`NVlabs/FB-BEV`), Occupancy Network paradigm |
| **`BEVFusion`** | Synced multi-view RGB + 3D LiDAR | Encodes cameras (Dual-Swin-T) & LiDAR into shared BEV space → feature-level BEV fusion → CenterPoint / TransFusion-L heads | Up to **69.6 mAP / 72.1 NDS** on nuScenes val + graceful fault survival | Retaining **54.0 mAP / 61.6 NDS** under LiDAR object-drop failure where LiDAR-only collapses | Multi-modal L3/L4 stacks (`ADLab-AutoDrive/BEVFusion`, `MMDetection3D`) |
| **`MapTR` & `MapTRv2`** | Surround RGB (+ optional LiDAR) in BEV | Permutation-equivalent point sets for lane dividers, boundaries, crosswalks & directed centerlines (v2); hierarchical instance+point queries with decoupled attention avoiding $O((N\cdot N_v)^2)$ cost | Real-time vectorized 2D/3D polylines, polygons & lane directionality | Generating local lane vector maps online without survey HD maps | Mapless urban autonomy, `VAD`, `DiffusionDrive` (`hustvl/MapTR`) |
| **`AB3DMOT` & `ByteTrack`** | Per-frame 3D (`AB3DMOT`) or 2D (`ByteTrack`) detections + scores | `AB3DMOT`: 3D KF + Hungarian bipartite matching; `ByteTrack`: two-stage association recovering occluded objects from low-score detections | Persistent IDs, smoothed 3D states & velocities (`AB3DMOT`: 207.4–214.7 FPS on KITTI) | Preserving a pedestrian's continuous track ID & velocity while partially occluded behind a parked car | Modular L4 tracking baselines (`xinshuoweng/AB3DMOT`, `ifzhang/ByteTrack`) |

**Multi-Head Scaled Dot-Product Attention (Core BEV / Map / Query Operator):**

$$\text{Attention}(\mathbf{Q}, \mathbf{K}, \mathbf{V}) = \text{softmax}\!\left(\frac{\mathbf{Q}\mathbf{K}^\top}{\sqrt{D_k}}\right)\mathbf{V}$$

---

### 3.4 Behavior & Trajectory Prediction (Scored by $\text{minADE}_k$, $\text{minFDE}_k$, MR)

| Model Family | Input | Process | Output | Concrete Example | Where Used |
|---|---|---|---|---|---|
| **Classical Probabilistic (GP, HMM, GMM, DBN)** | Historical $(x,y,v,\psi)$ + lane features | HMM/DBN infer discrete intentions (lane-keep vs. merge); GP/GMM fit smooth continuous multimodal densities | Intention posteriors & probabilistic trajectory bands | Multi-Model UKF + DBN inferring highway cut-in intention | Interpretable highway ADAS, low-compute safety monitors |
| **`VectorNet` & `LaneGCN`** | Vectorized agent polylines & HD map centerlines | `VectorNet` polyline subgraphs + hierarchical GNN; `LaneGCN` directed lane graph (pred/succ/left/right) + dilated `LaneConv` + Actor–Lane/Actor–Actor attention | Context-enriched embeddings → $K$ multimodal trajectories + probabilities | Propagating topology along a Y-fork to predict stay-straight vs. exit-right | Argoverse & WOMD forecasting baselines |
| **`TNT` / `DenseTNT` / `MultiPath++`** | Vectorized scene graph + target map endpoints or learned anchors | Scores target endpoints/anchors, decodes target-conditioned paths, selects diverse $K$ modes | Diverse map-compliant modes avoiding median mode-averaging | Outputting separate "yield" vs. "turn left across traffic" modes | WOMD & Argoverse production architectures |
| **`AgentFormer`, `HiVT` & `QCNet`** | Streaming multi-agent histories + vectorized HD maps | `AgentFormer` joint time–social attention; `HiVT` local–global vector transformers; `QCNet` viewpoint-invariant query-centric local frames + anchor-free/anchor-based refinement | Low-latency streaming multi-agent forecasts with calibrated probabilities | Reusing query-centric scene encodings across consecutive urban frames | SOTA modular prediction (Argoverse 2, WOMD) & E2E query decoders |

---

### 3.5 Motion Planning & Vehicle Control

| Algorithm / Model | Input | Process | Output | Concrete Example | Where Used |
|---|---|---|---|---|---|
| **Dijkstra / A\* / D\* Lite** | Road graph or 2D occupancy grid, start/goal, costs | Priority-queue expansion; A\* admissible heuristic; D\* Lite incrementally repairs paths when new obstacles appear | Optimal global route or 2D collision-free path | Preferring a slightly longer route without a risky U-turn | Mission planning in Boss, Autoware, Apollo, `PythonRobotics` |
| **Hybrid A\* (Dolgov & Thrun 2008/2010)** | 3D/4D pose $(x,y,\theta,\text{gear})$, obstacle map, bicycle kinematics | Discretized cells storing continuous state; expands forward/reverse Ackermann primitives with non-holonomic + obstacle heuristics | Drivable non-holonomic multi-point path (forward & reverse) | Tight multi-point turn or unstructured parking lot maneuver | Stanford Junior, CMU Boss, Autoware, Apollo parking |
| **RRT\* / State Lattice** | Continuous $\mathcal{X}_{\text{free}}$, steering kinematics, start/goal | RRT\* samples, connects lowest-cost neighbor, rewires locally for almost-sure asymptotic optimality (standard RRT = prob 0); State Lattice samples BVP lattice | Anytime asymptotically optimal trajectory tree | Re-routing through a shorter gap as compute time grows | Unstructured navigation, kinodynamic planning, `PythonRobotics` |
| **Frenet Jerk-Optimal (Werling 2010)** | Reference centerline, Frenet $(s,\dot{s},\ddot{s},d,\dot{d},\ddot{d})$, obstacle forecasts | Decouples 1D longitudinal $s(t)$ (quartic/quintic) and lateral $d(t)$ (quintic) minimizing $\int \dddot{p}(t)^2 dt$; transforms to Cartesian & collision-checks | Smooth, road-curvature-invariant semi-reactive trajectory | Comfortable highway lane change keeping safe headway | Highway ADAS, academic baselines, `PythonRobotics` |
| **Piecewise-Jerk QP & Apollo EM Planner** | Multi-lane HD reference lines, traffic rules, obstacle forecasts (8 s / 200 m) | Parallel lane Frenet EM cycle: SL Projection (E) → Path DP homotopy + Piecewise-Jerk QP (`OSQP`) (M) → ST Projection (E) → Speed DP + QP (M) → Cross-lane decider | Smooth $C^2$ traffic-rule-compliant 8-second trajectory | Weaving past double-parked cars & yielding to oncoming traffic (68,000+ closed-loop km) | Baidu Apollo open-source L4 planner (`ApolloAuto/apollo`) |
| **Constrained Iterative LQR (CILQR)** | Nonlinear dynamics, initial guess, costs, hard safety/actuation constraints | Barrier-embedded constraints; alternates Riccati backward pass + exact nonlinear rollout forward line search | Locally optimal, dynamically exact collision-free trajectory faster than standard SQP | Coupled tight urban overtaking around moving vehicles | Coupled nonlinear planners & trajectory refinement |
| **Kinematic & Dynamic Bicycle Models (Kong 2015)** | $(x,y,\psi,v)$, steering $\delta$, accel $a$, $(l_f, l_r)$, (+ mass, inertia, tire stiffness) | Kinematic assumes zero tire slip (cheap); Dynamic models lateral tire forces & yaw dynamics for understeer/oversteer | Predicted ego trajectory across MPC/NMPC horizons | Kinematic for low-speed urban; Dynamic for fast winding roads | Classical MPC/LQR, Waymax (`InvertibleBicycleModel`), openpilot, `acados` |
| **Pure Pursuit / Stanley / LQR / MPC / `torqued`** | Ego pose/speed, reference $(c_x,c_y,\theta_p,\kappa_p,v_p)$, road roll | Pure Pursuit arc to look-ahead; Stanley nonlinear front-axle feedback; LQR $-\mathbf{K}\mathbf{e}$; MPC receding-horizon (`OSQP`/`acados`); `torqued` live Total-Least-Squares steering torque ↔ gravity-adjusted lateral accel + friction hysteresis | Steering angle/torque $\delta$ + throttle/brake commands | Stanley: $\delta(t) = \theta_e(t) + \arctan\!\left(\frac{k\, e_{fa}(t)}{v_x(t)}\right)$ | Low-level tracking across Autoware, Apollo, openpilot (`controlsd`), `PythonRobotics` |

---

### 3.6 End-to-End Neural Driving, Diffusion, 3DGS World Models & Reasoning VLAs

| Paradigm / Model | Input | Process | Output | Concrete Example | Where Used |
|---|---|---|---|---|---|
| **Pixel-to-Control & Perturbation IL (`ALVINN`, `PilotNet`, `ChauffeurNet`)** | Front RGB/YUV (`PilotNet`: $66\!\times\!200\!\times\!3$) or mid-level BEV rasters (`ChauffeurNet`) | `PilotNet` 5 conv + 3 FC → inverse radius; `ChauffeurNet` pairs `FeatureNet` + `AgentRNN` with **Past Motion Dropout**, **synthesized lateral perturbations**, and auxiliary collision/off-road losses | Steering curvature or waypoints + future speeds | `ChauffeurNet` recovering smoothly to lane center from synthetic lateral drift | Foundational E2E & mid-to-mid neural planning (CMU, NVIDIA, Waymo) |
| **Planning-Oriented E2E (`UniAD`, `VAD`, `TCP`)** | Multi-view video + ego status + nav command | `UniAD`: BEV → TrackFormer → MapFormer → MotionFormer → OccFormer → Planner via differentiable queries (2-stage training); `VAD` vectorizes tokens (`MapTR`) | Multi-task perception/occ + ego trajectory (`UniAD`: 0.71 m minADE, 63.4% occ IoU, 0.31% open-loop coll on nuScenes) | Passing latent pedestrian intent uncertainty straight into planning decoder | E2E baselines (`OpenDriveLab/UniAD`, `Bench2Drive-Zoo`) |
| **Truncated Diffusion (`DiffusionDrive` / `V2`)** | Multi-sensor BEV + ego status + clustered multi-modal trajectory anchors | Bounded noise around anchor priors + fast cascade denoising (~2 steps, ~45 FPS reported); `V2` adds RL-constrained optimization | Real-time diverse multi-modal candidate trajectories + confidence scores | Generating distinct left-turn, lane-change & red-light-stop modes on NAVSIM | Real-time generative E2E (`hustvl/DiffusionDrive`, `DiffusionDriveV2`) |
| **Dynamic 3D/4D GS (`Street Gaussians`, `OmniRe / DriveStudio`, `S3Gaussian`, `DeSiRe-GS`)** | Multi-camera logs, poses, optional LiDAR/boxes (or box-free self-supervised in `S3Gaussian`/`DeSiRe-GS`) | Separate explicit 3D Gaussian ellipsoids for static backgrounds & moving cars; `OmniRe` adds SMPL-Gaussians & Deformable Gaussians for pedestrians/cyclists; real-time `gsplat` rendering | Photorealistic, editable 4D neural street twins for closed-loop sensor simulation | Shifting vehicles across lanes & rendering live multi-camera frames for closed-loop RL (`RAD`) | Neural simulation (`zju3dv/street_gaussians`, `ziyc/drivestudio`) |
| **Generative World Models (`DriveDreamer`, `DriveDreamer4D`, Wayve `GAIA-3`)** | Video history + HD map/3D box constraints + text + candidate ego actions | Action- & prompt-conditioned multi-view video / 4D occupancy rollouts; `DriveDreamer4D` boosts 4DGS novel trajectories (+22.6% / +43.5% / +15.6% relative NTA-IoU); Wayve press release reports `GAIA-3` cross-embodiment transfer & 5× lower synthetic rejection | Counterfactual multi-view rollouts & synthetic edge-case validation | Simulating a darting child or adverse weather across camera rigs before road tests | Wayve validation, `DriveDreamer` / `DriveDreamer4D`, `OccWAM` |
| **Reasoning VLAs (Waymo `EMMA`, `DriveVLM-Dual`, `Alpamayo-R1`, `RAF-VLA`)** | Surround video, ego kinematics, nav/language prompts | `EMMA` (Gemini) VQA + CoT; `DriveVLM-Dual` slow VLM $W_{\text{slow}}$ + fast classical planner; `Alpamayo-R1` (10B, Cosmos-Reason + 3D triplane) CoC + conditional flow-matching *(caveat: independent review noted undisclosed baselines & reward model)*; `RAF-VLA` aligns MoT to future-frame latents in SFT and drops future generation at test time (3.8% train / **1 ms inference overhead**) | Causal reasoning trace, meta-actions & continuous metric waypoints | Spotting unusual lane barrier → reasoning accident risk → `[slow down, shift right]` → collision-free path | Long-tail L4 reasoning (`NVIDIA/Alpamayo-R1`, `OpenDriveLab/DriveLM`, Waymo) |

---

### 3.7 Imitation Learning, Reinforcement Learning & Post-Training Alignment

> **Boundary Note:** Standard model-free RL algorithms (**PPO**, **SAC**) interface widely with CARLA, MetaDrive, and Waymax, though their standalone mathematical derivations are omitted here; the matrix focuses on IL/IRL and 2025–2026 post-training methods.

| Algorithm / Paradigm | Input | Process | Output | Concrete Example | Where Used |
|---|---|---|---|---|---|
| **BC & `DAgger` (Ross 2011)** | Expert dataset $\mathcal{D}$ of $(s_t, a_t^*)$ + interactive expert oracle | BC suffers mismatch between $d^{\pi^*}$ and $d^{\pi_\theta}$; `DAgger` iteratively rolls out mixed learner policy, queries expert on learner-visited states, aggregates into $\mathcal{D}$ | Drift-resilient closed-loop policy covering recovery states | Rolling out lane-keeper in shadow mode/sim & aggregating human edge recoveries | Theoretical basis of shadow-mode active learning & perturbations |
| **MaxEnt IRL (Ziebart 2008)** | Expert trajectories $\tilde{\zeta}$, features $\mathbf{f}_s$, MDP dynamics $T$ | Maximum-entropy path distribution matching feature counts: $P(\zeta \mid \boldsymbol{\theta}) = \frac{1}{Z(\boldsymbol{\theta})}\exp(\boldsymbol{\theta}^\top \mathbf{f}_\zeta)$; convex ascent $\nabla_{\boldsymbol{\theta}} \mathcal{L} = \tilde{\mathbf{f}} - \sum_s D_s \mathbf{f}_s$ via forward-backward DP | Recovered reward weights $\boldsymbol{\theta}^*$ + Bayesian destination posteriors | Learning real taxi-driver route preferences beating shortest-time baselines | Planner cost-weight learning, `EscIRL`, destination inference |
| **Preference Post-Training (`DriveDPO`, `TrajHF`, `TakeAD`)** | SFT E2E policy + ranked safe vs. unsafe/takeover trajectory pairs | DPO / RLHF increases likelihood of collision-free, comfortable paths while suppressing takeover failures | Safety-aligned, personalized E2E policy surpassing human BC | Fine-tuning on expert takeover events (`TakeAD`, RA-L '25) or safety pairs (`DriveDPO`, NeurIPS '25) | Post-training safety alignment for E2E & VLA models |
| **Reinforcement Fine-Tuning (`GRPO`, `Alpamayo-R1` RL, `RAF-VLA`, `AutoVLA`)** | SFT VLA + verifiable rewards (safety, trajectory, reasoning-to-action causal consistency) | Samples groups of candidate reasoning traces & trajectories, scores multi-objective rewards, updates via GRPO | Self-reflective VLA whose text reasoning causally aligns with collision-free actions | 2-stage Future-Aligned SFT + GRPO in `RAF-VLA`, or RL post-training in `Poutine` (1st, Waymo WOD-E2E) | 2025–2026 reasoning VLAs (`NVIDIA/Alpamayo-R1`, `AutoVLA`, `Drive-R1`) |
| **Closed-Loop 3DGS & Sim RL (`RAD`, `openpilot` RL)** | Photorealistic 3DGS urban scenes (`RAD`, NeurIPS '25) or reactive sims (`MetaDrive`, `Waymax`) | Closed-loop policy rollouts optimizing centering, safety & smoothness directly on policy-visited states | Assertive recovery without micro-oscillations | Per comma.ai community update, `openpilot` RL improves lane-center recovery without steering oscillation | Closing sim-to-real & open-to-closed-loop gaps (`RAD`, `openpilot`) |

---

## 4. Curated Master Directory & Canonical 5-Cluster Literature Curriculum

All 31 canonical foundational repositories (`autoware_universe`, `gtsam`, `ceres-solver`, `osqp`, `casadi`, `mmdetection3d`, `PythonRobotics`, `patchwork-plusplus`, `LIO-SAM`, `ORB_SLAM3`, `ndt_omp`, `fast_gicp`, `CenterPoint`, `BEVFormer`, `BEVFusion`, `FB-BEV`, `MapTR`, `AB3DMOT`, `ByteTrack`, `DiffusionDriveV2`, `street_gaussians`, `drivestudio`, `DriveDreamer`, `DriveDreamer4D`, `DriveLM`, `Alpamayo-R1`, `autoware_carla_leaderboard`, `nuscenes-devkit`, `awesome-vla-for-ad`, `Awesome-Post-Training-AD`, `Awesome-Data-Centric-AD`) and 16 additional arXiv PDFs are indexed in [`./09_COMPLETE_2024_2026_RESEARCH_INDEX.md`](./09_COMPLETE_2024_2026_RESEARCH_INDEX.md) and downloadable via `python3 scripts/download_ad_research_pack.py --domain foundations`.

### Five Canonical Paper Clusters
1. **Historical & Systems Foundations:** Pomerleau (1989) *ALVINN*; Dickmanns et al. (1994) *VaMoRs-P*; Thrun et al. (2006) *Stanley*; Urmson et al. (2008) *Boss & DARPA Urban Challenge*.
2. **Mathematics, Geometry & Formal Safety:** Solà et al. (2018/2021) *Micro Lie Theory* (`arXiv:1812.01537`); Solà (2017) *Quaternion Kinematics for ESKF* (`arXiv:1711.02508`); Shalev-Shwartz, Shammah & Shashua (2017) *RSS* (`arXiv:1708.06374`); Koopman (2023) *UL 4600 Safety Case*.
3. **SLAM, Perception & Prediction:** Hirschmüller (2008) *SGM*; Campos et al. (2021) *ORB-SLAM3* (`arXiv:2007.11898`); Xu et al. (2022) *FAST-LIO2* (`arXiv:2107.06829`); Lee et al. (2022) *Patchwork++* (`arXiv:2207.11919`); Lang et al. (2019) *PointPillars*; Yin et al. (2021) *CenterPoint* (`arXiv:2006.11275`); Li et al. (2022) *BEVFormer* (`arXiv:2203.17270`); Liao et al. (2023) *MapTR* (`arXiv:2208.14437`); Weng et al. (2020) *AB3DMOT* (`arXiv:2008.08063`); Gao et al. (2020) *VectorNet*; Liang et al. (2020) *LaneGCN*; Zhou et al. (2023) *QCNet*.
4. **Planning, Control & Imitation/RL:** Werling et al. (2010) *Frenet Optimal Trajectory*; Karaman & Frazzoli (2011) *RRT\** (`arXiv:1105.1186`); Kong et al. (2015) *Kinematic & Dynamic Bicycle Models*; Fan et al. (2018) *Baidu Apollo EM Planner* (`arXiv:1807.08048`); Chen et al. (2019) *CILQR*; Ziebart et al. (2008) *MaxEnt IRL*; Ross et al. (2011) *DAgger*; de Haan et al. (2019) *Causal Confusion in IL*; Zhai et al. (2023) *AD-MLP Open-Loop Fallacy* (`arXiv:2305.10430`).
5. **E2E, 3DGS & Reasoning VLAs (2023–2026):** Bojarski et al. (2016) *PilotNet*; Bansal et al. (2018) *ChauffeurNet* (`arXiv:1812.03079`); Hu et al. (2023) *UniAD*; Yan et al. (2024) *Street Gaussians*; Liao et al. (2025) *DiffusionDrive* (`arXiv:2411.15139`); NVIDIA (2025) *Alpamayo-R1* (`arXiv:2511.00088`); *RAF-VLA* (2026, `arXiv:2609.17728`).

---

## 5. Engineering Post-Mortems, Anti-Patterns, and the 10 Non-Negotiable Invariants

<p align="center">
  <img src="../Media/charts/chart-postmortem-invariants.svg" alt="Forensic AV Post-Mortem Failure Chains Mapped to Engineering Invariants" width="100%">
</p>

### 5.1 Real-World Forensic Crash Post-Mortems

#### 1. Uber ATG Fatal Pedestrian Crash (Tempe, AZ — March 18, 2018; NTSB/HAR-19/03)
- **Failure Chain:** Modified Volvo XC90 detected Elaine Herzberg walking a bicycle midblock at night **5.6 seconds before impact** at 45 mph, yet never accurately classified her as a pedestrian or predicted her crossing trajectory.
- **Compounding Anti-Patterns:**
  1. **Class-Flicker Track Reset:** Technical post-mortem analyses highlight perception flickering across *unknown → vehicle → bicycle*, resetting kinematic tracking and prediction history on every class change.
  2. **Action Suppression & Disabled OEM Safety:** ADS suppressed emergency braking ($>6.5\text{ m/s}^2$) until **1.3 s** before impact, precluded AEB unless collision was unavoidable, **deactivated Volvo factory FCW/AEB**, and gave no operator alert.
  3. **Human Factors Collapse:** Removed the second safety operator with zero real-time DMS; visually distracted driver looked up ~1.0 s before impact and steered 0.02 s before striking the victim at 39 mph.

#### 2. Cruise Robotaxi Pedestrian Dragging Mishap (San Francisco — October 2, 2023; Exponent / Quinn Emanuel / Koopman `arXiv:2406.05281` / NHTSA / DOJ)
- **Failure Chain:** A human-driven Nissan Sentra struck a pedestrian in an adjacent lane and launched her into the Cruise AV's path. Cruise braked hard, struck her, stopped, and at **$t = +1.83\text{ s}$** initiated an automated **"Minimal Risk Condition" (MRC) pullover**, accelerating to **7.7 mph** and **dragging the pinned pedestrian 20 feet** underneath the vehicle.
- **Compounding Anti-Patterns:**
  1. **Aggressive VRU Margin:** Sensors tracked the pedestrian at $t = -7.9\text{ s}$ and predicted path intersection with the adjacent Nissan, yet Cruise accelerated beside the Nissan instead of yielding defensively.
  2. **Unverified Post-Collision MRC:** Misclassified the strike as a side-impact collision; kept executing pullover despite the victim's lower legs remaining visible in the wide-angle left camera (briefly detected, never tracked) and wheel-slip signaling obstruction.
  3. **Remote Ops & Non-Disclosure Collapse:** Cruise Remote Assistance Center (CRAC) received only a 3-second impact clip, failed to alert 911 immediately, and Cruise failed to affirmatively disclose the pullover/dragging to CA DMV, CPUC, and NHTSA → **permit suspension, 950-vehicle recall, \$1.5M NHTSA consent-order fine, and \$500K DOJ deferred-prosecution fine** for submitting a false report.

#### 3. Tesla Autopilot Fatalities (Williston, FL 2016 & Mountain View, CA 2018)
- **Failure Chain:** L2 Autopilot failed to detect a crossing tractor-trailer (May 2016) and steered into a highway concrete gore barrier (March 2018).
- **Root Systems Lesson:** Crystallized **ISO 21448 SOTIF Foreseeable Misuse**—shipping high-capability L2 automation that works almost all the time induces human over-trust and supervision collapse when branding implies higher autonomy and driver monitoring cannot enforce readiness.

### 5.2 Five Methodological & Scaling Anti-Patterns
1. **Open-Loop Evaluation Fallacy (`AD-MLP`, Zhai et al. 2023):** A minimal MLP seeing *only ego past kinematics* (zero cameras/LiDAR/obstacles) matched complex E2E planners on nuScenes open-loop L2 error because ~75% of nuScenes validation is straight driving. **Fix:** Gate exclusively on closed-loop multi-ability benchmarks (`Bench2Drive`, `NAVSIM v2` EPDMS, `Waymax`, `nuPlan`).
2. **Causal Confusion & Copycat Problem (de Haan et al. 2019):** Feeding expert past motion lets policies cheat via kinematic extrapolation instead of reacting to traffic lights or pedestrians. **Fix:** Past Motion Dropout, synthesized drift perturbations (`ChauffeurNet`), causal attention regularization, and closed-loop RL.
3. **Pointwise L2 Mode Averaging:** Minimizing L2 error against one human demonstration averages "pass left" and "pass right" straight into the obstacle. **Fix:** Multi-modal anchor/query decoders, truncated diffusion (`DiffusionDrive`), conditional flow-matching (`Alpamayo-R1`), and rule-aware trajectory scorers.
4. **VLA Explanation–Action Mismatch, Hallucination & Latency:** Text explanations can contradict metric control, and autoregressive decoding breaks real-time loops. **Fix:** Separate ablations for language-at-training vs. inference, reasoning-to-action causal alignment rewards (`Alpamayo-R1`), dual-frequency planners (`DriveVLM-Dual`) or test-time-free representation alignment (`RAF-VLA`, 1 ms overhead), and deterministic safety shields.
5. **Infrastructure Fragility:** Stale HD maps break in roadwork (require online `MapTR` + fleet change detection); missing PTP sync ruins dynamic camera–LiDAR fusion; unsynchronized SHM introduces race conditions; unpinned native ABIs (GTSAM 4.1 vs. 4.2, OpenCV/NumPy/CUDA, 6-axis vs. 9-axis IMU) silently corrupt SLAM reproducibility.

### 5.3 Ten Non-Negotiable Engineering Invariants for Every AV AI Agent
1. **Decouple Track Persistence from Semantic Class Labels:** Never reset kinematic tracking history on class flicker; any unidentified moving obstacle entering a travel lane retains continuous velocity tracking and triggers conservative yielding.
2. **Preserve Independent Hardware-Isolated Safety Monitors:** Never suppress emergency braking or disable OEM/hardware-isolated safety layers (`panda` C firmware, ASIL-D AEB/RSS supervisor) in favor of an unverified high-level planner.
3. **Gate Post-Collision Movement on Verified 360° Clearance:** Never initiate an automated MRC pullover after impact without verified near-field/under-vehicle clearance and wheel-slip/torque anomaly checks; when uncertain, hold position and escalate immediately to remote ops and emergency responders.
4. **Enforce Defensive Margins Around Vulnerable Road Users (VRUs):** Never accelerate into an intersection relying on high-confidence pedestrian intent predictions; treat adjacent-lane VRU conflicts as high-uncertainty hazards.
5. **Apply Manifold Mathematics ($SO(3)/SE(3)$) to All 3D State Estimation:** Never apply Euclidean addition to Euler angles, rotation matrices, or quaternions in Kalman filters, SLAM graphs, or calibration optimizers.
6. **Audit Time Synchronization and Sensor Contracts Before Tuning Models:** Verify PTP/gPTP timestamps, IMU-driven LiDAR point deskewing, and 6-axis vs. 9-axis IMU assumptions before debugging perception fusion or SLAM accuracy.
7. **Reject Open-Loop L2 Error as a Deployment Gate:** Validate every learned planner in closed-loop interactive simulation (`Bench2Drive`, `NAVSIM v2`, `Waymax`, `CARLA`, or 3DGS/world-model rollouts) measuring collisions, off-road events, comfort, and route progress.
8. **Design Explicitly for Multi-Modal Futures and Drift Recovery:** Counteract mode averaging and causal confusion using Past Motion Dropout, synthesized perturbations, multi-modal diffusion/flow decoders, and closed-loop RL/DPO post-training.
9. **Separate Semantic Reasoning Cadence from Real-Time Control:** Ground VLA reasoning in metric trajectories via dual-frequency refinement, representation alignment, and formal safety shields to prevent hallucinated actions and latency spikes.
10. **Instrument Every Safety Claim with Live SPIs and Proactive Disclosure:** Bind ISO 26262, ISO 21448 (SOTIF), and ANSI/UL 4600 safety-case claims to continuous fleet Safety Performance Indicators (SPIs) and maintain complete, proactive written and verbal disclosure to regulators after any incident.
