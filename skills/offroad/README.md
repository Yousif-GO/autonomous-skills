# Off-Road & Field Autonomy Track (`skills/offroad/`)

<p align="center">
  <img src="../../Media/tracks/track-offroad-terrain.svg" alt="Off-Road Degraded-Environment Sensing: 4D Radar Dust Penetration & PIVOT Traversability" width="100%">
</p>

> **Navigation:** [↑ All Skill Tracks](../README.md) · [🏠 Repo Home](../../README.md) · [📚 Off-Road Research Manual](../../docs/08_OFFROAD_AUTONOMOUS_SYSTEMS.md)

Build resilient off-road autonomy for **airborne dust, snow, dense canopies, GPS jamming, compressible vegetation, and deformable soil** — combining **76–81 GHz 4D imaging radar**, **DINOv3/GOOSE** perception, **PIVOT/MAT** traversability, **CVaR-MPPI + Bekker** terramechanics, and **retrofit-first commercial playbooks**.

---

## Skills in This Track

| Skill | Focus | Signature Breakthroughs |
|---|---|---|
| **[`offroad-perception-and-traversability`](./offroad-perception-and-traversability/SKILL.md)** | Degraded-environment sensing, foundation traversability, GOOSE 2D/3D & datasets | 76–81 GHz 4D imaging radar + thermal IR + Ouster REV8; **6 proven GOOSE 2D/3D levers** (`DINOv3`/`SigLIP2`, `PTv3+PPT` 82.0% 3D mIoU); **57.98% Water IoU blind spot**; `PIVOT` (59.6% → **97.0%**), `Velociraptor` (−57%), `MAT` (−75%). |
| **[`offroad-control-commercial-and-competitions`](./offroad-control-commercial-and-competitions/SKILL.md)** | ROS 2 Jazzy mapping/control, terramechanics safety, BARN/RACER & commercialization | `elevation_mapping_cupy` v2.2.0 (**0.59 ms** dilation), **CVaR-MPPI** with GP residual functions, **Bekker pressure-sinkage monitor**, `Project Chrono 10.0` / `Verti-Bench`, **100% classical BARN cold-trial winners**, retrofit economics (Bedrock, Gravis, Pronto, AgXeed, Carbon). |

<p align="center">
  <img src="../../Media/charts/chart-offroad-traversability.svg" alt="PIVOT VLM-Hybrid vs Geometry-Only Traversability Autonomy" width="100%">
</p>
