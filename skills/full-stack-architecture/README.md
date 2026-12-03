# Full-Stack E2E Architecture, Middleware & Data Flywheel Track (`skills/full-stack-architecture/`)

<p align="center">
  <img src="../../Media/tracks/track-8layer-fullstack.svg" alt="8-Layer Open-Source End-to-End Autonomous Driving Stack & Offline Data Flywheel" width="100%">
</p>

> **Navigation:** [↑ All Skill Tracks](../README.md) · [🏠 Repo Home](../../README.md) · [📚 Full-Stack Blueprint Manual](../../docs/10_E2E_FULL_STACK_BLUEPRINT.md)

Design and assemble a complete **8-layer open-source autonomous driving system** from scratch or atop **Autoware 2.0**, **Baidu Apollo 11.0**, **comma.ai openpilot**, or **USDOT CARMA3** — covering zero-copy IPC (`iceoryx2`, `Zenoh`, `dora-rs`), SLAM/NMPC/RSS safety (`GLIM`, `acados`, `ad-rss-lib`), 3DGS/UE5 simulation (`CARLA 0.10.0`, `AlpaSim + NuRec`, `AWSIM`, `HUGSIM`), the offline multimodal data flywheel (`MCAP`, `Lichtblick`, `Rerun`, `FiftyOne`), and the **3-Layer Commercial License Audit**.

---

## Skills in This Track

| Skill | Focus | Key Engineering Deliverables |
|---|---|---|
| **[`e2e-stack-blueprint`](./e2e-stack-blueprint/SKILL.md)** | 8-layer architecture, full-stack platforms, zero-copy IPC, SLAM/NMPC/RSS, edge runtimes, DBW & 3-layer license audit | Picks between Autoware 2.0 Generator–Selector, Apollo 11.0, openpilot & CARMA3; solves the >4 GB/s camera IPC bottleneck; prevents GPL/NC weight traps. |
| **[`sim-and-data-flywheel`](./sim-and-data-flywheel/SKILL.md)** | Physics + 3DGS + traffic simulators, retired-sim guardrails, closed-loop benchmarks & multimodal data flywheel | Pairs CARLA UE5, `tier4/AWSIM`, Isaac Sim, `AlpaSim+NuRec`, `Cosmos 3`, `HUGSIM` & `Bench2Drive` with `MCAP`, `Lichtblick`, `Rerun v0.44`, `CVAT`, `Potato` & `FiftyOne`. |

<p align="center">
  <img src="../../Media/charts/chart-middleware-and-licenses.svg" alt="Zero-Copy Middleware Comparison & 3-Layer Commercial License Firewall" width="100%">
</p>
