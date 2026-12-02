---
name: autonomous-racing-perception
description: >-
  High-speed (200-300+ km/h) and scaled (RoboRacer/F1TENTH, Formula Student
  Driverless, A2RL Drone) camera-based racing perception, multi-modal late
  fusion, competition hardware/winners (IAC AV-24, A2RL EAV-24/25, TUM SPARK,
  UNIMORE 7-cam tkDNN, PoliMOVE, RoRaTrack), and real-world track failure modes.
---

# Autonomous Racing Perception (Full-Scale & Scaled)

<p align="center">
  <img src="../../../Media/tracks/track-racing-apex.svg" alt="Autonomous Racing Track: Wheel-to-Wheel Apex Overtake & 45 Hz Perception" width="100%">
</p>

> **Navigation:** [← Autonomous Racing Track README](../README.md) · [↑ All Skill Tracks](../../README.md) · [🏠 Repo Home](../../../README.md)

Use this skill when designing high-speed camera perception, multi-modal camera-LiDAR-radar fusion, track segmentation, cone detection, event-camera VIO, or diagnosing track-deployment failure modes across **IAC**, **A2RL**, **RoboRacer (F1TENTH)**, **FSD**, and **A2RL Drone Racing**.

## Reference Manual
- [`../../../docs/07_AUTONOMOUS_RACING_RESEARCH.md`](../../../docs/07_AUTONOMOUS_RACING_RESEARCH.md)

## Speed-Regime Physics & Hard Realities
- At **200 km/h (55.6 m/s)**, 100 ms latency = **5.5 m** blind travel; at **250 km/h (69.4 m/s)**, 50 ms (20 Hz LiDAR) = **3.5 m**, with closing speeds up to 60–80 m/s against a spun car.
- **Zero-Shot Urban Transfer Fails:** Urban-trained `VoxelNeXt` scores near-zero AP on `A2RL Vmax`; standard monocular 3D baselines (`MonoDTR`, `MonoDETR`) fail on racing frames without domain-specific training.
- **Long-Range LiDAR Falloff:** Even top `CenterPoint Voxel` drops to **32.9% AP** past 130 m on `A2RL Vmax` and carries 0.157–0.295 rad orientation error.

## Proven Perception Primitives by Platform

| Platform | Recommended Camera Primitive | Fusion / Tracking Pattern | Key Benchmarks & Repos |
|---|---|---|---|
| **Full-Scale Spec Racing (IAC / A2RL, >200 km/h)** | **Option A:** Known-geometry FP16 TRT YOLO keypoints on unrectified 45 Hz frames + `EPnP`/`SQPnP` (`TUMFTM/SPARK-camera-det`)<br>**Option B:** 7-cam batched TRT 2D boxes in **4.5 ms** (`ceccocats/tkDNN`) | Assign **low orientation covariance** to camera (`SPARK`) and **low range covariance** to LiDAR/radar inside EKF/Frenet tracker; cover rear-wing blind spot with rear radar + camera | UNIMORE: 80 m stopped-car detect @ 60 m/s closing, 0.25 m lat / 0.90° yaw init error. TUM: 4k-pt PointRCNN (19.8 ms) + 45 Hz SPARK. |
| **GPS-Denied / Motion-Blur Track Segmentation** | Dual-camera cross-camera geometric attention (`RoRaTrack`, `arXiv:2611.39878`) or `nvidia/segformer-b0` / `facebook/dinov3-vits16` (21.6M) | Stage-2 missing-camera adaptation for single-camera hardware fault tolerance | Improves full-camera and missing-camera Road IoU under high-speed blur |
| **Formula Student Driverless (FSD)** | Stereolabs ZED2 tilted **+3° to +4°** upward (eliminates nose occlusion, avoids sky glare) + TRT YOLOv8s fine-tuned on target camera | Fuse color/3D cones with Ouster OS1 (+2°–3°) & ultra-fast LiDAR classifier (BME FRT **3.13 ms**, 98.33% F1); avoid particle-filter FastSLAM (>2 m error) | `FSOCO` + `coneScenes` (always fine-tune on target rig to close domain gap) |
| **RoboRacer (F1TENTH) & Event Cameras** | RGB-D (YOLOv8) or **event cameras** (Prophesee GenX320 >140 dB / µs latency; iniVation mDAVIS 346 +130% high-speed VIO) | 2D LiDAR + RGB-D UKF (`arXiv:2603.27207`) or joint-entropy event+LiDAR fusion (`arXiv:2409.19356`) | `ForzaETH/race_stack`, `arXiv:2602.02236` |
| **A2RL Drone (Monocular RGB + IMU + Orin NX)** | Deep gate-corner detection + PnP + OpenVINS MSCKF (online cam-IMU time-offset calibration) + dual pose-graph semantic SLAM | Reduces ATE by >50% (1.075→0.412 m ellipses) under blur & IMU saturation | TU Delft MAVLab beat 3 world-champion FPV pilots (16.56 s, 100 km/h) |

## Track Failure Modes Checklist (Check Before Any Track Run)
1. **Camera driver & timestamp sync regressions** — verify 45 Hz camera vs. 10–20 Hz LiDAR buffering & motion compensation at >150 mph (MIT-PITT-RW `arXiv:2408.15425`).
2. **Non-planar elevation & camber** — never rely on flat-plane RANSAC ground segmentation on road courses (Laguna Seca Corkscrew 2025 failure mode).
3. **Rear-wing blind spot & close side-by-side bias** — verify rear radar overlap and account for partial-occlusion bounding-box center shift during overtakes.
4. **Night / lighting & cross-camera domain shift** — validate on night/low-light frames (CES 2024) and fine-tune on the exact deployed lens/ISP.
