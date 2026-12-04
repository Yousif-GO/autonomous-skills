# Design, Deployment & Training Pipeline for Comma Four + Jetson Orin NX 16GB

<p align="center">
  <img src="../Media/tracks/track-training-nrrft.svg" alt="05_DESIGN_AND_TRAINING_PIPELINE" width="100%">
</p>

> **Navigation:** [📚 All Manuals](./README.md) · [🏋️ Training Track](../skills/training-and-data/README.md) · [🏠 Repo Home](../README.md)

This document provides the end-to-end engineering blueprint for building, training, validating, and deploying a **camera-only, lateral-only autonomous driving system with navigation** on a **comma four** (standalone or paired with an **NVIDIA Jetson Orin NX 16GB**).

---

## 1. Three-Tier Deployment Architecture

### Tier 1 — Setup 1: Standalone Comma Four ($0 Additional Hardware)
*Best for: Reliable daily lateral-only baseline + high-ROI local data collection.*

1. **Flash a MADS-capable openpilot fork:** Install **sunnypilot** (`release.sunnypilot.ai`), **FrogPilot**, or **zoompilot** (`zoompilot/main` — recommended if upgrading to JetLink later).
2. **Enforce Lateral-Only Control:** Enable **MADS** (sunnypilot/zoompilot) or **Always-On Lateral** (FrogPilot), set Steering Mode on Brake, and keep openpilot longitudinal disabled (human pedals or stock ACC remain in charge). Enable **NNLC** (sunnypilot) or **Speed-Dependent Self-Tune** (zoompilot).
3. **Enable Offline Navigation Priors:** Activate **`mapd`** offline OpenStreetMap tiles for road geometry, curve lookahead, and speed limits. Test Navigate-on-openpilot map-context injection cautiously on low-traffic roads (remembering stock openpilot gates map context behind Experimental mode).
4. **Collect Local Routes:** Record synchronized `rlog.zst`, `fcamera.hevc`, and `ecamera.hevc` into `comma_recordings/` (existing local drives are already stored in `/home/yousif/antigravity ws/f2/comma_recordings/`).

---

### Tier 2 — Setup 2: Comma Four + Jetson Orin NX 16GB via JetLink (Turnkey 880M Models)
*Best for: Running openpilot's 880M-parameter RL models (Cinque Terre V3, Mountain Dew V2, ResAction) over USB 3 without buying a Chestnut eGPU.*

**Hardware Bill of Materials:**
- **Compute:** Jetson Orin NX 16GB + actively cooled carrier with NVMe SSD (e.g., Seeed reComputer Robotics J4012, −20 °C to 60 °C).
- **Power:** Dedicated automotive 12 V → 19–24 V (≥60 W) ignition-managed DC-DC converter (isolated from comma four OBD-C power).
- **Data Link:** Shielded USB 3 data cable (USB-A on Jetson → USB-C on comma four AUX port; no charge-only cables).

**Setup Steps:**
1. Flash **JetPack 7.2** (preferred; ~12% faster than JetPack 6.2 per JetLink notes) or **JetPack 6.2** to NVMe SSD. Set `MAXN SUPER` (40 W) with active cooling, or `25W` in high ambient heat (>35 °C).
2. Run the `zoompilot/jetlink` installer (`repos/openpilot_ecosystem/zoompilot-jetlink/`) while parked with internet; let it **disable the desktop GUI** to reclaim RAM and pull the default ONNX engine via `zoompilot/jetlink-model-index`.
3. Install `zoompilot/main` (or JetLink-enabled StarPilot) on comma four, enable **MADS**, and set `Settings > Models > Jetlink` to **USB**.
4. Connect USB 3 while parked; wait ~25 s for server ready (green indicator). **Verify fail-safe in an empty lot:** unplugging USB 3 MUST trigger `TAKE CONTROL` and fall back to the on-device small model in `< 1.0 s`.

---

### Tier 3 — Setup 3: Custom Dual-Loop Navigation Research Stack on Orin NX 16GB
*Best for: Combining single-camera reactive planning, deterministic kinematic safety, OSM SD-maps, and complexity-gated 4-bit VLM navigation.*

<p align="center">
  <img src="../Media/charts/arch-dual-loop-comma4.svg" alt="Comma Four + Jetson Orin NX 16GB Dual-Loop Architecture" width="100%">
</p>

```mermaid
flowchart LR
    subgraph C4["Comma Four (SD845 MAX + Red Panda)"]
        CAM["Dual Road Cams (Wide + Narrow)<br/>+ locationd Pose + CarState"]
        PLAN["plannerd / modeld<br/>(Bounded Curvature + Desire)"]
        CTRL["100 Hz controlsd<br/>+ MADS (Lateral-Only)"]
        PANDA["Red Panda Hardware Gate<br/>(ISO 11270 / 15622 Unmodified)"]
    end

    subgraph ORIN["NVIDIA Jetson Orin NX 16GB (USB 3 Bulk Bridge)"]
        FAST["Fast Reactive Loop (10-20 Hz, GPU/DLA)<br/>SparseWAM / Front-AutoE2E / JetLink 880M<br/>(~2-4 GB RAM Budget)"]
        OSM["OSM SD-Map / mapd Route Prior<br/>(Curvature, Forks, Lane Count)"]
        FRENET["TUM Frenetix Kinematic Shield<br/>(20-50 Hz, 8-Core CPU, <0.5 GB RAM)<br/>Single-Track Feasibility & Jerk Limits"]
        GATE["PoliMi ActThinkAbstain Gate<br/>(Act / Think / Abstain)"]
        VLM["Slow Gated VLM (0.5-1 Hz, GPU)<br/>4-bit Qwen-Drive-1.0-4B (~4-6 GB RAM)<br/>+ multimodal-BT -> Discrete Desire"]
    end

    CAM -- "USB 3 (msgq/Cereal)" --> FAST
    CAM -- "USB 3 (Gated)" --> GATE
    OSM --> FAST
    OSM --> GATE
    GATE -- "Think (Complex Maneuver)" --> VLM
    VLM -- "Discrete Desire" --> PLAN
    FAST -- "Raw Waypoints / Curvature" --> FRENET
    FRENET -- "Validated Lateral Curvature" --> PLAN
    PLAN --> CTRL
    CTRL --> PANDA
```

**Memory & Compute Partitioning (16 GB Unified LPDDR5 — Must Be Profiled On-Device):**
- **OS + Buffers + USB 3 Transport:** ~2–3 GB (desktop GUI disabled).
- **Fast Reactive Loop (10–20 Hz GPU/DLA, ~2–4 GB):** Choose one of:
  - **(a) SparseWAM** (`repos/frontier_models/SparseWAM`): 1 front camera, 92.6 PDMS, convert PyTorch (164 ms ref) → TensorRT FP16/INT8.
  - **(b) Front-Adapted AutoE2E** (`auto_e2e/`): 79.9M Reactive Model (Apache-2.0 code), prune 6-cam slots to dual front cameras + local OSM SD route raster to output 10 Hz curvature directly.
  - **(c) JetLink 880M Openpilot Model:** Keep as 20 Hz lane-centering backbone and inject navigation solely via `Desire` overrides.
- **Deterministic Kinematic Filter (20–50 Hz CPU, `< 0.5 GB`):** `TUM-AVS/Frenetix` (`pip install frenetix`) validates single-track feasibility, wheelbase curvature bounds, and lateral jerk limits.
- **Slow Gated VLM (0.5–1 Hz GPU, ~4–6 GB):** 4-bit quantized `Qwen-Drive-1.0-4B` (GGUF/`llama.cpp` or TensorRT-LLM) gated by `POLIMI-ActThinkAbstain` + OSM maneuver proximity, outputting discrete `Desire` commands via `POLIMI-multimodal-BT`.

---

## 2. End-to-End Training & Fine-Tuning Pipeline (Comma Four Data)

### Stage A: Local Data Ingestion & Calibration (`comma_recordings/`)
1. Sync `rlog.zst`, `fcamera.hevc` (narrow), and `ecamera.hevc` (wide) from comma four into `comma_recordings/`.
2. Use **`openpilot.distill`** to extract 3.2-second calibrated ground-truth targets (`lateral position`, `heading change`, `yaw rate`) aligned to comma four's exact OX03C10 intrinsics and `locationd` PoseKalman odometry.

### Stage B: Rapid Policy Fine-Tuning (`repos/openpilot_ecosystem/openpilot-local-finetune/`)
1. Freeze `driving_vision.onnx` and cache 25-frame hidden states (spaced 4 frames apart).
2. Fine-tune `driving_policy.onnx` on a CUDA or Apple Silicon laptop strictly on frames where **you manually steered at ≤70 km/h**, anchoring all other frames to the base policy to prevent catastrophic drift.
3. **Known Constraints of `openpilot-local-finetune`:**
   - `Desire` is zeroed during replay (turn/lane-change maneuvers are not taught out of the box — extend replay indexing if training Desire-conditioned turns).
   - Traffic convention is fixed to left-hand-drive vehicles.
4. Export updated weights directly back into `driving_policy.onnx` for on-device tinygrad compilation (or JetLink ONNX execution).

### Stage C: Negative-Recovery Fine-Tuning (NR-RFT, Inspired by Motional `SpanVLA`)
To overcome covariate shift without a massive cloud world model:
1. **Mine Disengagements & Manual Overrides** from `comma_recordings/` (e.g., `turn_study`, `drive_*`):
   - Tag the 1–3 seconds **before** a manual steering correction as **negative (suboptimal) trajectories**.
   - Tag the 2–4 seconds **during/after** your corrective steering back to lane center as **expert recovery trajectories**.
2. Apply asymmetric weighting (penalizing drift toward negative trajectories, up-weighting expert recovery trajectories) following `repos/frontier_models/SpanVLA` (`papers/SpanVLA_2604.19710.pdf`).

### Stage D: Offline Foundation Teacher Auto-Labeling & Distillation
1. On a workstation GPU (≥24 GB VRAM), run Apache-2.0 **`Qwen-Drive-1.0`** (`Qwen-Drive-1.0/`) or **`Apollo-Vision-Net`** (`repos/industry/Apollo-Vision-Net/`) offline on recorded comma four video segments to generate pseudo-labels (drivable space, road edges, 3D bounding boxes, multi-modal trajectories).
2. Distill those multi-target labels into a compact edge student (following **`NVlabs/Hydra-MDP`** multi-target Hydra-distillation) for TensorRT FP16/INT8 deployment on Jetson Orin NX 16GB.

### Stage E: Verified Muscat Stage 2 Vision-Embedding Policy & Camera Teacher Gate ([`tools/muscat_stage2/`](../tools/muscat_stage2/README.md))
1. **Six Dataset Integrity Fixes (`muscat_targets.py`):** Quarantine active openpilot frames (`62` OP-poison turns separated into `CLASS_OPENPILOT`), reject sign mismatches (`3`) and non-90° turns, preserve slow intersection apexes (`<3.6 km/h`), enforce route-grouped zero-leakage splits (`44` routes / `183` segs: `115/25/43`), stitch `100 Hz` neighbor kinematics (`14` neighbors), and label SpanVLA asymmetric NR-RFT negative-dive vs. human recovery windows.
2. **Real Vision + Desire Fine-Tuning (`train_muscat_policy.py`):** Fine-tunes North Nevada V2 `driving_policy.onnx` on frozen `driving_vision.onnx` camera embeddings with `Desire` intent (`all_passed: true` across all 8 ONNXRuntime Gate 1 + Gate 2 checks; held-out `hard_hotspot_test_routes` lateral MAE improves Right `0.3964 -> 0.1825 m`, Left `0.3592 -> 0.1641 m`, NR recovery `0.3448 -> 0.1939 m`, `60.0%` dive avoidance, `+4.5 mm` OP anchor drift).
3. **Vision-Embedding Causal Ablation & Camera Teacher Audit:** With identical `Desire` pulses, replacing real cross-street vision embeddings with straight-road features degrades held-out turn MAE from `0.1734 m` to `0.8037 m` (and `0.6954 m` zeroed). Both pre-train (`6` scenes) and post-train (`12` held-out scenes) `ecamera`/`fcamera` + BEV inspections PASS under the independent multimodal Teacher Gate (`teacher_camera_audit.json`).
4. **Comma Four `DEV=QCOM` Tinygrad Compilation:** [`deploy_comma4_stage2.sh`](../tools/muscat_stage2/deploy_comma4_stage2.sh) verifies `SHA256SUMS.txt`, compiles `driving_vision.onnx` + `driving_policy_muscat_v1.onnx` on-device via `openpilot/sunnypilot/modeld_v2/compile_modeld.py`, and gates activation behind Gate 3 Shadow Mode (`BlinkerPauseLateral=1`) before Gate 4 empty-lot validation (`opendbc/safety/` unmodified).

---

## 3. Mandatory 4-Gate Pre-Road Validation & Safety Protocol

<p align="center">
  <img src="../Media/charts/flow-4-safety-gates.svg" alt="Mandatory 4-Gate Pre-Road Validation Protocol" width="100%">
</p>

No custom policy, fine-tuned ONNX model, or Jetson navigation loop may touch a public road until it passes all 4 gates in order:

| Gate | Environment | Required Pass Criteria |
|---|---|---|
| **Gate 1: Offline Shadow Replay** | Workstation / Laptop | Run against held-out `comma_recordings/` (`compare_models.py`). Verify 1 s and 2 s lateral trajectory error improves over (or matches) stock openpilot without oscillatory curvature spikes. |
| **Gate 2: Closed-Loop Simulation** | CARLA (`openpilot/tools/sim`), CommonRoad (`TUM-Frenetix-Motion-Planner`), or NVIDIA AlpaSim (`repos/frontier_models/alpasim`) | Verify turn survival, lane-change stability, and covariate-shift recovery under closed-loop steering actuation (not just open-loop ADE). |
| **Gate 3: On-Car Shadow Telemetry** | Public road (stock openpilot or human driving; Jetson **read-only**) | Log end-to-end USB 3 round-trip latency, frame drop count, Orin NX thermal throttling at 40 W vs. 25 W cabin heat, and Frenetix feasibility rejection rate. |
| **Gate 4: Hardware Safety & Fail-Safe Drill** | Empty parking lot / closed course | Confirm `opendbc/safety/` and driver monitoring are 100% unmodified. Physically unplug USB 3 while engaged and verify `TAKE CONTROL` + fallback to on-device small model in `< 1.0 s`. |
