---
name: comma4-training-pipeline
description: >-
  End-to-end training, fine-tuning, NR-RFT intervention mining, and offline
  teacher-student distillation pipeline using comma four rlog.zst + HEVC
  recordings, openpilot.distill, klebeer/openpilot-local-finetune, SpanVLA
  NR-RFT, and Apache-2.0 Qwen-Drive-1.0 / Hydra-MDP teachers.
---

# Comma Four Training, Fine-Tuning & Distillation Pipeline

<p align="center">
  <img src="../../../Media/tracks/track-training-nrrft.svg" alt="Comma Four Training Pipeline: NR-RFT Intervention Mining & Teacher Distillation" width="100%">
</p>

> **Navigation:** [← Training & Data Track README](../README.md) · [↑ All Skill Tracks](../../README.md) · [🏠 Repo Home](../../../README.md)

Use this skill when building datasets from comma four recordings (`rlog.zst`, `fcamera.hevc`, `ecamera.hevc`), fine-tuning `driving_policy.onnx`, mining disengagement recoveries (NR-RFT), or distilling a workstation teacher into an edge TensorRT/ONNX student.

## Reference Manual
- [`../../../docs/05_DESIGN_AND_TRAINING_PIPELINE.md`](../../../docs/05_DESIGN_AND_TRAINING_PIPELINE.md)

## 4-Stage Pipeline

### Stage A — Local Data Ingestion & Calibration
1. Collect synchronized `rlog.zst`, `fcamera.hevc` (narrow), and `ecamera.hevc` (wide) from comma four.
2. Run **`openpilot.distill`** to extract 3.2-second calibrated ground-truth targets (`lateral position`, `heading change`, `yaw rate`) aligned to comma four's OX03C10 intrinsics and `locationd` PoseKalman odometry.

### Stage B — Rapid Policy Fine-Tuning (`klebeer/openpilot-local-finetune`)
- Skip legacy 2022 ResNet+GRU repos (e.g., `mbalesni/openpilot-pipeline`, useful only as GRU hidden-state warmup reference).
- On a CUDA or Apple Silicon laptop:
  1. Freeze `driving_vision.onnx` and cache 25-frame hidden states (spaced 4 frames apart).
  2. Fine-tune `driving_policy.onnx` strictly on frames where **you manually steered at ≤70 km/h**, anchoring all other frames to the original policy to prevent drift.
  3. Export weights directly back into `driving_policy.onnx`.
- **Documented Constraints:** `Desire` is zeroed during replay (turn/lane-change maneuvers are not taught out of the box); traffic convention is fixed to left-hand-drive.
- **ONNX Recovery:** For post-`#38930` `.pkl`-only openpilot releases, match tensor fingerprints to ONNX via `zoompilot/jetlink-model-index`.

### Stage C — Negative-Recovery Fine-Tuning (NR-RFT, from Motional `SpanVLA`)
1. Scan local `rlog.zst` drives for manual steering overrides / lane-drift interventions.
2. Label the **1–3 s pre-intervention drift** as **negative trajectories** and the **2–4 s human correction back to lane center** as **expert recovery trajectories**.
3. Apply asymmetric NR-RFT weighting so the policy learns to avoid drift boundaries and recover cleanly under covariate shift.

### Stage D — Offline Foundation Teacher Auto-Labeling & Distillation
1. On a workstation GPU (≥24 GB VRAM), run Apache-2.0 **`Qwen-Drive-1.0`** or **`Apollo-Vision-Net`** offline on recorded comma four video segments to auto-label drivable space, road edges, 3D objects, and multimodal trajectories.
2. Distill into a compact TensorRT FP16/INT8 student using **`NVlabs/Hydra-MDP`** multi-target Hydra-distillation.

## Mandatory Exit Gate
Before deploying any trained checkpoint on-car, run **`av-safety-gate`** (Offline `compare_models.py` → Closed-Loop CARLA/CommonRoad/AlpaSim → On-Car Shadow Telemetry → Empty-Lot Fail-Safe Drill).
