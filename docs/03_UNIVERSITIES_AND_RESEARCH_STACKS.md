# University & Research Lab Stacks (TUM, Politecnico di Milano, KIT-MRT, OpenDriveLab, SJTU)

<p align="center">
  <img src="../Media/tracks/track-research-ecosystem.svg" alt="03_UNIVERSITIES_AND_RESEARCH_STACKS" width="100%">
</p>

> **Navigation:** [📚 All Manuals](./README.md) · [🧠 Research Track](../skills/models-and-research/README.md) · [🏠 Repo Home](../README.md)

European and global university robotics laboratories supply the **deterministic kinematic verification**, **OpenStreetMap SD-map fusion**, **complexity-aware VLM gating**, and **single-camera world-action modeling** that pure end-to-end neural policies still lack.

---

## 1. Technical University of Munich (TUM — AVS, CPS, FTM, CommonRoad)

### Cloned Local Repositories
- `repos/universities/TUM-Frenetix` (`TUM-AVS/Frenetix`)
- `repos/universities/TUM-Frenetix-Motion-Planner` (`TUM-AVS/Frenetix-Motion-Planner`)
- `repos/universities/TUM-Frenetix-RL` (`TUM-AVS/Frenetix-RL`)
- `repos/universities/TUM-commonroad-io` (`CommonRoad/commonroad-io`)
- `repos/universities/TUM-commonroad-raceline-planner` (`CommonRoad/commonroad-raceline-planner`)
- `repos/universities/TUM-EthicalTrajectoryPlanning` (`TUMFTM/EthicalTrajectoryPlanning`)
- `repos/universities/TUM-SPARK-camera-det` (`TUMFTM/SPARK-camera-det`)
- `repos/universities/TUM-FM-AD-Survey` (`TUM-AVS/FM-AD-Survey`)

### Downloaded Papers
- `papers/TUM-Frenetix_2402.01443.pdf` — *FRENETIX: A High-Performance and Modular Motion Planning Framework for Autonomous Driving*
- `papers/TUM-FM-AD-Survey_2506.11526.pdf` — *Foundation Models in Autonomous Driving: A Survey on Scenario Generation and Scenario Analysis* (348+ paper index)

### Direct Role in a Comma Four + Jetson Orin NX 16GB Stack
1. **Deterministic Lateral Safety Shield (20–50 Hz on Orin NX 8-Core Cortex-A78AE CPU, `< 0.5 GB RAM`):**
   - Installable via `pip install frenetix` (C++/Fortran core).
   - Takes the reactive neural model's output waypoints as the Frenet reference path.
   - Enforces vehicle wheelbase, maximum curvature, lateral acceleration, and lateral jerk limits using Frenetix's single-track kinematic feasibility checker and collision risk scoring.
   - Discards or clips infeasible swerves before sending curvature targets back to comma four's `plannerd`.
2. **Closed-Loop Scenario Testing & Minimum-Curvature Smoothing:**
   - `commonroad-io` + `Frenetix-Motion-Planner` provide multi-agent closed-loop testing and C++ Drivability Checking.
   - `commonroad-raceline-planner` provides minimum-curvature reference path smoothing.
   - `Frenetix-RL` demonstrates PPO-based cost-weight adaptation over deterministic Frenet primitives.

---

## 2. Politecnico di Milano (AIRLab & AIDA / PoliMOVE)

### Cloned Local Repositories (AIRLab)
- `repos/universities/POLIMI-ActThinkAbstain` (`AIRLab-POLIMI/ActThinkAbstain`, **MIT License**)
- `repos/universities/POLIMI-BTGenBot-2` (`AIRLab-POLIMI/BTGenBot-2`, **MIT License**)
- `repos/universities/POLIMI-multimodal-BT` (`AIRLab-POLIMI/multimodal-BT`, **MIT License**)
- `repos/universities/POLIMI-ROAMFREE` (`AIRLab-POLIMI/ROAMFREE`)

### Downloaded Papers
- `papers/POLIMI-ActThinkAbstain_2603.05147.pdf` — *Act, Think or Abstain: Complexity-Aware Adaptive Inference for Vision-Language-Action Models*
- `papers/POLIMI-BTGenBot-2_2602.01870.pdf` — *BTGenBot-2: Efficient Behavior Tree Generation with Small Language Models*

### Direct Role in a Comma Four + Jetson Orin NX 16GB Stack
1. **Complexity-Aware Adaptive VLM Gating (`ActThinkAbstain`):**
   - Dynamically classifies driving scenes into **Act** (routine road → stay in fast 10–20 Hz reactive loop; VLM sleeps), **Think** (complex intersection, fork, merge, construction zone → wake 4-bit `Qwen-Drive-1.0` at 0.5–1 Hz), or **Abstain** (high uncertainty/anomaly → trigger conservative fallback / alert driver).
   - Solves the Jetson Orin NX 16GB thermal & compute budget by preventing continuous autoregressive decoding.
2. **Structured Behavior Trees (`BTGenBot-2` & `multimodal-BT`):**
   - Translates VLM semantic/navigation outputs into deterministic **Behavior Tree** nodes that emit discrete openpilot `Desire` commands (keep lane, lane change left/right, turn left/right) instead of raw steering angles — isolating 100 Hz lateral stability from VLM latency and explanation–action drift.
3. **AIDA / PoliMOVE Operational Reference (`aida.polimi.it`):**
   - Primarily competition/industrial (not drop-in public GitHub stacks): high-speed autonomy records (318 km/h AV-24; 285 km/h unsupervised production car; Vallecamonica hill climb) and ≤30 km/h urban Robo-Sharing with 4G edge-case oversight. Valuable architectural reference for degraded-GPS mountain/hill-climb lateral control and human-supervised urban edge cases.

---

## 3. Karlsruhe Institute of Technology (KIT-MRT)

### Cloned Local Repositories & HF Cards
- `repos/universities/KIT-MRT-kitscenes` (`KIT-MRT/kitscenes`)
- `huggingface/datasets/KIT-MRT__KITScenes-Multimodal/`
- `huggingface/datasets/kit-mrt__kitscenes-longtail/`

### Downloaded Papers
- `papers/KITScenes-Multimodal_2606.02956.pdf` — *The Road Ahead in Autonomous Driving: The KITScenes Multimodal Dataset* (NeurIPS 2026: 2,079 scenes, 11.8 h, 339 km, 9 cameras / 72.5 MPix, Lanelet2 HD maps + **OSM SD maps**)
- `papers/KITScenes-LongTail_2603.23607.pdf` — *KITScenes LongTail Dataset* (1,000 multilingual EN/ES/ZH long-tail reasoning scenes)

### Direct Role in a Comma Four + Jetson Orin NX 16GB Stack
- **OSM SD-Map Prior Validation (`SDTagNet`):** Proves that lightweight OpenStreetMap SD-map priors improve camera-only lane centerline perception (**19.4 vs. 18.0 AP** over MapTRv2) on complex European roads — directly validating the use of `mapd` / OSM SD-map rasters as a low-cost prior for comma four's forward-only cameras.

---

## 4. OpenDriveLab & Shanghai Jiao Tong University (AutoLab-SAI-SJTU)

### Cloned Local Repositories & Downloaded Papers
- `repos/universities/OpenDriveLab-E2E-AD` (`OpenDriveLab/End-to-end-Autonomous-Driving`) — Canonical IEEE T-PAMI curated index of E2E papers, world models, benchmarks, causal confusion, covariate shift, and distillation methods.
- `papers/OpenDriveLab-E2E-Survey_2306.16927.pdf` — *End-to-End Autonomous Driving: Challenges and Frontiers*
- `papers/OpenDriveLab-UniAD_2212.10156.pdf` — *Planning-oriented Autonomous Driving (UniAD)*
- `repos/frontier_models/SparseWAM` (`AutoLab-SAI-SJTU/SparseWAM`) + `papers/SparseWAM_2611.00044.pdf` — Single-front-camera world-action model (92.6 PDMS on NAVSIM v1, 90.1 EPDMS on NAVSIM v2, 164 ms PyTorch latency).
