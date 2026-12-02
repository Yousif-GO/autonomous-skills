# Autonomous Driving Datasets & Hugging Face Model Catalog

<p align="center">
  <img src="../Media/tracks/track-training-nrrft.svg" alt="06_DATASETS_AND_HF_CATALOG" width="100%">
</p>

> **Navigation:** [📚 All Manuals](./README.md) · [🏋️ Training Track](../skills/training-and-data/README.md) · [🏠 Repo Home](../README.md)

> **Disk Space Policy:** Full autonomous driving datasets range from tens of gigabytes to **133 TB**. This workspace stores **all Hugging Face model/dataset metadata cards and READMEs locally** under `huggingface/` (zero bloat), and provides `scripts/download_datasets_selective.sh` so you can pull only the specific shards or quantized weights you need.

---

> **Full 3-Year (2024–2026) Research Index:** For the expanded cross-domain index covering **72 GitHub repos**, **65 arXiv papers**, and **33 Hugging Face hubs** across On-Road, Autonomous Racing (`A2RL Vmax`, `BETTY`, `AssettoCorsaGym`), and Off-Road (`ORAD-3D`, `STONE`, `GOOSE-Ex`, `GOOSELoc`, `FoMo`, `LiDARDustX`, `DigiForests`, `GrandTour`), see [`09_COMPLETE_2024_2026_RESEARCH_INDEX.md`](./09_COMPLETE_2024_2026_RESEARCH_INDEX.md).

## 1. Hugging Face Models Catalog

| Model | HF Repo ID | License | Weight Size (Full) | Local Metadata Card | Role in Comma Four / Orin NX Pipeline |
|---|---|---|---|---|---|
| **Qwen-Drive-1.0-4B** | `Qwen/Qwen-Drive-1.0-4B` | **Apache-2.0** | ~11.2 GB BF16 (9.1 GB VLM + 2.1 GB Planner) | `huggingface/models/Qwen__Qwen-Drive-1.0-4B/` | Workstation teacher (BF16) + 4-bit quantized gated VLM on Orin NX 16GB |
| **Autoware AutoE2E** | `AutowareFoundation/auto_e2e` | Code: Apache-2.0<br>Weights: **CC BY-NC-SA 4.0** | ~320 MB (79.9M Reactive Model) | `huggingface/models/AutowareFoundation__auto_e2e/` | Reference 10 Hz reactive BEV + GRU curvature planner |
| **NVIDIA Alpamayo2-Edge** | `nvidia/Alpamayo2-Edge` | Code: Apache-2.0<br>Weights: **OpenMDW-1.1** (NC) | ~5.3 GB BF16 (2.65B params; 12.06 GiB peak VRAM) | `huggingface/models/nvidia__Alpamayo2-Edge/` | Research reference for Front Wide + Tele + 1D nav string VLA |
| **NVIDIA Alpamayo 1.5** | `nvidia/Alpamayo-1.5-10B` | Code: Apache-2.0<br>Weights: **OpenMDW-1.1** (NC) | ≥30 GB (10B params) | `huggingface/models/nvidia__Alpamayo-1.5-10B/` | Workstation/server causal reasoning VLA benchmark |

---

## 2. Public Autonomous Driving Datasets Catalog

| Dataset | Official URL / HF Repo | Scale & Geography | Modalities & Annotations | License & Gating | Primary Use for Comma Four / Orin NX |
|---|---|---|---|---|---|
| **Local Comma 4 Logs** | `comma_recordings/` (Local) | Unlimited local drives (1.3 GB currently in workspace) | Synchronized dual 140 dB HDR (`fcamera.hevc`, `ecamera.hevc`), `rlog.zst` CAN/IMU/GPS | Private (your own data) | **#1 highest-ROI** fine-tuning & NR-RFT intervention mining |
| **commaVQ** | `https://huggingface.co/datasets/commaai/commavq` | 100k min tokenized video | Exact comma road camera intrinsics | Open (MIT/comma) | World-model pretraining aligned to comma optics |
| **commaSteeringControl** | `https://huggingface.co/datasets/commaai/commaSteeringControl` | ~12,500 hrs steering data | CAN steering torque, curvature, speed, lateral accel | Open (MIT/comma) | Lateral torque system ID & controller tuning |
| **comma2k19** | `https://github.com/commaai/comma2k19` | 33 hrs California highway | Road video, CAN, IMU, GPS, fused pose | MIT | Baseline calibration & replay validation |
| **comma10k** | `https://github.com/commaai/comma10k` | 10,000+ crowd-labeled frames | Semantic segmentation masks (road, lane markings, cars) | MIT | Lightweight road/lane segmentation supervision |
| **KITScenes Multimodal v2.0** | `https://huggingface.co/datasets/KIT-MRT/KITScenes-Multimodal` | 2,079 scenes (11.8 h, 339 km, Germany) | 9 cameras (72.5 MPix), Lanelet2 HD maps + **OSM SD maps** | Research (check HF card) | Validating OSM SD-map navigation fusion |
| **KITScenes LongTail v2.1** | `https://huggingface.co/datasets/kit-mrt/kitscenes-longtail` | 1,000 long-tail scenes | Multilingual (EN/ES/ZH) long-tail reasoning + cameras | Gated (`auto`) on HF | Stress-testing gated VLM reasoning |
| **NVIDIA PhysicalAI-AV** | `https://huggingface.co/datasets/nvidia/PhysicalAI-Autonomous-Vehicles` | 1,700 hrs, 306,152 20-s clips, **133 TB**, 25 countries | Multi-camera + Foundation4D labels + ego motion | Gated (`auto`), NVIDIA AV (non-commercial) | Large-scale cloud pretraining / Alpamayo eval |
| **nuPlan v1.1 & NAVSIM v1/v2** | `https://www.nuscenes.org/nuplan` & `https://github.com/autonomousvision/navsim` | 1,300+ hrs, 15,000+ logs (4 cities) | Multi-camera, HD maps, nav commands, PDMS/EPDMS | CC BY-NC-SA 4.0 (non-commercial) | Core benchmark for AutoE2E, SparseWAM, Qwen-Drive, ReCogDrive |
| **Waymo Open Dataset (WOD-E2E)** | `https://waymo.com/open/` & `repos/industry/waymo-open-dataset` | 4,021 long-tail 20-s segments (~12 hrs) | 8 cameras @ 10 Hz, high-level nav commands, rationales, RFS | Code: Apache-2.0; Data: Non-commercial | Front-camera navigation edge-case evaluation |
| **Wayve LingoQA & WayveScenes101** | `repos/industry/wayve-LingoQA` & `repos/industry/wayve-wayve_scenes` | 101 US/UK scenes (101k images, 5 cams @ 10 Hz, 1080p) + QA | Driving VQA + Lingo-Judge; 3DGS/NeRF novel-view synthesis | Code: MIT; Data: Non-commercial | VLM comprehension eval & closed-loop novel-view sim |
| **Argoverse 2** | `https://www.argoverse.org/av2.html` & `repos/industry/argoverse-av2-api` | 1,000 3D urban scenes, 250k motion forecasting, 1,000 map-change | Stereo + ring cameras, HD maps, stale-map scenarios | CC BY-NC-SA 4.0 | Stereo 3D perception & stale-map / roadwork deviations |
| **INDUS-AD** | Search HF / project page (`INDUS-AD`) | 85.31 hrs (588.57 cam-hrs), 4 TB (Bengaluru, India) | 7 cameras, GNSS, dense depth/semantic archives | CC BY-NC 4.0 | Stress-testing laneless, unstructured, dense-traffic lateral policies |

---

## 3. Selective Download Commands

Use `scripts/download_datasets_selective.sh` (or `huggingface-cli` directly) to pull only what fits your current disk budget:

```bash
# Authenticate for gated Hugging Face datasets (KITScenes LongTail, NVIDIA PhysicalAI-AV)
huggingface-cli login

# Example 1: Download Qwen-Drive-1.0-4B full weights (~11.2 GB, Apache-2.0) for workstation teacher
huggingface-cli download Qwen/Qwen-Drive-1.0-4B --local-dir ./weights/Qwen-Drive-1.0-4B

# Example 2: Download Autoware AutoE2E reactive checkpoint (~320 MB, CC BY-NC-SA 4.0)
huggingface-cli download AutowareFoundation/auto_e2e --local-dir ./weights/auto_e2e

# Example 3: Download commaSteeringControl metadata / sample shards
huggingface-cli download commaai/commaSteeringControl --repo-type dataset --local-dir ./datasets/commaSteeringControl --include "README.md" "*.parquet"
```
