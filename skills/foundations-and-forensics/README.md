# Track 8 — Foundations, Mathematics, Safety Standards & Failure Forensics

<p align="center">
  <img src="../../Media/tracks/track-40yr-evolution-and-vmodel.svg" alt="40-Year AV Architectural Evolution and Interlocking Safety Stack" width="100%">
</p>

> **Navigation:** [← All Skill Tracks](../README.md) · [🏠 Repo Home](../../README.md) · [📚 Mastery Blueprint Manual](../../docs/11_AV_ENGINEERING_MASTERY_AND_POSTMORTEMS.md)

This track distills **four decades of autonomous vehicle engineering (1985–2026)** into three high-leverage reference skills: canonical mathematics & algorithms (`Input → Process → Output → Example → Production Usage`), V-Model + interlocking safety standards (`ISO 26262`, `ISO 21448 SOTIF`, `ISO 34503 ODD`, `ANSI/UL 4600`, `Mobileye RSS`), and forensic real-world crash post-mortems codified into **10 Non-Negotiable Engineering Invariants**.

---

## Skills in This Track

| Skill | Focus | Read When... |
|---|---|---|
| **[`av-math-and-algorithms`](./av-math-and-algorithms/SKILL.md)** | Micro Lie theory (`SO(3)/SE(3)`), ESKF/IESKF, GTSAM/Ceres/OSQP/`acados`, SGM/`ORB-SLAM3`/`Patchwork++`/`FAST-LIO2`, `CenterPoint`/`BEVFormer`/`BEVFusion`/`MapTR`/`ByteTrack`, `VectorNet`/`QCNet`, Hybrid A\*/Frenet/EM Planner/CILQR/Stanley, `UniAD`/`DiffusionDrive`/`OmniRe`/`RAF-VLA`, DAgger/MaxEnt IRL/DPO/GRPO | Selecting, implementing, or debugging any mathematical estimator, perception head, planner, controller, world model, or post-training RL loop. |
| **[`av-safety-standards-and-vmodel`](./av-safety-standards-and-vmodel/SKILL.md)** | 40-year architectural evolution (1985–2026), sensor time-sync (PTP/AVB), Autoware vs. Apollo vs. openpilot IPC/safety boundaries, MIL→SIL→PIL→HIL→VIL + Shadow Data Engine, and interlocking `ISO 26262` / `ISO 21448` / `ISO 34503` / `UL 4600` / `RSS` | Structuring an automotive safety case, defining an ODD, planning V-Model verification, or unifying FuSa and SOTIF artifacts. |
| **[`av-failure-postmortems-and-invariants`](./av-failure-postmortems-and-invariants/SKILL.md)** | Forensic crash analyses (Uber ATG 2018, Cruise SF 2023, Tesla Autopilot 2016/2018), 5 methodological anti-patterns (`AD-MLP`, causal confusion, L2 mode averaging, VLA mismatch, ABI rot), and the **10 Non-Negotiable Engineering Invariants** | Auditing any AV pipeline, debugging a failure mode, designing MRC/fallback logic, or gating a model before road tests. |
