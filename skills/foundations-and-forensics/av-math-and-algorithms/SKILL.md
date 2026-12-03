---
name: av-math-and-algorithms
description: >-
  Standardized Input -> Process -> Output -> Example -> Production Usage mastery
  matrix across AV mathematics, Lie-group state estimation (SO(3)/SE(3), ESKF,
  IESKF, GTSAM, Ceres, OSQP, acados, RSS), classical CV/SLAM (SGM, ORB-SLAM3,
  Patchwork++, FAST-LIO2, LIO-SAM), deep perception/prediction (CenterPoint,
  BEVFormer, FB-OCC, BEVFusion, MapTR, AB3DMOT, ByteTrack, VectorNet, QCNet),
  motion planning & control (Hybrid A*, RRT*, Werling Frenet, Apollo EM Planner,
  CILQR, bicycle models, Stanley/MPC/torqued), E2E/3DGS/VLA (UniAD,
  DiffusionDrive, Street Gaussians, OmniRe, DriveDreamer4D, Alpamayo-R1,
  RAF-VLA), and IL/IRL/RL post-training (DAgger, MaxEnt IRL, DriveDPO, GRPO,
  RAD).
---

# AV Mathematics, Algorithms & Model Mastery Matrix

<p align="center">
  <img src="../../../Media/tracks/track-40yr-evolution-and-vmodel.svg" alt="40-Year AV Architectural Evolution and Algorithmic Curriculum" width="100%">
</p>

> **Navigation:** [← Foundations Track README](../README.md) · [↑ All Skill Tracks](../../README.md) · [🏠 Repo Home](../../../README.md)

Use this skill whenever choosing, deriving, implementing, or debugging an autonomous driving estimator, classical vision/LiDAR module, deep perception or forecasting model, planner, controller, generative simulator, or RL post-training method.

## Reference Manual
- [`../../../docs/11_AV_ENGINEERING_MASTERY_AND_POSTMORTEMS.md`](../../../docs/11_AV_ENGINEERING_MASTERY_AND_POSTMORTEMS.md) (Full `Input → Process → Output → Example → Where Used` tables, equations, and benchmarks)
- [`../../../docs/09_COMPLETE_2024_2026_RESEARCH_INDEX.md`](../../../docs/09_COMPLETE_2024_2026_RESEARCH_INDEX.md) (31 foundational repos + 16 canonical arXiv PDFs)

---

## 1. State Estimation, Geometry & Optimization
- **Micro Lie Theory (`SO(3)`, `SE(3)`, `S³`, `manif`):** Never apply Euclidean addition to rotations or quaternions. Use $\text{Exp}/\text{Log}$, $X \oplus \boldsymbol{\tau} = X \cdot \text{Exp}(\boldsymbol{\tau})$, $Y \ominus X = \text{Log}(X^{-1}Y)$, and Adjoint $\text{Ad}_X$ covariance transport.
- **EKF / ESKF / IESKF:** ESKF isolates small tangent-space errors (used in Baidu Apollo); IESKF iterates manifold Gauss-Newton (`FAST-LIO2`: $\hat{\mathbf{x}}_{i+1} = \hat{\mathbf{x}}_i \boxplus \Delta t\,\mathbf{f}(\hat{\mathbf{x}}_i, \mathbf{u}_i, \mathbf{0})$). Particle Filters (`Yabloc` in Autoware) handle multi-modal camera map relocalization.
- **Factor Graphs & Nonlinear Least Squares:** `GTSAM` (`iSAM2` Bayes Tree + continuous-time GP + GNC robust losses) for global SLAM backends (`LIO-SAM`); `Ceres Solver` for sparse bundle adjustment and multi-sensor 6-DoF extrinsic calibration.
- **Convex QP & Nonlinear MPC:** `OSQP` (ADMM with single sparse $LDL^\top$, embeddable C, certified infeasibility) for Frenet piecewise-jerk path/speed optimization; `CasADi` + `acados` (SQP + embedded QP backends) for real-time nonlinear bicycle-model NMPC.
- **Formal Safety (`RSS`):** Worst-case kinematics over latency $\rho$, $a_{\text{max,accel}}$, $(a_{\text{max,brake}}, a_{\text{min,brake}})$, and friction $\mu$ producing mandatory safe longitudinal/lateral acceleration bounds (`ad-rss-lib`).

## 2. Classical CV & Geometric LiDAR Processing
- **OpenCV ABI Discipline:** Pin native toolchains tightly (e.g., `OpenCV 4.8.1` + `NumPy 1.26.x`, `GTSAM 4.1` vs. `4.2`) to avoid silent ABI breakage with CUDA/`MMDetection3D`/SLAM.
- **Stereo & Visual-Inertial:** `SGM` / `LiDAR-SGM` aggregates 1D path costs with $(P_1, P_2)$ penalties for dense metric depth on textureless surfaces; `ORB-SLAM3` provides 3-thread MAP VIO + **Atlas** multi-map survival (3.5–3.6 cm EuRoC; 9 mm TUM-VI).
- **LiDAR Ground & Registration:** `Patchwork++` (RNR → CZM → R-VPF → PCA R-GPF → A-GLE → TGR) segments urban hills/curbs at **>40 Hz**; `NDT-OMP` / `FAST-GICP` perform scan-to-map registration.
- **SLAM IMU Contract Trap (`FAST-LIO2` vs. `LIO-SAM`):** `FAST-LIO2` resolves attitude natively from a **6-axis IMU** (`ikd-Tree` + IESKF, 0.349 m ATE on Newer College), whereas `LIO-SAM` expects a **9-axis IMU** orientation prior—verify sensor contracts before blaming SLAM accuracy.

## 3. Deep Perception, Fusion, Online Mapping & Forecasting
- **3D Detection & Occupancy:** `PointPillars`/`SECOND` → `CenterPoint` (anchor-free keypoint heatmap + face-center refinement $\hat{Q}_t = \sqrt{\hat{Y}_t \cdot \hat{I}_t}$); `BEVFormer` (camera-only 56.9% NDS, mind steep VRAM scaling: tiny 6.5 GB → base 28.5 GB → V2-t8 40.4 GB); `FB-BEV`/`FB-OCC` (forward+backward 3D occupancy, 39.1 IoU).
- **Asymmetric Multi-Modal Survival (`BEVFusion`):** Reaches **69.6 mAP / 72.1 NDS** on nuScenes val and retains **54.0 mAP / 61.6 NDS** even under LiDAR object-drop failure where LiDAR-only collapses.
- **Online HD Mapping & Tracking:** `MapTR` / `MapTRv2` (decoupled hierarchical queries for polylines + lane directionality); `AB3DMOT` (3D KF + Hungarian, 207+ FPS) and `ByteTrack` (2-stage low-score association recovering occluded VRUs).
- **Multi-Modal Forecasting (minADE$_k$, minFDE$_k$, MR):** Classical GP/HMM/DBN → `VectorNet` & `LaneGCN` → `TNT`/`DenseTNT`/`MultiPath++` → streaming query-centric `AgentFormer` / `HiVT` / `QCNet`.

## 4. Motion Planning, Control, E2E, 3DGS & Post-Training RL
- **Search & Optimization Planners:** Dijkstra/A\*/D\* Lite (route) → **Hybrid A\*** (non-holonomic parking) → **RRT\*** (asymptotic optimality vs. RRT prob 0) → **Werling Frenet** (jerk-optimal quintic/quartic) → **Apollo EM Planner** (SL/ST DP homotopy + `OSQP` Piecewise-Jerk QP) → **CILQR** (barrier-constrained coupled nonlinear overtaking).
- **Vehicle Models & Tracking:** Kinematic (urban) vs. Dynamic (slip/winding) bicycle models (Kong 2015); Pure Pursuit, **Stanley** ($\delta = \theta_e + \arctan(k e_{fa}/v_x)$), LQR, MPC (`OSQP`/`acados`), and openpilot `torqued` live TLS torque calibration.
- **E2E, Diffusion, 3DGS & Reasoning VLAs:** `ChauffeurNet` (Past Motion Dropout + drift perturbations) → `UniAD`/`VAD` → `DiffusionDrive`/`V2` (~2-step truncated anchor denoising) → `Street Gaussians`/`OmniRe` (`DriveStudio`, SMPL-Gaussians) & `DriveDreamer4D`/Wayve `GAIA-3` → `EMMA` / `DriveVLM-Dual` / `Alpamayo-R1` / `RAF-VLA` (future-latent alignment dropped at test time: **1 ms** inference overhead).
- **Post-Training Beyond BC:** `DAgger` (Ross 2011) → `MaxEnt IRL` (Ziebart 2008) → Preference alignment (`DriveDPO`, `TrajHF`, `TakeAD`) → Verifiable `GRPO` RFT (`Alpamayo-R1`, `RAF-VLA`, `AutoVLA`, `Poutine`) → Closed-loop 3DGS RL (`RAD`, `openpilot` RL).

## Explicit Evidence Boundaries
- Flag proprietary numbers (Tesla FSD v12–v14, Waymo internal models, Wayve `GAIA-3`) as non-publicly-verified blogs/press/estimates.
- Flag standalone derivations not bundled in the reference manual (**Zhang's 2000 planar checkerboard calibration** and standalone **PPO/SAC** equations) explicitly rather than fabricating citations.
