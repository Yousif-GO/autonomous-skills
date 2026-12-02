# CLAUDE.md — Autonomous Skills Repository

<p align="center">
  <img src="./Media/tracks/track-core-navigator.svg" alt="Autonomous Skills Navigation Map" width="100%">
</p>

> **Navigation:** [🏠 Repo Home](./README.md) · [🧭 Skills Map](./skills/README.md) · [📚 Reference Manuals](./docs/README.md) · [🎨 SVG Docs Standard](./skills/core/av-svg-docs/SKILL.md)

This repository is a modular collection of **autonomous driving engineering skills** compatible with **Claude Code**, **Google Antigravity**, **Gemini CLI**, **Codex**, and `npx skills`.

## Operating Rules for Agents Working in This Repo

1. **Progressive Disclosure First:** Never load all `docs/*.md` or all `skills/**/SKILL.md` files at once. Start with `skills/core/ask-av/SKILL.md` (or the specific skill matching the user's domain) and read only the linked reference doc(s) under `docs/`.
2. **Enforce the 7 Non-Negotiable Safety Invariants:** Every architecture recommendation, code change, model export, or deployment plan MUST obey the invariants in `docs/00_MASTER_GUIDELINES.md`:
   - Lateral-only authority via MADS / Always-On Lateral (longitudinal stays human or stock ACC).
   - Never weaken `opendbc/safety/` (Red Panda ISO 11270 / ISO 15622) or IR driver monitoring.
   - Sub-1-second fail-safe fallback to on-device small model on external USB 3 disconnect/stall.
   - Never place autoregressive VLM decoding in the 10–20 Hz lateral steering loop.
   - Wrap neural outputs in a deterministic kinematic shield (e.g., TUM Frenetix single-track feasibility check).
   - Respect real hardware & thermal envelopes (Jetson Orin Nano = 8 GB max / no HW video encoder; Orin NX 16GB = 157 TOPS, 102.4 GB/s, 40 W fanless derates to 35 °C ambient; comma four wide+narrow ≠ binocular stereo).
   - Respect open-loop vs. closed-loop reality gap and require all 4 pre-road validation gates.
3. **Validate Before Committing:** Run `npm run check` (`node scripts/check-frontmatter.mjs`) after adding or editing any `SKILL.md`, and follow `skills/core/av-svg-docs/SKILL.md` (`npm run svgs` + headless Chrome PNG visual QA) whenever editing animated SVGs or docs.
4. **Keep Large Binaries Out of Git:** Never commit model weights, datasets, or cloned external repos here. Users can pull the optional research pack with `python3 scripts/download_ad_research_pack.py`.
