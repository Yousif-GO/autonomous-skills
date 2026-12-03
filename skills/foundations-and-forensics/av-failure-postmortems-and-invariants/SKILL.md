---
name: av-failure-postmortems-and-invariants
description: >-
  Enforce lessons from real-world AV crash post-mortems (Uber ATG Tempe 2018
  NTSB/HAR-19/03, Cruise San Francisco 2023 pedestrian dragging
  arXiv:2406.05281, Tesla Autopilot 2016/2018 SOTIF foreseeable misuse), five
  methodological anti-patterns (AD-MLP open-loop fallacy, causal confusion,
  pointwise L2 mode averaging, VLA explanation-action mismatch, infrastructure
  fragility), and the 10 Non-Negotiable Engineering Invariants for AV AI agents.
---

# AV Forensic Failure Post-Mortems & 10 Non-Negotiable Invariants

<p align="center">
  <img src="../../../Media/charts/chart-postmortem-invariants.svg" alt="Forensic AV Post-Mortem Failure Chains Mapped to Engineering Invariants" width="100%">
</p>

> **Navigation:** [← Foundations Track README](../README.md) · [↑ All Skill Tracks](../../README.md) · [🏠 Repo Home](../../../README.md)

Real-world fatalities and commercial fleet groundings have stemmed far more from **systems-level anti-patterns** than from missing neural network capacity. Invoke this skill during every design review, debugging session, MRC state-machine spec, and pre-deployment audit so historic mistakes are never repeated.

## Reference Manual
- [`../../../docs/11_AV_ENGINEERING_MASTERY_AND_POSTMORTEMS.md`](../../../docs/11_AV_ENGINEERING_MASTERY_AND_POSTMORTEMS.md) (Section 5)

---

## 1. Real-World Forensic Crash Post-Mortems

### Uber ATG Fatal Pedestrian Crash (Tempe, AZ — Mar 18, 2018; NTSB/HAR-19/03)
- **What Happened:** Detected pedestrian walking a bicycle midblock at night **5.6 s** before impact at 45 mph, yet never classified her as a pedestrian or predicted her crossing path; struck her at 39 mph.
- **Root Anti-Patterns:**
  1. **Class-Flicker Track Reset:** Flickered across *unknown → vehicle → bicycle*, resetting tracking & path-prediction history on each label flip.
  2. **Disabled Independent Braking:** Suppressed emergency braking ($>6.5\text{ m/s}^2$) until 1.3 s before impact, disabled Volvo factory FCW/AEB, and issued no operator alert.
  3. **Human Factors Failure:** Removed the second safety operator without real-time DMS; visually distracted driver reacted only 0.02 s before impact.

### Cruise Robotaxi Pedestrian Dragging (San Francisco — Oct 2, 2023; Exponent / Quinn Emanuel / Koopman `arXiv:2406.05281` / NHTSA / DOJ)
- **What Happened:** Adjacent human-driven Nissan launched a pedestrian into Cruise's lane; Cruise braked, struck her, stopped, then at **$t = +1.83\text{ s}$** triggered an automated **MRC pullover** accelerating to **7.7 mph** and **dragging her 20 feet**.
- **Root Anti-Patterns:**
  1. **Aggressive VRU Assumption:** Tracked pedestrian at $t = -7.9\text{ s}$ and predicted conflict with adjacent Nissan, yet still accelerated alongside the Nissan.
  2. **Unverified Post-Collision Pullover:** Misclassified as side impact; continued moving despite legs visible in left wide camera and wheel-slip obstruction cues.
  3. **Remote Ops & Non-Disclosure:** CRAC got only a 3 s clip, delayed 911 escalation, and Cruise withheld the pullover/dragging from CA DMV, CPUC, and NHTSA → permit suspension, 950-vehicle recall, \$1.5M NHTSA + \$500K DOJ penalties.

### Tesla Autopilot Fatalities (Williston, FL 2016 & Mountain View, CA 2018)
- **Root Anti-Pattern:** **ISO 21448 SOTIF Foreseeable Misuse** — high-reliability L2 automation induces human supervision collapse when branding oversells ODD boundaries and driver monitoring fails to enforce readiness.

---

## 2. Five Methodological & Scaling Anti-Patterns to Reject Immediately
1. **Open-Loop Evaluation Fallacy (`AD-MLP`, `arXiv:2305.10430`):** A blind ego-kinematics-only MLP matches complex E2E models on nuScenes open-loop L2 error (~75% straight driving). Never gate deployment on open-loop L2.
2. **Causal Confusion & Copycat Problem (de Haan 2019):** Feeding expert past motion lets models extrapolate kinematics instead of reacting to signals/VRUs → enforce Past Motion Dropout, drift perturbations (`ChauffeurNet`), and closed-loop RL.
3. **Pointwise L2 Mode Averaging:** Averages "pass left" and "pass right" into obstacles → use multi-modal anchor/query decoders, truncated diffusion (`DiffusionDrive`), or flow-matching (`Alpamayo-R1`).
4. **VLA Explanation–Action Mismatch & Latency:** Text CoT can contradict metric waypoints and blow latency budgets → ablate language-at-train vs. test, train causal alignment rewards, decouple semantic cadence (`DriveVLM-Dual` / `RAF-VLA` 1 ms overhead), and wrap with formal shields.
5. **Infrastructure Fragility:** Guard against stale HD maps (`MapTR`), missing PTP time sync, unsynchronized SHM races, and unpinned native ABIs (`GTSAM 4.1/4.2`, `OpenCV`/`NumPy`/`CUDA`, 6-axis vs. 9-axis IMU contracts).

---

## 3. Ten Non-Negotiable Engineering Invariants (Audit Checklist)

Flag any violation of these 10 invariants as **BLOCKING**:

1. **Decouple Track Persistence from Semantic Class Labels** — Never reset kinematic tracking history on class flicker; unidentified moving obstacles in/entering travel lanes keep velocity tracking and trigger conservative yielding.
2. **Preserve Independent Hardware-Isolated Safety Monitors** — Never suppress emergency braking or disable OEM / hardware-isolated safety layers (`panda` C firmware, ASIL-D AEB/RSS).
3. **Gate Post-Collision Movement on Verified 360° Clearance** — Never run automated MRC pullover after impact without verified near-field/under-vehicle clearance and wheel-slip/torque checks; when uncertain, hold position and escalate immediately to remote ops & 911.
4. **Enforce Defensive Margins Around VRUs** — Never accelerate into intersections betting on high-confidence pedestrian intent; treat adjacent-lane VRU conflicts as high-uncertainty hazards.
5. **Apply Manifold Mathematics (`SO(3)/SE(3)`) to All 3D State Estimation** — Zero Euclidean addition on Euler angles, rotation matrices, or quaternions.
6. **Audit Time Sync & Sensor Contracts Before Tuning Models** — Verify PTP/gPTP timestamps, IMU LiDAR deskewing, and 6-axis vs. 9-axis IMU specs first.
7. **Reject Open-Loop L2 Error as a Deployment Gate** — Require closed-loop interactive simulation (`Bench2Drive`, `NAVSIM v2`, `Waymax`, `CARLA`, 3DGS/world-model rollouts).
8. **Design Explicitly for Multi-Modal Futures & Drift Recovery** — Past Motion Dropout, synthesized perturbations, multi-modal diffusion/flow decoders, and closed-loop RL/DPO.
9. **Separate Semantic Reasoning Cadence from Real-Time Control** — Dual-frequency refinement, test-time-free representation alignment, and formal safety shields.
10. **Instrument Every Safety Claim with Live SPIs & Proactive Disclosure** — Bind ISO 26262 / SOTIF / UL 4600 claims to live fleet SPIs and maintain complete, proactive regulatory disclosure after any incident.
