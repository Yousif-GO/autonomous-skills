#!/usr/bin/env bash
# Installs autonomous-skills into Google Antigravity's global skills directory
# (~/.gemini/config/skills/autonomous-skills/) following the same layout as mattpocock-skills.
set -euo pipefail

DEST_ROOT="${HOME}/.gemini/config/skills/autonomous-skills"
REPO_DIR="${DEST_ROOT}/repo"
SCRIPT_REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

mkdir -p "$DEST_ROOT"
if [ ! -e "$REPO_DIR" ]; then
  ln -s "$SCRIPT_REPO" "$REPO_DIR"
fi

cat > "${DEST_ROOT}/SKILL.md" <<'EOF'
---
name: autonomous-skills
description: >-
  Autonomous driving engineering skills collection (Yousif-GO/autonomous-skills)
  for Antigravity and Claude Code. Use for comma four, Jetson Orin NX 16GB,
  openpilot/MADS, frontier VLAs/WAMs (Qwen-Drive-1.0, AutoE2E, Alpamayo,
  SparseWAM, BADAS-3.0, SpanVLA, Hydra-MDP), university stacks (TUM Frenetix,
  PoliMi ActThinkAbstain, KITScenes), industry patterns, NR-RFT training,
  datasets/simulation, autonomous racing (IAC, A2RL, RoboRacer/F1TENTH, FSD,
  TUM SPARK, UNIMORE tkDNN, Sony AI vision RL, TRI drift, Cosmos 3 Nano,
  A2RL Vmax, BETTY, AssettoCorsaGym), off-road & field autonomy (4D imaging
  radar, thermal IR, DINOv3/SigLIP2/SAM3, PIVOT, VAMOS, MAT, GOOSE 2D/3D
  PTv3+PPT, CVaR-MPPI, Bekker terramechanics, elevation_mapping_cupy, Project
  Chrono, Verti-Bench, DARPA RACER, BARN, mining/ag/construction retrofits),
  8-layer full-stack E2E architecture (Autoware 2.0, Apollo 11.0, Zenoh,
  iceoryx2, dora-rs, GLIM, acados, ad-rss-lib, CARLA UE5, AlpaSim+NuRec,
  MCAP/Lichtblick/Rerun/FiftyOne, 3-layer license audit), 40-year AV mastery
  blueprint (Lie theory SO(3)/SE(3), ESKF/IESKF, GTSAM/Ceres/OSQP, SGM,
  ORB-SLAM3, Patchwork++, FAST-LIO2, CenterPoint/BEVFormer/BEVFusion/MapTR,
  VectorNet/QCNet, Hybrid A*/Frenet/EM Planner/CILQR/Stanley, DiffusionDrive,
  OmniRe, RAF-VLA, DAgger/MaxEnt IRL/DPO/GRPO, ISO 26262/SOTIF/ISO 34503/
  UL 4600/RSS, Uber/Cruise/Tesla forensic post-mortems & 10 invariants),
  animated GitHub SVG documentation (`av-svg-docs`), and mandatory 4-gate
  ISO 11270 safety validation.
---

# Autonomous Skills Collection (`Yousif-GO/autonomous-skills`)

A pullable collection of autonomous vehicle engineering skills from [Yousif-GO/autonomous-skills](https://github.com/Yousif-GO/autonomous-skills), installed in `./repo/`.

## How to Use This Skill

**Always use progressive disclosure:** pick the relevant module below and read its `SKILL.md` (and linked reference doc in `./repo/docs/`) before taking action. When unsure where to start, read [ask-av](./repo/skills/core/ask-av/SKILL.md).

---

## Core Governance & Safety (`./repo/skills/core/`)

- **[ask-av](./repo/skills/core/ask-av/SKILL.md)** — Router to pick the right AV skill, architecture tier, and safety workflow.
- **[av-architecture-review](./repo/skills/core/av-architecture-review/SKILL.md)** — 7-point audit against safety invariants, Orin NX 16GB RAM/thermal budgets, camera geometry, and licenses.
- **[av-safety-gate](./repo/skills/core/av-safety-gate/SKILL.md)** — Mandatory 4-Gate Pre-Road Validation Protocol & ISO 11270 panda checks.
- **[av-svg-docs](./repo/skills/core/av-svg-docs/SKILL.md)** — Permanent AutoE2E-style zero-JS animated GitHub SVG design system, gotcha guards, and Chrome visual QA workflow.

## Hardware & Openpilot (`./repo/skills/hardware-and-openpilot/`)

- **[comma4-openpilot-baseline](./repo/skills/hardware-and-openpilot/comma4-openpilot-baseline/SKILL.md)** — Comma four specs, openpilot 0.9.8–0.11.2, MADS, `mapd`, `Desire`, panda safety, and forks.
- **[jetson-orin-nx-deployment](./repo/skills/hardware-and-openpilot/jetson-orin-nx-deployment/SKILL.md)** — Orin NX 16GB vs. Orin Nano 8GB vs. Chestnut eGPU, JetLink USB 3, 40 W/25 W thermal derating, automotive power, and Dual-Loop RAM budgets.

## Frontier Models, Universities & Industry (`./repo/skills/models-and-research/`)

- **[frontier-ad-models](./repo/skills/models-and-research/frontier-ad-models/SKILL.md)** — Qwen-Drive-1.0, AutoE2E, Alpamayo 1.5/2-Edge, SparseWAM, BADAS-3.0, SpanVLA, ReCogDrive, Hydra-MDP, and the closed-loop reality gap.
- **[university-av-stacks](./repo/skills/models-and-research/university-av-stacks/SKILL.md)** — TUM (Frenetix, CommonRoad), PoliMi AIRLab (ActThinkAbstain, BTGenBot-2, multimodal-BT), KIT-MRT (KITScenes, SDTagNet), OpenDriveLab.
- **[industry-av-patterns](./repo/skills/models-and-research/industry-av-patterns/SKILL.md)** — Tesla, Waymo, Baidu Apollo, Wayve, XPeng, Zhuoyu/DJI, BYD, Mobileye, Huawei, Li Auto + 6 transferable lessons.

## Training, Data & Simulation (`./repo/skills/training-and-data/`)

- **[comma4-training-pipeline](./repo/skills/training-and-data/comma4-training-pipeline/SKILL.md)** — `rlog.zst`/HEVC → `openpilot.distill` → `openpilot-local-finetune` → SpanVLA NR-RFT → offline teacher distillation.
- **[av-datasets-and-sim](./repo/skills/training-and-data/av-datasets-and-sim/SKILL.md)** — Datasets & Hugging Face catalog + CARLA / CommonRoad / AlpaSim closed-loop sim.

## Autonomous Racing (`./repo/skills/racing/`)

- **[autonomous-racing-perception](./repo/skills/racing/autonomous-racing-perception/SKILL.md)** — IAC/A2RL/RoboRacer/FSD/Drone camera perception, TUM `SPARK`, UNIMORE 4.5 ms 7-cam `tkDNN`, `RoRaTrack`, event cameras, and track failure modes.
- **[offline-racing-rl-and-sim](./repo/skills/racing/offline-racing-rl-and-sim/SKILL.md)** — Offline RL/IL (`AssettoCorsaGym`, IQL, `End2Race`, `RLPP`), Sony AI asymmetric vision RL, TRI drift control, `Cosmos 3 Nano`/`DiffDreamer`, `AutoMoT`/`FlashDrive`, and racing datasets (`A2RL Vmax`, `BETTY`, `RoRaTrack`).

## Off-Road & Field Autonomy (`./repo/skills/offroad/`)

- **[offroad-perception-and-traversability](./repo/skills/offroad/offroad-perception-and-traversability/SKILL.md)** — 76–81 GHz 4D imaging radar, thermal IR, `DINOv3`/`SigLIP2`/`SAM3`, `PIVOT`/`VAMOS`/`MAT`, ICRA 2025/2026 GOOSE 2D/3D (`PTv3+PPT`), and off-road datasets (`ORAD-3D`, `STONE`, `GOOSE-Ex`, `GOOSELoc`, `FoMo`, `LiDARDustX`).
- **[offroad-control-commercial-and-competitions](./repo/skills/offroad/offroad-control-commercial-and-competitions/SKILL.md)** — `elevation_mapping_cupy` v2.2.0, `CVaR-MPPI` with GP residuals, Bekker pressure-sinkage monitor, `Project Chrono 10.0` / `Verti-Bench`, BARN/DARPA RACER/FRE/IGVC strategies, and commercial retrofit playbooks.

## Full-Stack E2E Architecture, Middleware & Data Flywheel (`./repo/skills/full-stack-architecture/`)

- **[e2e-stack-blueprint](./repo/skills/full-stack-architecture/e2e-stack-blueprint/SKILL.md)** — 8-layer architecture: Autoware 2.0 Generator–Selector, Apollo 11.0, CARMA3, ROS 2 Jazzy/Lyrical, `Zenoh`/`iceoryx2`/`dora-rs`, `GLIM`/`acados`/`ad-rss-lib`, edge runtimes, DBW CAN & 3-Layer Commercial License Audit.
- **[sim-and-data-flywheel](./repo/skills/full-stack-architecture/sim-and-data-flywheel/SKILL.md)** — CARLA 0.10.0 UE5, `tier4/AWSIM`, Isaac Sim/Lab, `AlpaSim+NuRec`, `Cosmos 3`, `HUGSIM`, retired-sim guardrails, and `MCAP`/`Lichtblick`/`Rerun`/`CVAT`/`Potato`/`FiftyOne` data flywheel.

## Foundations, Mathematics, Safety Standards & Failure Forensics (`./repo/skills/foundations-and-forensics/`)

- **[av-math-and-algorithms](./repo/skills/foundations-and-forensics/av-math-and-algorithms/SKILL.md)** — Complete `Input → Process → Output → Example → Production Usage` matrix across Lie theory (`SO(3)/SE(3)`), ESKF/IESKF, GTSAM/Ceres/OSQP/`acados`/RSS, SGM/`ORB-SLAM3`/`Patchwork++`/`FAST-LIO2`, `CenterPoint`/`BEVFormer`/`FB-OCC`/`BEVFusion`/`MapTR`/`ByteTrack`, `VectorNet`/`QCNet`, Hybrid A\*/Frenet/EM Planner/CILQR/Stanley, `UniAD`/`DiffusionDrive`/`OmniRe`/`RAF-VLA`, and DAgger/MaxEnt IRL/DPO/GRPO/RAD.
- **[av-safety-standards-and-vmodel](./repo/skills/foundations-and-forensics/av-safety-standards-and-vmodel/SKILL.md)** — 40-year evolution (1985–2026), PTP/AVB time sync, Autoware/Apollo/openpilot safety boundaries, V-Model (`MIL → SIL → PIL → HIL → VIL` + Shadow Data Engine), and interlocking `ISO 26262` / `ISO 21448 SOTIF` / `ISO 34503 ODD` / `ANSI/UL 4600` / `RSS`.
- **[av-failure-postmortems-and-invariants](./repo/skills/foundations-and-forensics/av-failure-postmortems-and-invariants/SKILL.md)** — Uber ATG Tempe 2018 (`NTSB/HAR-19/03`), Cruise SF 2023 (`arXiv:2406.05281`), Tesla Autopilot 2016/2018, 5 methodological anti-patterns (`AD-MLP`, causal confusion, L2 mode averaging, VLA mismatch, ABI rot), and the **10 Non-Negotiable Engineering Invariants**.

## Updating

```bash
git -C ~/.gemini/config/skills/autonomous-skills/repo pull
```
EOF

echo "Installed Antigravity router skill at ${DEST_ROOT}/SKILL.md"
