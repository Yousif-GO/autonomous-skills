# Autonomous Racing Track (`skills/racing/`)

<p align="center">
  <img src="../../Media/tracks/track-racing-apex.svg" alt="Autonomous Racing Track: 250-300+ km/h Wheel-to-Wheel Apex Overtake & 45 Hz Perception" width="100%">
</p>

> **Navigation:** [↑ All Skill Tracks](../README.md) · [🏠 Repo Home](../../README.md) · [📚 Racing Research Manual](../../docs/07_AUTONOMOUS_RACING_RESEARCH.md)

Step into the **250–300+ km/h** motorsport regime across **IAC AV-24**, **A2RL EAV-24/25**, **RoboRacer (F1TENTH)**, **Formula Student Driverless (FSD)**, and **A2RL Drone Racing** — where every 100 ms of latency equals **5.5–7.0 m of blind travel** and zero-shot urban detectors collapse.

---

## Skills in This Track

| Skill | Focus | Signature Breakthroughs |
|---|---|---|
| **[`autonomous-racing-perception`](./autonomous-racing-perception/SKILL.md)** | Full-scale & scaled high-speed camera perception, fusion & track failure modes | **TUM SPARK** (45 Hz unrectified YOLO keypoints + EPnP/SQPnP), **UNIMORE 7-cam `tkDNN`** (4.5 ms batched + Frenet tracker), **`RoRaTrack`** missing-camera resilience, FSD ZED2 **+3°–4° tilt**, event cameras & OpenVINS drone PnP. |
| **[`offline-racing-rl-and-sim`](./offline-racing-rl-and-sim/SKILL.md)** | Offline RL/IL, asymmetric vision RL, drift control, world models & racing datasets | **Sony AI** asymmetric recurrent actor-critic (vision-only GT Sophy), **TRI** 63° sideslip drift RL & ice MPC, **NVIDIA Cosmos 3 Nano** / `DiffDreamer`, `AutoMoT`/`FlashDrive` latency physics, `A2RL Vmax`, `BETTY`, `AssettoCorsaGym` (watch the 49.1% Barcelona skew!). |

<p align="center">
  <img src="../../Media/charts/chart-vla-latency-blind-distance.svg" alt="VLA & Perception Latency vs Blind Forward Travel at 250 km/h" width="100%">
</p>
