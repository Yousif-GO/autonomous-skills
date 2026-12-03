# Autonomous Skills — Full-Spectrum Autonomous Vehicle Engineering

<p align="center">
  <img src="./Media/readme/hero.svg" alt="Autonomous Skills: On-Road & Edge AD, Autonomous Racing, and Off-Road Field Autonomy for Google Antigravity and Claude Code" width="100%">
</p>

<p align="center">
  <b>An open-source engineering knowledge base and modular skill pack that equips AI coding agents (Google Antigravity, Claude Code, Gemini CLI, Codex, Cursor) and robotics engineers with verified 2024–2026 best practices across the entire autonomous vehicle field.</b>
</p>

<p align="center">
  <a href="https://github.com/Yousif-GO/autonomous-skills/stargazers"><img src="https://img.shields.io/github/stars/Yousif-GO/autonomous-skills?style=for-the-badge&logo=github&color=a24bf5&labelColor=140f2a" alt="GitHub stars"></a>
  <a href="./.claude-plugin/plugin.json"><img src="https://img.shields.io/badge/Skills-17_Modular-5ee0d6?style=for-the-badge&labelColor=0a2027" alt="17 Modular Skills"></a>
  <a href="./docs/09_COMPLETE_2024_2026_RESEARCH_INDEX.md"><img src="https://img.shields.io/badge/2024–2026_Index-96_Repos_%7C_65_Papers_%7C_33_HF-60a5fa?style=for-the-badge&labelColor=0e1b33" alt="96 Repos, 65 Papers, 33 Hugging Face"></a>
  <a href="./docs/00_MASTER_GUIDELINES.md"><img src="https://img.shields.io/badge/Safety-ISO_11270_%7C_4_Gates-34d399?style=for-the-badge&labelColor=08241d" alt="ISO 11270 4-Gate Safety"></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-f472b6?style=for-the-badge&labelColor=240d1e" alt="MIT License"></a>
</p>

<br>

<p align="center">
  <img src="./Media/readme/pillars.svg" alt="Three Autonomy Domains: On-Road & Edge AD, Autonomous Racing, and Off-Road Field Robotics" width="100%">
</p>

<p align="center">
  <img src="./Media/readme/stats.svg" alt="15 modular skills, 10 field manuals, 72 curated GitHub repos, 65 verified arXiv papers and 33 Hugging Face hubs" width="100%">
</p>

---

## What You Can Do With `autonomous-skills`

Instead of letting an AI assistant hallucinate impossible VRAM budgets, suggest 200 ms VLAs inside a 100 Hz steering loop, or ignore non-commercial dataset licenses, `autonomous-skills` gives your agent **progressive-disclosure domain modules** grounded in measured hardware, competition post-mortems, and production deployments:

| Who It's For | Real-World Workflows & Use Cases | Start Here |
|---|---|---|
| **On-Road ADAS & Robotaxi Engineers** | Design L2+ camera-only retrofits (openpilot/MADS, comma four, Jetson Orin NX) or L4 multi-sensor stacks (Autoware, Apollo, Waymo/Tesla/Mobileye patterns); audit unified RAM, thermal derating, and ISO 11270 safety boundaries. | [`skills/hardware-and-openpilot/`](./skills/hardware-and-openpilot/README.md) · [`av-architecture-review`](./skills/core/av-architecture-review/SKILL.md) |
| **Autonomous Racing Teams (IAC / A2RL / FSD / RoboRacer)** | Architect sub-10 ms high-speed perception (`TUM SPARK` 45 Hz keypoints+PnP, `UNIMORE` 4.5 ms 7-cam `tkDNN`, `RoRaTrack`, ZED2 cone geometry, event cameras), offline RL (`AssettoCorsaGym`, Sony AI vision RL, `RLPP`), and drift/limit-of-handling control. | [`skills/racing/`](./skills/racing/README.md) · [`07_AUTONOMOUS_RACING_RESEARCH.md`](./docs/07_AUTONOMOUS_RACING_RESEARCH.md) |
| **Off-Road, Ag, Mining, Construction & Defense Roboticists** | Design perception for dust, mud, snow, canopy, and GNSS denial (76–81 GHz 4D imaging radar, thermal IR, Ouster REV8, `DINOv3`/`GOOSE` 2D/3D, `PIVOT`/`VAMOS`/`MAT`), terramechanics safety (`CVaR-MPPI`, Bekker monitor, `Chrono 10.0`), and mixed-fleet retrofit kits. | [`skills/offroad/`](./skills/offroad/README.md) · [`08_OFFROAD_AUTONOMOUS_SYSTEMS.md`](./docs/08_OFFROAD_AUTONOMOUS_SYSTEMS.md) |
| **ML, VLA & World-Model Researchers** | Compare 2024–2026 open models (`Qwen-Drive-1.0`, `AutoE2E`, `Alpamayo 1.5 / 2`, `SparseWAM`, `SpanVLA`, `AutoMoT`, `Cosmos 3 Nano`, `OmniVLA`, `DINOv3`), navigate Apache-2.0 vs. CC BY-NC / OpenMDW licenses, and avoid the open-loop vs. closed-loop reality gap. | [`skills/models-and-research/`](./skills/models-and-research/README.md) · [`09_COMPLETE_2024_2026_RESEARCH_INDEX.md`](./docs/09_COMPLETE_2024_2026_RESEARCH_INDEX.md) |
| **Training, Data & Simulation Engineers** | Build end-to-end training loops (`openpilot.distill`, `SpanVLA` NR-RFT intervention mining, teacher-student `Hydra-MDP` distillation) and validate in closed-loop simulators (`CARLA`, `CommonRoad`, `AlpaSim`, `AWSIM`, `Project Chrono`, `Verti-Bench`). | [`skills/training-and-data/`](./skills/training-and-data/README.md) · [`06_DATASETS_AND_HF_CATALOG.md`](./docs/06_DATASETS_AND_HF_CATALOG.md) |
| **Engineering Teams & Documentation Maintainers** | Enforce the mandatory **4-Gate Pre-Road Safety Protocol** before any physical test, and build alive, zero-JS animated GitHub SVG architecture diagrams & benchmark charts via `av-svg-docs`. | [`skills/core/`](./skills/core/README.md) · [`av-svg-docs`](./skills/core/av-svg-docs/SKILL.md) |

---

<img src="./Media/readme/section-01-architecture.svg" alt="01 Domains & Architectures" width="100%">

Autonomous driving spans vastly different physical regimes — yet across **street ADAS**, **250–300+ km/h motorsport**, and **dusty/unstructured off-road sites**, winning 2024–2026 systems share one unifying law: **keep fast perception, kinematic/terramechanics shields, and hardware safety bounds deterministic and sub-20 ms, while gating heavy semantic reasoning asynchronously.**

<p align="center">
  <img src="./Media/tracks/track-8layer-fullstack.svg" alt="8-Layer Open-Source End-to-End Autonomous Driving Stack & Offline Data Flywheel" width="100%">
</p>

<p align="center">
  <img src="./Media/tracks/track-racing-apex.svg" alt="Autonomous Racing Track: 250-300+ km/h Wheel-to-Wheel Apex Overtake & 45 Hz Perception" width="100%">
</p>

<p align="center">
  <img src="./Media/tracks/track-offroad-terrain.svg" alt="Off-Road Degraded-Environment Sensing: 76-81 GHz 4D Radar Dust Penetration & PIVOT Traversability" width="100%">
</p>

<details open>
  <summary><strong>Flagship Edge Reference Stack — Dual-Loop Decoupled Architecture (Slow VLM + Fast Reactive + CPU Kinematic Shield + 100 Hz ISO 11270)</strong></summary>
  <br>
  <p align="center">
    <img src="./Media/charts/arch-dual-loop-comma4.svg" alt="Dual-Loop Decoupled Architecture: Slow Gated VLM (0.5-1 Hz), Fast Reactive Loop + TUM Frenetix CPU Shield (10-50 Hz), and 100 Hz Hardware Safety" width="100%">
  </p>
</details>

---

<img src="./Media/readme/section-02-benchmarks.svg" alt="02 Benchmarks & Physics" width="100%">

<p align="center">
  <img src="./Media/charts/chart-vla-latency-blind-distance.svg" alt="Inference Latency vs Blind Forward Travel at 250 km/h across perception and VLA models" width="100%">
</p>

<p align="center">
  <img src="./Media/charts/chart-goose-2d-backbones.svg" alt="ICRA 2026 GOOSE 2D Fine-Grained Outdoor Segmentation Backbones (DINOv3, SigLIP2 vs SwinV2-Giant) and 57.98% Water IoU blind spot" width="100%">
</p>

<details>
  <summary><strong>More Animated Benchmarks — Off-Road Traversability (PIVOT / Velociraptor / MAT / Verti-WM) &amp; Edge Compute Bottlenecks</strong></summary>
  <br>
  <p align="center">
    <img src="./Media/charts/chart-offroad-traversability.svg" alt="PIVOT VLM-Hybrid vs Geometry-Only Traversability Autonomy and 2025-2026 Off-Road Breakthrough KPIs" width="100%">
  </p>
  <p align="center">
    <img src="./Media/charts/compare-hardware-compute.svg" alt="Edge Compute Comparison: Memory Capacity & Bandwidth" width="100%">
  </p>
</details>

---

<img src="./Media/readme/section-03-safety.svg" alt="03 Safety & Training" width="100%">

<p align="center">
  <img src="./Media/charts/flow-4-safety-gates.svg" alt="Mandatory 4-Gate Pre-Road Validation Protocol: Offline Shadow Replay, Closed-Loop Sim, On-Car Shadow Log, and Empty-Lot Hardware Fail-Safe Drill" width="100%">
</p>

<p align="center">
  <img src="./Media/tracks/track-training-nrrft.svg" alt="End-to-End Training Pipeline: NR-RFT Intervention Mining & Offline Teacher Distillation" width="100%">
</p>

### Complete 3-Year (2024–2026) Research Ecosystem Included
Browse the verified cross-domain master catalog in **[`docs/09_COMPLETE_2024_2026_RESEARCH_INDEX.md`](./docs/09_COMPLETE_2024_2026_RESEARCH_INDEX.md)** — or pull any domain locally using the automated downloader:

| Domain | Open GitHub Repos | Verified arXiv Papers (2024–2026) | Hugging Face Models & Datasets |
|---|---:|---:|---:|
| **On-Road, Edge ADAS, VLAs, Universities & Industry** | **43** | **25** | **13** |
| **Autonomous Racing (IAC, A2RL, RoboRacer, FSD, Drone)** | **9** | **20** | **6** |
| **Off-Road & Field Robotics (4D Radar, GOOSE, Chrono, Ag/Mining)** | **20** | **20** | **14** |
| **Full-Stack Middleware, SLAM, NMPC, Simulators & Data Flywheel** | **24** | — | — |
| **Total Verified Primary Sources** | **96 repos** | **65 papers** | **33 HF hubs** |

```bash
# Download ALL 96 repos (shallow), 65 arXiv PDFs, and 33 HF metadata cards (or filter by domain):
AD_WORKSPACE=/path/to/ad-workspace python3 scripts/download_ad_research_pack.py --domain all
AD_WORKSPACE=/path/to/ad-workspace python3 scripts/download_ad_research_pack.py --domain fullstack
AD_WORKSPACE=/path/to/ad-workspace python3 scripts/download_ad_research_pack.py --domain racing
AD_WORKSPACE=/path/to/ad-workspace python3 scripts/download_ad_research_pack.py --domain offroad
AD_WORKSPACE=/path/to/ad-workspace python3 scripts/download_ad_research_pack.py --domain street
```

---

<img src="./Media/readme/section-04-catalog.svg" alt="04 Skill Catalog" width="100%">

<p align="center">
  <img src="./Media/tracks/track-core-navigator.svg" alt="Interactive Skill Navigation Map" width="100%">
</p>

> **Browse visually:** [🧭 All Skills Hub (`skills/README.md`)](./skills/README.md) · [📚 Reference Library (`docs/README.md`)](./docs/README.md) · [🗂️ 2024–2026 Research Index](./docs/09_COMPLETE_2024_2026_RESEARCH_INDEX.md) · [📖 Glossary](./GLOSSARY.md)

### 1. [Core Workflows, Safety & Animated Docs (`skills/core/`) →](./skills/core/README.md)
| Skill | Purpose |
|---|---|
| **[`ask-av`](./skills/core/ask-av/SKILL.md)** | Router skill — picks the right autonomous driving skill, architecture tier, and reference doc for any prompt. |
| **[`av-architecture-review`](./skills/core/av-architecture-review/SKILL.md)** | 7-point audit against safety invariants, edge RAM/thermal budgets, camera geometry, and commercial vs. non-commercial licenses. |
| **[`av-safety-gate`](./skills/core/av-safety-gate/SKILL.md)** | Enforces the mandatory **4-Gate Pre-Road Validation Protocol**, closed-loop testing, and ISO 11270 safety boundaries. |
| **[`av-svg-docs`](./skills/core/av-svg-docs/SKILL.md)** | Permanent AutoE2E-style zero-JS animated GitHub SVG design system, 5 gotcha guards, and headless Chrome visual QA workflow. |

### 2. [Hardware & Openpilot (`skills/hardware-and-openpilot/`) →](./skills/hardware-and-openpilot/README.md)
| Skill | Purpose |
|---|---|
| **[`comma4-openpilot-baseline`](./skills/hardware-and-openpilot/comma4-openpilot-baseline/SKILL.md)** | Edge windshield compute, openpilot 0.9.8–0.11.2 (`tinygrad`, ISP offload, 880M models), MADS lateral-only control, `mapd`, `Desire`, panda ISO 11270, and forks. |
| **[`jetson-orin-nx-deployment`](./skills/hardware-and-openpilot/jetson-orin-nx-deployment/SKILL.md)** | Jetson Orin NX 16GB (157 TOPS, 102.4 GB/s) vs. Orin Nano 8GB vs. Chestnut eGPU, JetLink USB 3, 40 W vs. 25 W cabin thermal derating, automotive power, and Dual-Loop RAM budgets. |

### 3. [Frontier Models, Universities & Industry (`skills/models-and-research/`) →](./skills/models-and-research/README.md)
| Skill | Purpose |
|---|---|
| **[`frontier-ad-models`](./skills/models-and-research/frontier-ad-models/SKILL.md)** | Deep evaluation of `Qwen-Drive-1.0`, `Autoware AutoE2E`, `NVIDIA Alpamayo 1.5 / 2`, `SparseWAM`, `BADAS-3.0`, `SpanVLA`, `ReCogDrive`, and `Hydra-MDP` — camera counts, VRAM, licensing, and the closed-loop reality gap. |
| **[`university-av-stacks`](./skills/models-and-research/university-av-stacks/SKILL.md)** | Integrating **TUM** (`Frenetix`, `CommonRoad`, `EthicalTrajectoryPlanning`, `FM-AD-Survey`), **PoliMi AIRLab** (`ActThinkAbstain`, `BTGenBot-2`, `multimodal-BT`, `ROAMFREE`), **KIT-MRT** (`KITScenes`, `SDTagNet`), and **OpenDriveLab**. |
| **[`industry-av-patterns`](./skills/models-and-research/industry-av-patterns/SKILL.md)** | Production blueprints from Tesla, Waymo, Baidu Apollo, Wayve, XPeng, Zhuoyu/DJI, BYD, Mobileye, Huawei, Li Auto, and Motional — distilled into 6 transferable engineering principles. |

### 4. [Training, Data & Simulation (`skills/training-and-data/`) →](./skills/training-and-data/README.md)
| Skill | Purpose |
|---|---|
| **[`comma4-training-pipeline`](./skills/training-and-data/comma4-training-pipeline/SKILL.md)** | End-to-end training from vehicle logs: `openpilot.distill` → `openpilot-local-finetune` → `SpanVLA` NR-RFT intervention mining → offline teacher distillation (`Qwen-Drive-1.0` / `Hydra-MDP`). |
| **[`av-datasets-and-sim`](./skills/training-and-data/av-datasets-and-sim/SKILL.md)** | Cross-domain dataset & Hugging Face catalog (`commaVQ`, `KITScenes`, `PhysicalAI-AV`, `nuPlan`, `NAVSIM`, `WOD-E2E`, `WayveScenes101`, `Argoverse 2`, `INDUS-AD`) + closed-loop sim (`CARLA`, `CommonRoad`, `AlpaSim`). |

### 5. [Autonomous Racing (`skills/racing/`) →](./skills/racing/README.md)
| Skill | Purpose |
|---|---|
| **[`autonomous-racing-perception`](./skills/racing/autonomous-racing-perception/SKILL.md)** | High-speed (200–300+ km/h) & scaled (RoboRacer/F1TENTH, FSD, A2RL Drone) camera perception: TUM `SPARK` keypoints+PnP, UNIMORE 4.5 ms 7-cam `tkDNN`, `RoRaTrack`, event cameras, and track failure modes. |
| **[`offline-racing-rl-and-sim`](./skills/racing/offline-racing-rl-and-sim/SKILL.md)** | Offline RL/IL (`AssettoCorsaGym`, IQL vs. CBP-n, `End2Race`, `RLPP`), Sony AI asymmetric vision-only RL, TRI drift control, `Cosmos 3 Nano` / `DiffDreamer` world models, `AutoMoT`/`FlashDrive`, and racing datasets (`A2RL Vmax`, `BETTY`, `RoRaTrack`, `RACECAR`, `FSOCO`). |

### 6. [Off-Road & Field Autonomy (`skills/offroad/`) →](./skills/offroad/README.md)
| Skill | Purpose |
|---|---|
| **[`offroad-perception-and-traversability`](./skills/offroad/offroad-perception-and-traversability/SKILL.md)** | Degraded-environment sensing (76–81 GHz 4D imaging radar, thermal IR, Ouster REV8, monocular depth limits), foundation/VLM-hybrid traversability (`DINOv3`, `SigLIP2`, `SAM3`, `Velociraptor`, `PIVOT`, `VAMOS`, `MAT`, `GaussianFormer3D`), ICRA 2025/2026 GOOSE 2D/3D (`PTv3+PPT`), and off-road datasets (`ORAD-3D`, `STONE`, `GOOSE-Ex`, `GOOSELoc`, `FoMo`, `LiDARDustX`, `DigiForests`, `GrandTour`). |
| **[`offroad-control-commercial-and-competitions`](./skills/offroad/offroad-control-commercial-and-competitions/SKILL.md)** | Production ROS 2 Jazzy off-road stack (`elevation_mapping_cupy` v2.2.0, `KISS-ICP`, `Nav2 MPPI`), `CVaR-MPPI` with GP residuals, Bekker pressure-sinkage monitor, `Project Chrono 10.0` / `Verti-Bench`, BARN/DARPA RACER/FRE/ELROB/IGVC strategies, and commercial retrofit playbooks. |

### 7. [Full-Stack E2E Architecture, Middleware & Data Flywheel (`skills/full-stack-architecture/`) →](./skills/full-stack-architecture/README.md)
| Skill | Purpose |
|---|---|
| **[`e2e-stack-blueprint`](./skills/full-stack-architecture/e2e-stack-blueprint/SKILL.md)** | Complete 8-layer open-source E2E stack design: **Autoware 2.0 Generator–Selector**, Apollo 11.0, openpilot, CARMA3, ROS 2 Jazzy/Lyrical, >4 GB/s zero-copy IPC (`iceoryx2`, `Zenoh`, `dora-rs`, `eCAL`), `GLIM`/`acados`/`ad-rss-lib`/`Lanelet2`, edge runtimes (`TensorRT`, `ONNX Runtime`), DBW CAN, and the **3-Layer Commercial License Audit**. |
| **[`sim-and-data-flywheel`](./skills/full-stack-architecture/sim-and-data-flywheel/SKILL.md)** | Physics + 3DGS + traffic simulators (`CARLA 0.10.0 UE5`, `tier4/AWSIM`, `Isaac Sim/Lab`, `Gazebo Harmonic/Jetty`, `AlpaSim+NuRec`, `Cosmos 3`, `HUGSIM`, `MetaDrive`, `SUMO`, `esmini`, `Bench2Drive`, `NAVSIM v2`/`SimScale`), retired-sim guardrails, and the offline data flywheel (`MCAP`, `Lichtblick`, `Rerun v0.44`, `CVAT`, `Potato`, `Label Studio`, `FiftyOne`). |

---

<img src="./Media/readme/section-05-quickstart.svg" alt="05 30-Second Setup" width="100%">

<details open>
  <summary><strong>Google Antigravity</strong></summary>

```bash
git clone https://github.com/Yousif-GO/autonomous-skills.git ~/.gemini/config/skills/autonomous-skills/repo
bash ~/.gemini/config/skills/autonomous-skills/repo/scripts/install-antigravity.sh
```

Update anytime with `git -C ~/.gemini/config/skills/autonomous-skills/repo pull`.
</details>

<details>
  <summary><strong>Claude Code</strong></summary>

```bash
claude plugin marketplace add Yousif-GO/autonomous-skills
claude plugin install autonomous-skills@yousif-go
```
</details>

<details>
  <summary><strong>Gemini CLI / Codex / Cursor (<code>npx skills</code>)</strong></summary>

```bash
# Gemini CLI
gemini skills install https://github.com/Yousif-GO/autonomous-skills.git --path skills/core
gemini skills install https://github.com/Yousif-GO/autonomous-skills.git --path skills/hardware-and-openpilot
gemini skills install https://github.com/Yousif-GO/autonomous-skills.git --path skills/models-and-research
gemini skills install https://github.com/Yousif-GO/autonomous-skills.git --path skills/training-and-data
gemini skills install https://github.com/Yousif-GO/autonomous-skills.git --path skills/racing
gemini skills install https://github.com/Yousif-GO/autonomous-skills.git --path skills/offroad
gemini skills install https://github.com/Yousif-GO/autonomous-skills.git --path skills/full-stack-architecture

# Any agent via skills.sh
npx skills@latest add Yousif-GO/autonomous-skills
```
</details>

### Reference Manuals (`docs/`) & Developer Scripts
- [`00_MASTER_GUIDELINES.md`](./docs/00_MASTER_GUIDELINES.md) · [`01_HARDWARE_AND_OPENPILOT_BASELINE.md`](./docs/01_HARDWARE_AND_OPENPILOT_BASELINE.md) · [`02_FRONTIER_MODELS_AND_BENCHMARKS.md`](./docs/02_FRONTIER_MODELS_AND_BENCHMARKS.md) · [`03_UNIVERSITIES_AND_RESEARCH_STACKS.md`](./docs/03_UNIVERSITIES_AND_RESEARCH_STACKS.md) · [`04_INDUSTRY_ARCHITECTURES.md`](./docs/04_INDUSTRY_ARCHITECTURES.md)
- [`05_DESIGN_AND_TRAINING_PIPELINE.md`](./docs/05_DESIGN_AND_TRAINING_PIPELINE.md) · [`06_DATASETS_AND_HF_CATALOG.md`](./docs/06_DATASETS_AND_HF_CATALOG.md) · [`07_AUTONOMOUS_RACING_RESEARCH.md`](./docs/07_AUTONOMOUS_RACING_RESEARCH.md) · [`08_OFFROAD_AUTONOMOUS_SYSTEMS.md`](./docs/08_OFFROAD_AUTONOMOUS_SYSTEMS.md) · **[`09_COMPLETE_2024_2026_RESEARCH_INDEX.md`](./docs/09_COMPLETE_2024_2026_RESEARCH_INDEX.md)** · **[`10_E2E_FULL_STACK_BLUEPRINT.md`](./docs/10_E2E_FULL_STACK_BLUEPRINT.md)**

```bash
npm run check   # validate all 17 skills & .claude-plugin/plugin.json
npm run svgs    # regenerate & XML-validate all 24 animated GitHub SVGs
npm run list    # list all installed skills and file paths
```

<p align="center">
  <img src="./Media/readme/footer.svg" alt="Yousif-GO/autonomous-skills — MIT License" width="100%">
</p>
