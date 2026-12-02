# Hardware & Openpilot Track (`skills/hardware-and-openpilot/`)

<p align="center">
  <img src="../../Media/tracks/track-hardware-usb3.svg" alt="Comma Four + Jetson Orin NX 16GB Single-Cable USB 3 Architecture" width="100%">
</p>

> **Navigation:** [↑ All Skill Tracks](../README.md) · [🏠 Repo Home](../../README.md) · [📚 Hardware Manual](../../docs/01_HARDWARE_AND_OPENPILOT_BASELINE.md)

Master the **real physical hardware boundaries** of building camera-only, lateral-only autonomy on a **comma four** paired with an **NVIDIA Jetson Orin NX 16GB**.

---

## Skills in This Track

| Skill | Focus | Key Engineering Takeaways |
|---|---|---|
| **[`comma4-openpilot-baseline`](./comma4-openpilot-baseline/SKILL.md)** | Standalone comma four, MADS, `mapd`, `Desire`, panda safety | SD845 MAX (~29.9 GB/s), dual OX03C10 wide+narrow HDR cameras, openpilot 0.9.8–0.11.2, unmodified `opendbc/safety/` ISO 11270. |
| **[`jetson-orin-nx-deployment`](./jetson-orin-nx-deployment/SKILL.md)** | Orin NX 16GB (157 TOPS), JetLink USB 3, cooling, power | Orin Nano = 8 GB max (no HW encoder); Orin NX 40 W fanless derates to **35 °C** → use active cooling (J4012) or 25 W + isolated DC-DC. |

<p align="center">
  <img src="../../Media/charts/compare-hardware-compute.svg" alt="Edge Compute Comparison" width="100%">
</p>
