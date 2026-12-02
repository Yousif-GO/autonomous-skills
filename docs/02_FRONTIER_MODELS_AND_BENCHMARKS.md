# Frontier Open-Source Autonomous Driving Models & Benchmarks (2026)

<p align="center">
  <img src="../Media/tracks/track-research-ecosystem.svg" alt="02_FRONTIER_MODELS_AND_BENCHMARKS" width="100%">
</p>

> **Navigation:** [📚 All Manuals](./README.md) · [🧠 Research Track](../skills/models-and-research/README.md) · [🏠 Repo Home](../README.md)

This document catalogs and critiques the leading 2026 open-source autonomous driving models on GitHub and Hugging Face, focusing on **camera compatibility with comma four**, **Jetson Orin NX 16GB memory/latency feasibility**, **navigation conditioning**, **licensing**, and the **open-loop vs. closed-loop reality gap**.

---

## 1. Master Comparison Matrix

| Model & Repositories | Architecture & Scale | Camera Inputs Required | Navigation / Route Conditioning | Memory & Compute Reality | License |
|---|---|---|---|---|---|
| **Qwen-Drive-1.0**<br>`QwenLM/Qwen-Drive-1.0`<br>HF: `Qwen/Qwen-Drive-1.0-4B` | Unmodified **Qwen3.5-4B** VLM + external BEV 3D probe (0.5 GB) + flow-matching Planning Expert (~1.1B / 2.1 GB); **~5B total** | Single- or multi-view images (`DrivingScene` expects 3 views × 4 timesteps) | Natural-language prompts & nav commands; outputs 5 s `(x, y, heading)` @ 10 Hz + text reasoning | 11.2 GB weights (9.1 GB VLM + 2.1 GB planner); ≥24 GB VRAM recommended in BF16; 4-bit/8-bit VLM quants fit in Orin NX 16GB for **0.5–1 Hz** gated reasoning | **Apache-2.0** (code & weights) |
| **Autoware AutoE2E**<br>`autowarefoundation/auto_e2e`<br>HF: `AutowareFoundation/auto_e2e` | 3-model design; released **Reactive Model** (**79.9M params**, 10 Hz): ResNet-50 or SwinV2-Tiny + BEVFormer V2 (T8) + GRU planner; World & Reasoning (1 Hz) WIP | **6 surround cameras** (512×512; front also 1024×1024), 8 frames over 3.5 s | Optional **14-ch HD map + 2-ch route raster** (450×300 @ 0.4 m) via deformable cross-attention; works cameras-only without maps | Up to **~76 FPS** on RTX 5080 (BS=1, SwinV2-Tiny); strong candidate for 10 Hz TRT FP16 on Orin NX 16GB; needs front-only retraining or 6-cam rig | Code: **Apache-2.0**<br>Weights: **CC BY-NC-SA 4.0** (non-commercial) |
| **NVIDIA Alpamayo2-Edge**<br>HF: `nvidia/Alpamayo2-Edge` | **2.65B VLA**: Cosmos 3 Edge (0.41B SigLIP2 + 0.08B proj + 1.96B Nemotron LM) + 0.2B diffusion action expert | **6 cameras**, 22 frames/step (Front Wide & Tele: 5 frames each; 4 side/rear: 3 frames each) | 1D string navigation instructions + 20 historical ego poses (1.9 s) | **12.06 GiB** peak BF16 VRAM on H100 (16 GB min); targets DRIVE AGX Thor; Orin NX compatibility & FPS unvalidated | Code: **Apache-2.0**<br>Weights: **OpenMDW-1.1** (non-commercial) |
| **NVIDIA Alpamayo 1.5**<br>`NVlabs/alpamayo1.5`<br>HF: `nvidia/Alpamayo-1.5-10B` | **10B VLA**: Cosmos-Reason2 VLM backbone + diffusion action decoder | Multi-camera (4 newest frames per configured camera) | Chain-of-thought causal reasoning + navigation guidance | Exceeds Orin NX 16GB (≥30 GB storage; workstation/server GPU class) | Code: **Apache-2.0**<br>Weights: **OpenMDW-1.1** |
| **SparseWAM**<br>`AutoLab-SAI-SJTU/SparseWAM`<br>`arXiv:2611.00044` | Sparse World Action Model compressing video features to **16 register tokens/frame** via modality-decoupled MoT | **1 front camera** | Evaluated on NAVSIM v1/v2 with nuPlan maps/commands | **164 ms** PyTorch reference latency on 1 front camera; Jetson TRT FP16/INT8 latency TBD | Check repo license |
| **BADAS-3.0**<br>`arXiv:2611.26294` | **1B-parameter** video encoder + four lightweight perception/planning heads | **1 camera** (built specifically for single-camera real-time latency) | Single-camera perception and planning | Designed for real-time 1-camera deployment (Orin NX benchmarks TBD) | Check paper/repo |
| **SpanVLA (Motional)**<br>`motional/SpanVLA`<br>`arXiv:2604.19710` | Sparse-KV flow-matching action bridge + **NR-RFT** (Negative-Recovery Reinforcement Fine-Tuning) | Multi-camera (nuPlan / nuReasoning-NR) | Autoregressive reasoning + historical trajectory init | Key training recipe: adding 3K negative + 3K expert recovery trajectories dramatically boosts merge/obstacle recovery | Public research repo |
| **ReCogDrive / UniDriveVLA**<br>`xiaomi-research/recogdrive`<br>`arXiv:2506.08052` | Reinforced cognitive VLA (ICLR 2026): VLM + diffusion trajectory planner + RL on NAVSIM | Multi-camera (NAVSIM / Bench2Drive) | Driving QA (12 datasets) + RL-refined trajectory planning | Workstation/server footprint; best for offline RL recipes or teacher distillation | Open-source research repo |
| **Hydra-MDP / Hydra-MDP++**<br>`NVlabs/Hydra-MDP`<br>`arXiv:2406.06978`, `2503.12820` | Transformer E2E planner using **multi-target Hydra-distillation** from human + rule-based teachers | Camera-first / BEV inputs | Multimodal trajectory vocabulary conditioned on driving command | Compact transformer architecture — ideal blueprint for distilling heavy VLAs into edge students | Open-source research repo |

---

## 2. The Closed-Loop Reality Gap

<p align="center">
  <img src="../Media/charts/chart-vla-latency-blind-distance.svg" alt="Perception and VLA Latency vs Blind Travel at 250 km/h" width="100%">
</p>

> **Engineering Warning:** Do **not** select a driving policy based solely on open-loop ADE/FDE or non-reactive NAVSIM PDMS/EPDMS scores.

- Late-2026 closed-loop evaluations demonstrate that models scoring **88.6–91.7 EPDMS** on non-reactive NAVSIM v2 drop to **9–68% turn pass rates** in closed-loop simulators due to covariate shift, off-road drift, and compounding lateral errors when the ego vehicle executes its own steering commands.
- In closed-loop **AlpaSim** (`NVlabs/alpasim`) evaluation, `Qwen-Drive-1.0-RL` scores **0.37 at-fault** compared to **0.45** for `Alpamayo 1.5`.
- This gap explains why comma.ai moved to **world-model RL** in openpilot 0.11.x and why every external neural planner deployed on a comma four MUST be paired with:
  1. Closed-loop simulation testing (CARLA, CommonRoad, AlpaSim), and
  2. A deterministic kinematic safety shield (TUM Frenetix) + unmodified panda ISO 11270 limits.

---

## 3. Deep Technical Critique for Comma Four + Orin NX 16GB

### A. Qwen-Drive-1.0 (`QwenLM/Qwen-Drive-1.0`)
- **Why it matters:** Strongest fully permissive (**Apache-2.0** code + weights) unified driving VLM. Keeps `Qwen3.5-4B` unmodified, adds a 0.5 GB BEV 3D probe (DETR 3D detector + UNet map seg + 3D UNet occupancy) and a 1.1B (2.1 GB) flow-matching Planning Expert.
- **Benchmarks:** **90.7 PDMS** (91.4 best-of-6) on NAVSIM v1.1; **8.45 val / 7.91 test RFS** on WOD-E2E; **69.43** driving VQA average; **0.565 m ADE @ 3s** (#1 on KITScenes-Multimodal).
- **4 Engineering Constraints on Orin NX 16GB:**
  1. **Memory:** 11.2 GB raw BF16 weights require ≥24 GB VRAM for full BF16 planning. On Orin NX 16GB, use **4-bit quantized VLM** (GGUF/`llama.cpp` or TensorRT-LLM, ~3–4 GB weights + KV cache) strictly as a **0.5–1 Hz gated semantic/navigation reasoner** — never as a 20 Hz direct steering loop.
  2. **Offline Teacher Role:** On a workstation GPU (≥24 GB VRAM), Qwen-Drive-1.0 is an ideal **Apache-2.0 offline auto-labeling teacher** for distilling drivable space, road edges, and preferred trajectories from your `comma_recordings/`.
  3. **No Public Training Scripts:** The GitHub repo ships inference & evaluation (`QwenDriveForPlanning`), not the 4-stage training pipeline.
  4. **Explanation–Action Drift:** `generate_text` inspects only passed images and omits ego history and navigation commands; never assume textual explanations strictly match planned trajectories.

### B. Autoware Foundation AutoE2E (`autowarefoundation/auto_e2e`)
- **Why it matters:** Cleanest open-source **10 Hz camera-first reactive planner** that natively emits **6.4 s of acceleration and curvature** (aligning directly with openpilot's lateral curvature controller) and supports optional HD/SD map + route rasters.
- **Benchmarks:** Up to **~76 FPS** on RTX 5080 (BS=1, SwinV2-Tiny, feature-concat). Zero-shot cameras-only (`nuplan-epoch-5`) achieves **0.792 m ADE @ 3s** and **1.058 m** lateral error on KITScenes-Multimodal; adding HD map + route drops lateral error to **0.984 m** and ADE @ 3s to **0.744–0.745 m**.
- **Constraints:**
  1. Requires **6 surround cameras** out of the box → requires pruning/retraining to dual front cameras for a pure comma four rig, OR adding 4 side/rear cameras to the Orin NX.
  2. Checkpoints are **CC BY-NC-SA 4.0** (non-commercial), though code is **Apache-2.0** (retraining from scratch on permissive data yields permissive weights).
  3. No turnkey ROS 2 / Autoware node wrapper in the repo yet.

### C. Single-Camera Specialists: SparseWAM & BADAS-3.0
- **SparseWAM (`AutoLab-SAI-SJTU/SparseWAM`, `arXiv:2611.00044`):** Achieves **92.6 PDMS** (NAVSIM v1) and **90.1 EPDMS** (NAVSIM v2) using **1 front camera** at **164 ms** PyTorch latency by compressing visual features to 16 register tokens/frame. Top candidate for TensorRT FP16/INT8 conversion on Orin NX 16GB without adding side cameras.
- **BADAS-3.0 (`arXiv:2611.26294`):** 1B video encoder + 4 lightweight perception/planning heads explicitly targeting single-camera real-time latency.
