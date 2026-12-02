# Autonomous Skills (`Yousif-GO/autonomous-skills`)

Modular, safety-first **autonomous driving engineering skills** for **Google Antigravity** and **Claude Code** (plus Gemini CLI, Codex, and Cursor) — grounded in real 2026 edge hardware (**comma four** + **NVIDIA Jetson Orin NX 16GB**), openpilot/MADS, frontier VLAs/WAMs, European university robotics stacks, and production industry architectures.

> **Design Philosophy (inspired by `mattpocock/skills`):** Small, composable, progressive-disclosure skills backed by verified hardware specs, paper citations, licensing boundaries, and a mandatory 4-gate pre-road safety protocol — real autonomous systems engineering, not vibe coding.

---

## Installation (30-Second Setup)

### Google Antigravity

Clone into your global Antigravity skills directory and run the installer (creates the top-level router `SKILL.md` pointing to `./repo/skills/`):

```bash
git clone https://github.com/Yousif-GO/autonomous-skills.git ~/.gemini/config/skills/autonomous-skills/repo
bash ~/.gemini/config/skills/autonomous-skills/repo/scripts/install-antigravity.sh
```

To update later:

```bash
git -C ~/.gemini/config/skills/autonomous-skills/repo pull
```

### Claude Code

Add as a plugin marketplace or install directly from GitHub:

```bash
claude plugin marketplace add Yousif-GO/autonomous-skills
claude plugin install autonomous-skills@yousif-go
```

Or copy/symlink `./skills/*` into `~/.claude/skills/` or your project's `.claude/skills/`.

### Gemini CLI / Codex / Other Agents (`npx skills`)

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

---

## Skill Catalog

### Core Workflows (`skills/core/`)
| Skill | Purpose |
|---|---|
| **[`ask-av`](./skills/core/ask-av/SKILL.md)** | Router skill — picks the right autonomous driving skill, architecture tier, and reference doc for your task. |
| **[`av-architecture-review`](./skills/core/av-architecture-review/SKILL.md)** | Audits any proposed AD stack against the 7 safety invariants, Jetson Orin NX 16GB RAM/thermal budgets, camera constraints, and licensing. |
| **[`av-safety-gate`](./skills/core/av-safety-gate/SKILL.md)** | Enforces the mandatory **4-Gate Pre-Road Validation Protocol** (Offline Shadow Replay → Closed-Loop Sim → On-Car Shadow Telemetry → `< 1 s` Hardware Fail-Safe Drill) and ISO 11270 panda checks. |

### Hardware & Openpilot (`skills/hardware-and-openpilot/`)
| Skill | Purpose |
|---|---|
| **[`comma4-openpilot-baseline`](./skills/hardware-and-openpilot/comma4-openpilot-baseline/SKILL.md)** | Comma four specs, openpilot 0.9.8–0.11.2 (`tinygrad`, ISP offload, 880M models), MADS lateral-only control, `mapd`, `Desire` vector, panda safety, and fork selection (`sunnypilot`, `FrogPilot`, `zoompilot`, `StarPilot`). |
| **[`jetson-orin-nx-deployment`](./skills/hardware-and-openpilot/jetson-orin-nx-deployment/SKILL.md)** | Jetson Orin NX 16GB (157 TOPS, 102.4 GB/s) vs. Orin Nano 8GB vs. Chestnut eGPU, JetLink USB 3 setup, 40 W vs. 25 W cabin thermal derating, isolated automotive DC-DC power, and Dual-Loop RAM partitioning. |

### Frontier Models, Universities & Industry (`skills/models-and-research/`)
| Skill | Purpose |
|---|---|
| **[`frontier-ad-models`](./skills/models-and-research/frontier-ad-models/SKILL.md)** | Deep evaluation of `Qwen-Drive-1.0`, `Autoware AutoE2E`, `NVIDIA Alpamayo 1.5 / 2-Edge`, `SparseWAM`, `BADAS-3.0`, `SpanVLA`, `ReCogDrive`, and `Hydra-MDP` — camera counts, VRAM, licensing, and the closed-loop reality gap. |
| **[`university-av-stacks`](./skills/models-and-research/university-av-stacks/SKILL.md)** | Integrating **TUM** (`Frenetix`, `CommonRoad`, `EthicalTrajectoryPlanning`, `FM-AD-Survey`), **PoliMi AIRLab** (`ActThinkAbstain`, `BTGenBot-2`, `multimodal-BT`, `ROAMFREE`), **KIT-MRT** (`KITScenes`, `SDTagNet`), and **OpenDriveLab**. |
| **[`industry-av-patterns`](./skills/models-and-research/industry-av-patterns/SKILL.md)** | Production blueprints from Tesla, Waymo, Baidu Apollo, Wayve, XPeng, Zhuoyu/DJI, BYD, Mobileye, Huawei, Li Auto, and Motional — distilled into 6 transferable lessons for comma four. |

### Training, Data & Simulation (`skills/training-and-data/`)
| Skill | Purpose |
|---|---|
| **[`comma4-training-pipeline`](./skills/training-and-data/comma4-training-pipeline/SKILL.md)** | End-to-end training from `rlog.zst` + HEVC logs: `openpilot.distill` → `klebeer/openpilot-local-finetune` → Motional `SpanVLA` NR-RFT intervention mining → offline teacher distillation (`Qwen-Drive-1.0` / `Hydra-MDP`). |
| **[`av-datasets-and-sim`](./skills/training-and-data/av-datasets-and-sim/SKILL.md)** | Public dataset & Hugging Face catalog (`commaVQ`, `commaSteeringControl`, `KITScenes`, `PhysicalAI-AV`, `nuPlan`, `NAVSIM`, `WOD-E2E`, `WayveScenes101`, `Argoverse 2`, `INDUS-AD`) + closed-loop sim (CARLA, CommonRoad, AlpaSim). |

### Autonomous Racing (`skills/racing/`)
| Skill | Purpose |
|---|---|
| **[`autonomous-racing-perception`](./skills/racing/autonomous-racing-perception/SKILL.md)** | High-speed (200–300+ km/h) & scaled (RoboRacer/F1TENTH, FSD, A2RL Drone) camera perception: TUM `SPARK` keypoints+PnP, UNIMORE 4.5 ms 7-cam `tkDNN` late fusion, `RoRaTrack` missing-camera resilience, event cameras, and track failure modes. |
| **[`offline-racing-rl-and-sim`](./skills/racing/offline-racing-rl-and-sim/SKILL.md)** | Offline RL/IL (`AssettoCorsaGym`, IQL vs. CBP-n, `End2Race`, `RLPP`), Sony AI asymmetric vision-only RL, TRI drift control, `Cosmos 3 Nano` / `DiffDreamer` world models, `AutoMoT`/`FlashDrive` VLA latency reality, and racing datasets (`A2RL Vmax`, `BETTY`, `RoRaTrack`, `RACECAR`, `FSOCO`). |

### Off-Road & Field Autonomy (`skills/offroad/`)
| Skill | Purpose |
|---|---|
| **[`offroad-perception-and-traversability`](./skills/offroad/offroad-perception-and-traversability/SKILL.md)** | Degraded-environment sensing (76–81 GHz 4D imaging radar, thermal IR, Ouster REV8, monocular depth limits), foundation/VLM-hybrid traversability (`DINOv3`, `SigLIP2`, `SAM3`, `Velociraptor`, `PIVOT`, `VAMOS`, `MAT`, `GaussianFormer3D`), ICRA 2025/2026 GOOSE 2D/3D winning levers (`PTv3+PPT`), and off-road datasets (`ORAD-3D`, `STONE`, `GOOSE-Ex`, `GOOSELoc`, `FoMo`, `LiDARDustX`, `DigiForests`, `GrandTour`). |
| **[`offroad-control-commercial-and-competitions`](./skills/offroad/offroad-control-commercial-and-competitions/SKILL.md)** | Production ROS 2 Jazzy off-road stack (`elevation_mapping_cupy` v2.2.0, `KISS-ICP`, `Nav2 MPPI`), `CVaR-MPPI` with GP residuals, Bekker pressure-sinkage runtime monitor, `Project Chrono 10.0` / `Verti-Bench`, live competition playbooks (BARN, DARPA RACER, FRE, ELROB, IGVC), and retrofit-first commercial patterns (ag, mining, construction, forestry, defense). |

---

## Reference Manuals (`docs/`) & Optional Research Pack

Full, self-contained technical documentation lives in [`docs/`](./docs/):
- [`00_MASTER_GUIDELINES.md`](./docs/00_MASTER_GUIDELINES.md)
- [`01_HARDWARE_AND_OPENPILOT_BASELINE.md`](./docs/01_HARDWARE_AND_OPENPILOT_BASELINE.md)
- [`02_FRONTIER_MODELS_AND_BENCHMARKS.md`](./docs/02_FRONTIER_MODELS_AND_BENCHMARKS.md)
- [`03_UNIVERSITIES_AND_RESEARCH_STACKS.md`](./docs/03_UNIVERSITIES_AND_RESEARCH_STACKS.md)
- [`04_INDUSTRY_ARCHITECTURES.md`](./docs/04_INDUSTRY_ARCHITECTURES.md)
- [`05_DESIGN_AND_TRAINING_PIPELINE.md`](./docs/05_DESIGN_AND_TRAINING_PIPELINE.md)
- [`06_DATASETS_AND_HF_CATALOG.md`](./docs/06_DATASETS_AND_HF_CATALOG.md)
- [`07_AUTONOMOUS_RACING_RESEARCH.md`](./docs/07_AUTONOMOUS_RACING_RESEARCH.md)
- [`08_OFFROAD_AUTONOMOUS_SYSTEMS.md`](./docs/08_OFFROAD_AUTONOMOUS_SYSTEMS.md)

To optionally download all 30+ referenced GitHub repositories (shallow clones), 22 arXiv research paper PDFs, and 9 Hugging Face metadata cards into your local workspace (~2.5 GB total):

```bash
AD_WORKSPACE=/path/to/your/ad-workspace python3 scripts/download_ad_research_pack.py
```

---

## License

MIT License — see [`LICENSE`](./LICENSE). Individual external models and datasets retain their respective licenses (documented in `docs/06_DATASETS_AND_HF_CATALOG.md`).
