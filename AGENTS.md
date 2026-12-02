# AGENTS.md — Autonomous Driving Agent Guidelines

<p align="center">
  <img src="./Media/tracks/track-core-navigator.svg" alt="Autonomous Skills Navigation Map" width="100%">
</p>

> **Navigation:** [🏠 Repo Home](./README.md) · [🧭 Skills Map](./skills/README.md) · [📚 Reference Manuals](./docs/README.md) · [🎨 SVG Docs Standard](./skills/core/av-svg-docs/SKILL.md)

This file defines universal instructions for AI coding agents (**Antigravity**, **Claude Code**, **Gemini CLI**, **Codex**, **Cursor**, **Windsurf**) operating on autonomous vehicle projects with `autonomous-skills`.

## Core Workflow

1. **Route via `ask-av`:** When unsure which skill applies, read `skills/core/ask-av/SKILL.md`.
2. **Ground Every Answer in Real Hardware & Benchmarks:**
   - Do not confuse Jetson Orin Nano (8 GB, 67 TOPS, no HW video encoder) with **Jetson Orin NX 16GB** (16 GB LPDDR5, 157 TOPS INT8 sparse, 102.4 GB/s, 2× NVDLA v2, HW H.265/AV1, up to 40 W MAXN SUPER).
   - Do not drop 6-camera BEV checkpoints (`AutoE2E`, `Alpamayo2-Edge`) onto comma four's dual forward cameras without explicit front-only retraining or additional cameras.
   - Always check commercial vs. non-commercial weight licenses (`Qwen-Drive-1.0` & `Apollo-Vision-Net` = Apache-2.0; `AutoE2E` weights = CC BY-NC-SA 4.0; `Alpamayo` weights = OpenMDW-1.1).
3. **Safety Gate Discipline:** Never sign off on an on-car model or bridge without specifying and passing all 4 validation gates in `skills/core/av-safety-gate/SKILL.md`.
4. **Domain Vocabulary:** Use the canonical terms defined in `GLOSSARY.md` consistently across code, specs, and docs.
