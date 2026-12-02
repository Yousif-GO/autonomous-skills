---
name: industry-av-patterns
description: >-
  Apply production architectural lessons from Tesla (FSD v13-v15), Waymo (6th-Gen,
  EMMA, WWM), Baidu Apollo (ADFM, Vision-Net), Wayve (GAIA-2, LINGO-2), XPeng
  (VLA 2.0/3.0), Zhuoyu/DJI (Chengxing), BYD (God's Eye), Mobileye (REM, RSS),
  Huawei (ADS 4.0 WEWA), Li Auto (MindVLA-U1), and Motional (SpanVLA) to a
  comma four + Jetson Orin NX 16GB stack.
---

# Industry Autonomous Driving Patterns & Transferable Lessons

<p align="center">
  <img src="../../../Media/tracks/track-research-ecosystem.svg" alt="Industry Production Architectures & 6 Transferable Lessons" width="100%">
</p>

> **Navigation:** [← Models & Research Track README](../README.md) · [↑ All Skill Tracks](../../README.md) · [🏠 Repo Home](../../../README.md)

Use this skill to ground architecture trade-offs in what billion-dollar production programs actually deployed in 2025–2026.

## Reference Manual
- [`../../../docs/04_INDUSTRY_ARCHITECTURES.md`](../../../docs/04_INDUSTRY_ARCHITECTURES.md)

## Six Transferable Engineering Lessons for Comma Four + Orin NX 16GB

1. **Decouple Slow Reasoning from Fast Control (Tesla, XPeng, Huawei, Li Auto):**
   - Tesla runs direct vision-to-control at ~36 Hz; XPeng VLA 2.0 removes the language bottleneck and shrinks image tokens 67% (HybridViT Lite); Huawei WEWA omits onboard VLM decoding altogether; Li Auto MindVLA-U1 compresses reasoning to a single intent token for diffusion CFG.
   - *Apply:* Fast 10–20 Hz vision-to-curvature loop + gated 0.5–1 Hz VLM emitting discrete `Desire` intent only.
2. **Train on Failures & Recoveries, Not Clean Highway Miles (Motional SpanVLA & Huawei World Engine):**
   - Adding 3K negative + 3K expert recovery trajectories via asymmetric **NR-RFT** dramatically boosts construction-zone merges and obstacle avoidance.
   - *Apply:* Mine local comma four manual steering interventions and lane-drift recoveries; penalize pre-intervention drift and up-weight corrective recovery.
3. **Distill Foundation Teachers with 3D Auxiliary Supervision (Tesla, Waymo EMMA, Qwen-Drive, NVIDIA Hydra-MDP):**
   - Co-training with 3D detection, occupancy, and road-graph tasks improves planning over pure trajectory regression.
   - *Apply:* Run Apache-2.0 `Qwen-Drive-1.0` or `Apollo-Vision-Net` offline on a workstation GPU over recorded comma four videos, then distill into a compact TensorRT/ONNX student.
4. **Use Lightweight Semantic Map Priors for Forward-Only Vision (Mobileye REM & Baidu):**
   - ~10 KB/km semantic road vectors hold lane centering on unmarked roads.
   - *Apply:* Inject `mapd` / OSM SD-map geometry (upcoming curvature, lane counts, fork topology) into the Orin NX planner or `Desire` generator.
5. **Respect the Binocular Stereo Caveat (Zhuoyu/DJI & BYD God's Eye C):**
   - 32–100 TOPS map-free driving is proven feasible well within Orin NX 16GB (157 TOPS), **but** both rely on a matched dual 8 MP wide-angle binocular stereo pair for 0.05–0.1 m 3D depth.
   - *Apply:* Comma four's wide + narrow lenses cannot do wide-FOV stereo parallax — use narrow for long-range curvature lookahead + temporal monocular cues, or add a dedicated USB/CSI stereo camera to Orin NX.
6. **Wrap Neural Steering in Mathematical & Hardware Bounds (Mobileye RSS & Baidu MRC):**
   - *Apply:* TUM Frenetix kinematic checker + unmodified comma Red Panda ISO 11270 safety + MADS longitudinal authority.
