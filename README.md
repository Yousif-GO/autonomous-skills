# Autonomous Skills — Full-Spectrum Autonomous Vehicle Engineering

<p align="center">
  <img src="./Media/readme/hero.svg" alt="Autonomous Skills: Street & Edge ADAS, Autonomous Racing, and Off-Road Field Autonomy for Google Antigravity and Claude Code" width="100%">
</p>

<p align="center">
  <b>Modular, safety-first autonomous vehicle engineering skills for Google Antigravity, Claude Code, Gemini CLI, Codex &amp; ROS 2.</b>
</p>

<p align="center">
  <a href="https://github.com/Yousif-GO/autonomous-skills/stargazers"><img src="https://img.shields.io/github/stars/Yousif-GO/autonomous-skills?style=for-the-badge&logo=github&color=a24bf5&labelColor=140f2a" alt="GitHub stars"></a>
  <a href="./.claude-plugin/plugin.json"><img src="https://img.shields.io/badge/Skills-15_Modular-5ee0d6?style=for-the-badge&labelColor=0a2027" alt="15 Modular Skills"></a>
  <a href="./docs/00_MASTER_GUIDELINES.md"><img src="https://img.shields.io/badge/Safety-ISO_11270_%7C_4_Gates-34d399?style=for-the-badge&labelColor=08241d" alt="ISO 11270 4-Gate Safety"></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-60a5fa?style=for-the-badge&labelColor=0e1b33" alt="MIT License"></a>
</p>

<br>

<p align="center">
  <img src="./Media/readme/pillars.svg" alt="Three Autonomy Domains: Street & Edge ADAS, Autonomous Racing, and Off-Road Field Robotics" width="100%">
</p>

> **Design Philosophy (inspired by [`mattpocock/skills`](https://github.com/mattpocock/skills) &amp; [`autowarefoundation/auto_e2e`](https://github.com/autowarefoundation/auto_e2e)):** Small, composable, progressive-disclosure agent skills backed by verified 2026 hardware limits, closed-loop benchmarks, academic/industry playbooks, and mandatory safety invariants — real autonomous systems engineering, not vibe coding.

<p align="center">
  <img src="./Media/readme/stats.svg" alt="14 modular skills, 9 verified manuals, 3 autonomy domains, 4 ISO 11270 safety gates" width="100%">
</p>

<img src="./Media/readme/section-01-architecture.svg" alt="01 Dual-Loop Architecture" width="100%">

<p align="center">
  <img src="./Media/charts/arch-dual-loop-comma4.svg" alt="Comma Four + Jetson Orin NX 16GB Dual-Loop Architecture: Slow Gated VLM (0.5-1 Hz), Fast Reactive Loop + TUM Frenetix CPU Shield (10-50 Hz), and Unmodified Red Panda ISO 11270 Safety (100 Hz)" width="100%">
</p>

Every architecture across street ADAS, racing, and off-road autonomy obeys the same physical separation: **decouple slow semantic reasoning from high-frequency lateral control**, wrap neural proposals in a **deterministic kinematic or terramechanics safety shield** (`TUM Frenetix`, Bekker pressure-sinkage monitor, or `CBFs`), and keep **unmodified hardware safety limits** (`opendbc/safety/` Red Panda ISO 11270 + MADS lateral-only + `< 1.0 s` fail-safe) closest to the actuators.

<img src="./Media/readme/section-02-benchmarks.svg" alt="02 Benchmarks & Reality Gaps" width="100%">

<p align="center">
  <img src="./Media/charts/compare-hardware-compute.svg" alt="Edge Compute Comparison: Jetson Orin NX 16GB vs Chestnut eGPU vs Jetson Orin Nano Super vs Comma Four" width="100%">
</p>

<p align="center">
  <img src="./Media/charts/chart-vla-latency-blind-distance.svg" alt="Inference Latency vs Blind Forward Travel at 250 km/h across perception and VLA models" width="100%">
</p>

<p align="center">
  <img src="./Media/charts/chart-goose-2d-backbones.svg" alt="ICRA 2026 GOOSE 2D Fine-Grained Outdoor Segmentation Backbones (DINOv3, SigLIP2 vs SwinV2-Giant) and 57.98% Water IoU blind spot" width="100%">
</p>

<details>
  <summary><strong>More Animated Comparisons — Off-Road Traversability (PIVOT, Velociraptor, MAT, Verti-WM, PTv3+PPT)</strong></summary>
  <br>
  <p align="center">
    <img src="./Media/charts/chart-offroad-traversability.svg" alt="PIVOT VLM-Hybrid vs Geometry-Only Traversability Autonomy and 2025-2026 Off-Road Breakthrough KPIs" width="100%">
  </p>
</details>

<img src="./Media/readme/section-03-safety.svg" alt="03 4-Gate Safety Protocol" width="100%">

<p align="center">
  <img src="./Media/charts/flow-4-safety-gates.svg" alt="Mandatory 4-Gate Pre-Road Validation Protocol: Offline Shadow Replay, Closed-Loop Sim, On-Car Shadow Log, and Empty-Lot Hardware Fail-Safe Drill" width="100%">
</p>

<img src="./Media/readme/section-04-catalog.svg" alt="04 Skill Catalog" width="100%">

<p align="center">
  <img src="./Media/tracks/track-core-navigator.svg" alt="Interactive Skill Navigation Map" width="100%">
</p>

> **Browse visually:** [🧭 All Skills Hub (`skills/README.md`)](./skills/README.md) · [📚 Reference Library (`docs/README.md`)](./docs/README.md) · [📖 Glossary](./GLOSSARY.md)

### 1. [Core Workflows, Safety & Animated Docs (`skills/core/`) →](./skills/core/README.md)
| Skill | Purpose |
|---|---|
| **[`ask-av`](./skills/core/ask-av/SKILL.md)** | Router skill — picks the right autonomous driving skill, architecture tier, and reference doc for your task. |
| **[`av-architecture-review`](./skills/core/av-architecture-review/SKILL.md)** | Audits any proposed AD stack against the 7 safety invariants, Jetson Orin NX 16GB RAM/thermal budgets, camera constraints, and licensing. |
| **[`av-safety-gate`](./skills/core/av-safety-gate/SKILL.md)** | Enforces the mandatory **4-Gate Pre-Road Validation Protocol** and ISO 11270 panda checks. |
| **[`av-svg-docs`](./skills/core/av-svg-docs/SKILL.md)** | Permanent AutoE2E-style zero-JS animated GitHub SVG design system, 5 gotcha guards, and headless Chrome visual QA workflow. |

### 2. [Hardware & Openpilot (`skills/hardware-and-openpilot/`) →](./skills/hardware-and-openpilot/README.md)
| Skill | Purpose |
|---|---|
| **[`comma4-openpilot-baseline`](./skills/hardware-and-openpilot/comma4-openpilot-baseline/SKILL.md)** | Comma four specs, openpilot 0.9.8–0.11.2 (`tinygrad`, ISP offload, 880M models), MADS lateral-only control, `mapd`, `Desire` vector, panda safety, and forks (`sunnypilot`, `FrogPilot`, `zoompilot`, `StarPilot`). |
| **[`jetson-orin-nx-deployment`](./skills/hardware-and-openpilot/jetson-orin-nx-deployment/SKILL.md)** | Jetson Orin NX 16GB (157 TOPS, 102.4 GB/s) vs. Orin Nano 8GB vs. Chestnut eGPU, JetLink USB 3 setup, 40 W vs. 25 W thermal derating, isolated automotive DC-DC power, and Dual-Loop RAM partitioning. |

### 3. [Frontier Models, Universities & Industry (`skills/models-and-research/`) →](./skills/models-and-research/README.md)
| Skill | Purpose |
|---|---|
| **[`frontier-ad-models`](./skills/models-and-research/frontier-ad-models/SKILL.md)** | Deep evaluation of `Qwen-Drive-1.0`, `Autoware AutoE2E`, `NVIDIA Alpamayo 1.5 / 2-Edge`, `SparseWAM`, `BADAS-3.0`, `SpanVLA`, `ReCogDrive`, and `Hydra-MDP` — camera counts, VRAM, licensing, and the closed-loop reality gap. |
| **[`university-av-stacks`](./skills/models-and-research/university-av-stacks/SKILL.md)** | Integrating **TUM** (`Frenetix`, `CommonRoad`, `EthicalTrajectoryPlanning`, `FM-AD-Survey`), **PoliMi AIRLab** (`ActThinkAbstain`, `BTGenBot-2`, `multimodal-BT`, `ROAMFREE`), **KIT-MRT** (`KITScenes`, `SDTagNet`), and **OpenDriveLab**. |
| **[`industry-av-patterns`](./skills/models-and-research/industry-av-patterns/SKILL.md)** | Production blueprints from Tesla, Waymo, Baidu Apollo, Wayve, XPeng, Zhuoyu/DJI, BYD, Mobileye, Huawei, Li Auto, and Motional — distilled into 6 transferable lessons for comma four. |

### 4. [Training, Data & Simulation (`skills/training-and-data/`) →](./skills/training-and-data/README.md)
| Skill | Purpose |
|---|---|
| **[`comma4-training-pipeline`](./skills/training-and-data/comma4-training-pipeline/SKILL.md)** | End-to-end training from `rlog.zst` + HEVC logs: `openpilot.distill` → `klebeer/openpilot-local-finetune` → Motional `SpanVLA` NR-RFT intervention mining → offline teacher distillation (`Qwen-Drive-1.0` / `Hydra-MDP`). |
| **[`av-datasets-and-sim`](./skills/training-and-data/av-datasets-and-sim/SKILL.md)** | Public dataset & Hugging Face catalog (`commaVQ`, `commaSteeringControl`, `KITScenes`, `PhysicalAI-AV`, `nuPlan`, `NAVSIM`, `WOD-E2E`, `WayveScenes101`, `Argoverse 2`, `INDUS-AD`) + closed-loop sim (CARLA, CommonRoad, AlpaSim). |

### 5. [Autonomous Racing (`skills/racing/`) →](./skills/racing/README.md)
| Skill | Purpose |
|---|---|
| **[`autonomous-racing-perception`](./skills/racing/autonomous-racing-perception/SKILL.md)** | High-speed (200–300+ km/h) & scaled (RoboRacer/F1TENTH, FSD, A2RL Drone) camera perception: TUM `SPARK` keypoints+PnP, UNIMORE 4.5 ms 7-cam `tkDNN` late fusion, `RoRaTrack` missing-camera resilience, event cameras, and track failure modes. |
| **[`offline-racing-rl-and-sim`](./skills/racing/offline-racing-rl-and-sim/SKILL.md)** | Offline RL/IL (`AssettoCorsaGym`, IQL vs. CBP-n, `End2Race`, `RLPP`), Sony AI asymmetric vision-only RL, TRI drift control, `Cosmos 3 Nano` / `DiffDreamer` world models, `AutoMoT`/`FlashDrive` VLA latency reality, and racing datasets (`A2RL Vmax`, `BETTY`, `RoRaTrack`, `RACECAR`, `FSOCO`). |

### 6. [Off-Road & Field Autonomy (`skills/offroad/`) →](./skills/offroad/README.md)
| Skill | Purpose |
|---|---|
| **[`offroad-perception-and-traversability`](./skills/offroad/offroad-perception-and-traversability/SKILL.md)** | Degraded-environment sensing (76–81 GHz 4D imaging radar, thermal IR, Ouster REV8, monocular depth limits), foundation/VLM-hybrid traversability (`DINOv3`, `SigLIP2`, `SAM3`, `Velociraptor`, `PIVOT`, `VAMOS`, `MAT`, `GaussianFormer3D`), ICRA 2025/2026 GOOSE 2D/3D winning levers (`PTv3+PPT`), and off-road datasets (`ORAD-3D`, `STONE`, `GOOSE-Ex`, `GOOSELoc`, `FoMo`, `LiDARDustX`, `DigiForests`, `GrandTour`). |
| **[`offroad-control-commercial-and-competitions`](./skills/offroad/offroad-control-commercial-and-competitions/SKILL.md)** | Production ROS 2 Jazzy off-road stack (`elevation_mapping_cupy` v2.2.0, `KISS-ICP`, `Nav2 MPPI`), `CVaR-MPPI` with GP residuals, Bekker pressure-sinkage runtime monitor, `Project Chrono 10.0` / `Verti-Bench`, live competition playbooks (BARN, DARPA RACER, FRE, ELROB, IGVC), and retrofit-first commercial patterns (ag, mining, construction, forestry, defense). |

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

# Any agent via skills.sh
npx skills@latest add Yousif-GO/autonomous-skills
```
</details>

### Reference Manuals (`docs/`) & Optional Research Pack
- [`00_MASTER_GUIDELINES.md`](./docs/00_MASTER_GUIDELINES.md) · [`01_HARDWARE_AND_OPENPILOT_BASELINE.md`](./docs/01_HARDWARE_AND_OPENPILOT_BASELINE.md) · [`02_FRONTIER_MODELS_AND_BENCHMARKS.md`](./docs/02_FRONTIER_MODELS_AND_BENCHMARKS.md)
- [`03_UNIVERSITIES_AND_RESEARCH_STACKS.md`](./docs/03_UNIVERSITIES_AND_RESEARCH_STACKS.md) · [`04_INDUSTRY_ARCHITECTURES.md`](./docs/04_INDUSTRY_ARCHITECTURES.md) · [`05_DESIGN_AND_TRAINING_PIPELINE.md`](./docs/05_DESIGN_AND_TRAINING_PIPELINE.md)
- [`06_DATASETS_AND_HF_CATALOG.md`](./docs/06_DATASETS_AND_HF_CATALOG.md) · [`07_AUTONOMOUS_RACING_RESEARCH.md`](./docs/07_AUTONOMOUS_RACING_RESEARCH.md) · [`08_OFFROAD_AUTONOMOUS_SYSTEMS.md`](./docs/08_OFFROAD_AUTONOMOUS_SYSTEMS.md)

To optionally download the 30+ referenced GitHub repos (shallow), 22 arXiv PDFs, and 9 Hugging Face cards locally (~2.5 GB), or regenerate all animated SVGs:

```bash
AD_WORKSPACE=/path/to/ad-workspace python3 scripts/download_ad_research_pack.py
python3 scripts/generate_svgs.py   # regenerate & XML-validate all animated SVGs
```

<p align="center">
  <img src="./Media/readme/footer.svg" alt="Yousif-GO/autonomous-skills — MIT License" width="100%">
</p>
