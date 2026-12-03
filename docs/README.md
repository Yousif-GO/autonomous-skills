# Reference Manuals Library (`docs/`)

<p align="center">
  <img src="../Media/tracks/track-core-navigator.svg" alt="Autonomous Skills Navigation Map" width="100%">
</p>

> **Navigation:** [🏠 Repo Home](../README.md) · [🧭 Interactive Skills Map](../skills/README.md) · [📖 Domain Glossary](../GLOSSARY.md)

Every technical claim, hardware constraint, latency measurement, dataset license, and safety gate across all 20 skills is backed by these **12 verified 1985–2026 reference manuals**.

---

## Guided Learning Paths

| If you want to... | Read in this order |
|---|---|
| **Start safely with Comma Four + Jetson Orin NX** | [`00_MASTER_GUIDELINES.md`](./00_MASTER_GUIDELINES.md) → [`01_HARDWARE_AND_OPENPILOT_BASELINE.md`](./01_HARDWARE_AND_OPENPILOT_BASELINE.md) → [`05_DESIGN_AND_TRAINING_PIPELINE.md`](./05_DESIGN_AND_TRAINING_PIPELINE.md) |
| **Compare 2026 Frontier Models, Universities & Industry** | [`02_FRONTIER_MODELS_AND_BENCHMARKS.md`](./02_FRONTIER_MODELS_AND_BENCHMARKS.md) → [`03_UNIVERSITIES_AND_RESEARCH_STACKS.md`](./03_UNIVERSITIES_AND_RESEARCH_STACKS.md) → [`04_INDUSTRY_ARCHITECTURES.md`](./04_INDUSTRY_ARCHITECTURES.md) |
| **Build a High-Speed Racing Stack (IAC / A2RL / F1TENTH / FSD)** | [`07_AUTONOMOUS_RACING_RESEARCH.md`](./07_AUTONOMOUS_RACING_RESEARCH.md) → [`02_FRONTIER_MODELS_AND_BENCHMARKS.md`](./02_FRONTIER_MODELS_AND_BENCHMARKS.md) |
| **Build a Degraded-Environment Off-Road Stack** | [`08_OFFROAD_AUTONOMOUS_SYSTEMS.md`](./08_OFFROAD_AUTONOMOUS_SYSTEMS.md) → [`03_UNIVERSITIES_AND_RESEARCH_STACKS.md`](./03_UNIVERSITIES_AND_RESEARCH_STACKS.md) |
| **Select Datasets & Licensing Boundaries** | [`06_DATASETS_AND_HF_CATALOG.md`](./06_DATASETS_AND_HF_CATALOG.md) → [`09_COMPLETE_2024_2026_RESEARCH_INDEX.md`](./09_COMPLETE_2024_2026_RESEARCH_INDEX.md) |
| **Master AV Math, V-Model Safety Cases & Crash Post-Mortems** | [`11_AV_ENGINEERING_MASTERY_AND_POSTMORTEMS.md`](./11_AV_ENGINEERING_MASTERY_AND_POSTMORTEMS.md) → [`10_E2E_FULL_STACK_BLUEPRINT.md`](./10_E2E_FULL_STACK_BLUEPRINT.md) |

---

## Full Manual Index

| # | Manual | Core Topics & Embedded Visuals |
|---|---|---|
| `00` | **[Master Guidelines](./00_MASTER_GUIDELINES.md)** | 7 non-negotiable safety invariants, licensing table, architecture selector, 4-gate safety flow |
| `01` | **[Hardware & Openpilot Baseline](./01_HARDWARE_AND_OPENPILOT_BASELINE.md)** | Comma four, Orin NX 16GB vs. Nano 8GB vs. Chestnut eGPU, thermal derating, MADS, `mapd`, `Desire` |
| `02` | **[Frontier Models & Benchmarks](./02_FRONTIER_MODELS_AND_BENCHMARKS.md)** | Qwen-Drive-1.0, AutoE2E, Alpamayo 1.5/2-Edge, SparseWAM, BADAS-3.0, SpanVLA, closed-loop gap |
| `03` | **[Universities & Research Stacks](./03_UNIVERSITIES_AND_RESEARCH_STACKS.md)** | TUM Frenetix/CommonRoad, PoliMi ActThinkAbstain/BTGenBot-2, KIT-MRT KITScenes, OpenDriveLab |
| `04` | **[Industry Architectures](./04_INDUSTRY_ARCHITECTURES.md)** | Tesla, Waymo, Baidu Apollo, Wayve, XPeng, Zhuoyu/DJI, BYD, Mobileye, Huawei, Li Auto + 6 lessons |
| `05` | **[Design & Training Pipeline](./05_DESIGN_AND_TRAINING_PIPELINE.md)** | Setup 1/2/3 dual-loop blueprints, `openpilot.distill`, NR-RFT, teacher distillation, 4-gate validation |
| `06` | **[Datasets & Hugging Face Catalog](./06_DATASETS_AND_HF_CATALOG.md)** | 13+ datasets & HF models, sizes, commercial vs. NC licenses, disk-safe selective download commands |
| `07` | **[Autonomous Racing Research](./07_AUTONOMOUS_RACING_RESEARCH.md)** | IAC/A2RL/F1TENTH/FSD/Drone, TUM SPARK, UNIMORE tkDNN, Sony AI vision RL, TRI drift, Cosmos 3 Nano |
| `08` | **[Off-Road Autonomous Systems](./08_OFFROAD_AUTONOMOUS_SYSTEMS.md)** | 4D imaging radar, DINOv3/GOOSE 2D/3D, PIVOT/VAMOS/MAT, CVaR-MPPI, Bekker, BARN/RACER, commercial retrofits |
| `09` | **[Complete 2024–2026 Research Index](./09_COMPLETE_2024_2026_RESEARCH_INDEX.md)** | All **127 GitHub repos**, **81 canonical & 2024–2026 arXiv PDFs**, and **33 Hugging Face models/datasets** across every domain |
| `10` | **[Open-Source 8-Layer E2E Full-Stack Blueprint](./10_E2E_FULL_STACK_BLUEPRINT.md)** | Autoware 2.0, Apollo 11.0, CARMA3, Zenoh/`iceoryx2`/`dora-rs`, `GLIM`/`acados`/`ad-rss-lib`, CARLA UE5/AlpaSim+NuRec, `MCAP`/`Lichtblick`/`Rerun`/`FiftyOne`, 3 recipes & 3-layer license audit |
| `11` | **[AV Engineering Mastery Blueprint & Failure Post-Mortems](./11_AV_ENGINEERING_MASTERY_AND_POSTMORTEMS.md)** | 40-year history (1985–2026), V-Model & ISO 26262/SOTIF/ISO 34503/UL 4600/RSS, full `Input→Process→Output` math/algo/model mastery matrix, Uber/Cruise/Tesla post-mortems & 10 non-negotiable invariants |
