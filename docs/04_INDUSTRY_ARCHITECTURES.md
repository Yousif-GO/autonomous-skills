# Industry Autonomous Driving Architectures (2025–2026) & Transferable Lessons for Comma Four

<p align="center">
  <img src="../Media/tracks/track-research-ecosystem.svg" alt="04_INDUSTRY_ARCHITECTURES" width="100%">
</p>

> **Navigation:** [📚 All Manuals](./README.md) · [🧠 Research Track](../skills/models-and-research/README.md) · [🏠 Repo Home](../README.md)

Across 2025–2026, major autonomous driving programs converged on **end-to-end neural policies trained with world-model simulation and reinforcement learning (RL)** while diverging on sensor/compute philosophy (pure-vision fleet-trained stacks vs. multi-sensor L4 stacks). This document summarizes every major program and extracts the exact engineering lessons transferable to a **comma four + Jetson Orin NX 16GB** lateral-only stack.

---

## 1. Deployed Industry Vehicle & Software Matrix

| Company & System | Core Architectural Solution (2025–2026) | Deployed Vehicle Sensors | Onboard Compute & Hardware | Public Code / Models / Datasets |
|---|---|---|---|---|
| **Tesla**<br>FSD v13 / v14 / v15 | Single E2E "Photon In → Control Out" foundation model (~36 Hz) with auxiliary 3D occupancy, object, and language-trace heads; v15 (Nov 2026) introduces a ~10B model + real-time "Reality View" neural re-renderer | Camera-only (Model 3/Y): 7–8× 5 MP HDR cameras (2 active forward + 2025+ front bumper cam, 36+ fps); Model S/X HW4 retains forward Phoenix radar | HW4 / AI4: Dual redundant 7 nm FSD 2 SoCs (~500+ TOPS est., ~100 W); AI4+ / Cybercab doubles RAM toward 64 GB | None (proprietary; 6M+ fleet, 18.3B+ supervised miles) |
| **Waymo**<br>6th-Gen Driver & EMMA / WWM | Multi-sensor ML fusion + **EMMA** multimodal LLM (CoT + 3D/road-graph co-training), ensemble distillation, preference alignment, and **Waymo World Model** (built on DeepMind Genie 3) | 42% fewer sensors than 5th-gen: 13× 17 MP HDR cameras (with wipers), 4 LiDARs, 6 imaging radars, External Audio Receivers (EARs) for sirens | Waymo custom silicon with full compute, braking, and steering redundancy (Waymo Ojai / Hyundai IONIQ 5) | `waymo-research/waymo-open-dataset` incl. **WOD-E2E** (CVPR 2026); `papers/Waymo-EMMA_2410.23262.pdf` |
| **Baidu Apollo**<br>ADFM, RT6 & Apollo World | Apollo ADFM (VLA-based E2E refinement) + Apollo World Model closed-loop virtual validation ("2+3") + 10-layer redundancy & 6-layer MRC fail-safe; also ships lightweight-map camera-only ASD/ANP3 | RT6 Robotaxi: 38–40 sensors (8 LiDARs, 6 mmWave radars, 12 ultrasonic, 12 cameras), detachable steering wheel (~$28k–$37k BOM) | Dual redundant compute totaling 1,200 TOPS (Apollo 10.0 also supports L4 on a single NVIDIA Orin) | `ApolloAuto/apollo`, `ApolloAuto/Apollo-Vision-Net` + `Deployment` (**Apache-2.0**) |
| **Wayve**<br>AI Driver, GAIA-2, LINGO-2 | Mapless E2E "Embodied AI" generalizing across 500+ cities without HD maps; **GAIA-2** multi-view generative video world model; **LINGO-2** explainable VLA | Camera-centric core; Nissan next-gen ProPILOT (FY27) pairs Wayve with 11 cameras, 5 radars, 1 roof LiDAR; London Uber robotaxis launched Sept 2026 | Vehicle-agnostic software; Tokyo Uber/Nissan prototypes run on NVIDIA DRIVE Hyperion | `wayveai/LingoQA`, `wayveai/wayve_scenes` (WayveScenes101), `fiery`, `mile`; `papers/Wayve-GAIA-2_2503.20523.pdf` |
| **XPeng**<br>VLA 2.0 / 3.0 & YOYO-01 | Pure-vision E2E vision-to-action (VLA 2.0 removes language translation bottleneck; HybridViT Lite shrinks image tokens 67%; trained on 100M+ clips) inside 3-speed Turing Physical AI (System 0 chassis, System 1 fast VLA 2.0, System 2 slow VLM) | Pure vision (no LiDAR, no HD maps) on consumer vehicles & YOYO-01 Robotaxi (Guangzhou driverless trials late 2026) | In-house Turing AI chip: 750 effective TOPS, 40-core CPU, 2× NPU, up to 30B models (1–3 chips in cars; 4 chips / ~3,000 TOPS in Robotaxi) | Limited (VW launch customer; no public GitHub/HF weights verified) |
| **Zhuoyu (DJI Automotive)**<br>Chengxing Platform | Deleted 8 years of rule-based code in 2024 to go all-in on binocular-enhanced E2E driving; exploits drone-heritage inertial stereo vision for 0.05–0.1 m 3D obstacle depth without LiDAR or HD maps | Camera-only 7V: front 8 MP inertial binocular stereo pair + 1 rear + 4 surround fisheye (also 10V & LiDAR tiers) | Ultra-efficient: **32 TOPS** (TI TDA4-VH) for highway/memory NOA or **100 TOPS** (Qualcomm 8650) for map-free urban NOA | Commercial Tier-1 (50+ models across VW, SGMW, Hongqi, Chery) |
| **BYD**<br>God's Eye C / B / A | Multimodal Xuanji AI architecture (integrating DeepSeek) across three hardware tiers; entry-level God's Eye C ships standard even on sub-$10k EVs | God's Eye C (DiPilot 100): tri-camera front cluster (dual 8 MP 120° wide binocular + 8 MP tele) + surround cams/radars (no LiDAR); B/A add 1–3 LiDARs | ~100 TOPS (C, highway NOA + AEB @ 100 km/h), ~300 TOPS (B, urban NOA), ~600 TOPS (A); in-house 4 nm SoC in dev | Proprietary OEM stack |
| **Mobileye**<br>Surround ADAS / SuperVision / Chauffeur | Three pillars: **REM** crowdsourced semantic maps (~10 KB/km), **RSS** mathematical driving-policy safety rules, and **True Redundancy** (independent camera-only & radar/LiDAR world models via late fusion) | Surround ADAS / SuperVision: cameras + radar (360° vision); Chauffeur / Drive: adds 360° imaging radars + front LiDAR | EyeQ6H (7 nm, 34 TOPS INT8, handles 11 sensor streams on 1 chip); 3× EyeQ6H for Chauffeur | RSS open spec (`papers/Mobileye-RSS_1708.06374.pdf`); weights & REM proprietary |
| **Huawei & Li Auto**<br>ADS 4.0 WEWA / MindVLA | **Huawei WEWA** rejects onboard VLAs in favor of cloud World Engine (mines failure logs → RL post-training) + onboard World Action model. **Li Auto MindVLA-U1** emits an autoregressive intent token as CFG for MoE action diffusion | Huawei ADS SE/Pro: pure vision/light maps; Max/Ultra: 192-line + solid-state LiDAR | Automotive domain controllers (NVIDIA Orin/Thor, Huawei MDC, Li Auto Mach M100) | `papers/LiAuto-MindVLA-U1_2605.12624.pdf`; weights closed |
| **Motional**<br>nuPlan & SpanVLA | **SpanVLA**: sparse-KV flow-matching action bridge + **NR-RFT** (Negative-Recovery Reinforcement Fine-Tuning on 36K positive/negative/recovery samples) | Multi-camera urban robotaxi fleet | Automotive compute | `motional/nuplan-devkit`, `motional/SpanVLA`; `papers/SpanVLA_2604.19710.pdf` |

---

## 2. Six Transferable Engineering Lessons for Comma Four + Orin NX 16GB

1. **Decouple Slow Reasoning from Fast Control (Tesla, XPeng, Huawei, Li Auto):**
   - Even with 500–3,000 TOPS, leaders never run verbose autoregressive text decoding inside the high-frequency steering loop.
   - *Action:* Run fast vision-to-curvature/trajectory at 10–20 Hz (openpilot/JetLink, SparseWAM, or front-adapted AutoE2E), and restrict any quantized VLM (`Qwen-Drive-1.0` 4-bit) to low-frequency (0.5–1 Hz) discrete intent (`Desire` / Behavior Tree triggers).
2. **Train on Failures & Recoveries, Not Just Clean Highway Drives (Motional SpanVLA & Huawei World Engine):**
   - Adding just 3K suboptimal ("negative") trajectories + 3K expert recovery trajectories via asymmetric **NR-RFT** dramatically reduces covariate-shift collapse in merges and obstacle avoidance.
   - *Action:* Mine your local `comma_recordings/` specifically for manual steering interventions and lane-drift recoveries; weight corrective steering higher and penalize pre-intervention drift trajectories.
3. **Distill Heavy Foundation Teachers with 3D Auxiliary Supervision (Tesla, Waymo EMMA, Qwen-Drive, NVIDIA Hydra-MDP):**
   - Co-training with 3D detection, occupancy, and road-graph supervision significantly boosts trajectory planning accuracy.
   - *Action:* Run Apache-2.0 `Qwen-Drive-1.0` or `Apollo-Vision-Net` offline on a workstation GPU over your recorded comma four videos to auto-label drivable space, road edges, and preferred trajectories, then distill into a compact TensorRT/ONNX student.
4. **Use Lightweight Semantic Map Priors to Compensate for Forward-Only Vision (Mobileye REM & Baidu):**
   - ~10 KB/km semantic road vectors enable accurate lane centering on unmarked roads.
   - *Action:* Inject `mapd` / OpenStreetMap SD-map geometry (upcoming curvature, lane counts, fork topology) into your Orin NX lateral planner or `Desire` generator.
5. **Respect the Binocular Stereo Caveat (Zhuoyu/DJI & BYD God's Eye C):**
   - 32–100 TOPS map-free driving is proven feasible well within Orin NX 16GB's 157 TOPS — **but** both Zhuoyu and BYD rely on a matched dual 8 MP wide-angle binocular stereo pair for 0.05–0.1 m 3D depth.
   - *Action:* Because comma four pairs a **wide** camera with a **narrow/telephoto** camera, use the narrow lens for long-range curvature lookahead and temporal monocular cues — or attach a dedicated USB/CSI stereo camera to the Orin NX if Zhuoyu-style 3D obstacle depth is needed.
6. **Wrap Neural Steering in Formal Mathematical & Hardware Bounds (Mobileye RSS & Baidu MRC):**
   - Never trust an unconstrained neural steering output.
   - *Action:* Pair **TUM Frenetix** (single-track kinematic feasibility filter on Orin NX CPU) + unmodified **comma panda ISO 11270** hardware torque/rate checks + **MADS** longitudinal human/ACC authority.
