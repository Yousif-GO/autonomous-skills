# Training, Data & Closed-Loop Simulation Track (`skills/training-and-data/`)

<p align="center">
  <img src="../../Media/tracks/track-training-nrrft.svg" alt="Comma Four Training Pipeline: NR-RFT & Teacher Distillation" width="100%">
</p>

> **Navigation:** [↑ All Skill Tracks](../README.md) · [🏠 Repo Home](../../README.md) · [📚 Training Pipeline](../../docs/05_DESIGN_AND_TRAINING_PIPELINE.md) · [🗄️ Datasets Catalog](../../docs/06_DATASETS_AND_HF_CATALOG.md)

Turn your own **comma four `rlog.zst` + HEVC recordings** into resilient lateral policies using **Negative-Recovery Reinforcement Fine-Tuning (NR-RFT)**, **Apache-2.0 teacher distillation**, and **closed-loop simulation**.

---

## Skills in This Track

| Skill | Focus | Core Pipeline |
|---|---|---|
| **[`comma4-training-pipeline`](./comma4-training-pipeline/SKILL.md)** | Local fine-tuning, NR-RFT intervention mining, teacher-student KD | `rlog.zst`/HEVC → `openpilot.distill` → `klebeer/openpilot-local-finetune` (≤70 km/h manual steer) → SpanVLA NR-RFT → `Qwen-Drive-1.0` / `Hydra-MDP` distillation. |
| **[`av-datasets-and-sim`](./av-datasets-and-sim/SKILL.md)** | Open datasets, HF cards, licensing & Gate-2 simulators | `commaVQ`, `commaSteeringControl`, `KITScenes`, `PhysicalAI-AV`, `nuPlan`, `NAVSIM`, `WOD-E2E`, `WayveScenes101`, `Argoverse 2`, `INDUS-AD` + CARLA / CommonRoad / AlpaSim. |
