---
name: av-svg-docs
description: >-
  Permanent animated GitHub SVG documentation design system for autonomous-skills
  (inspired by autowarefoundation/auto_e2e). Use whenever creating, updating, or
  reviewing animated architecture diagrams, benchmark charts, hardware comparisons,
  track/off-road visualizers, or folder READMEs in GitHub Markdown so all visuals
  remain cohesive, GitHub camo-safe (zero JS), learnable, and visually verified.
---

# Animated GitHub SVG Documentation System (`av-svg-docs`)

<p align="center">
  <img src="../../../Media/tracks/track-svg-design-system.svg" alt="Autonomous Skills Animated SVG Design System Specimen" width="100%">
</p>

> **Navigation:** [← Core Track README](../README.md) · [↑ Skills Map](../../README.md) · [🏠 Repo Home](../../../README.md)

Use this skill whenever adding or updating visual documentation in `autonomous-skills` (or any autonomous driving GitHub repo) so every architecture diagram, chart, comparison, and README stays alive, cohesive, educational, and 100% compatible with GitHub's SVG image sanitizer.

---

## 1. Non-Negotiable Visual & GitHub Compatibility Rules

1. **Zero JavaScript — Pure CSS `@keyframes` + SMIL `<animateMotion>` Only:**
   - GitHub renders `<img src="./Media/....svg" width="100%">` through its camo proxy, which strips `<script>` tags and external `@import` fonts.
   - Use only inline `<style>` CSS animations (`@keyframes`) and native SVG SMIL (`<animateMotion>`).
   - Always include `@media (prefers-reduced-motion: reduce) { * { animation: none !important; } }`, `role="img"`, `<title>`, and `<desc>`.
2. **Design System Tokens (AutoE2E-Inspired Dark Telemetry Theme):**
   - **Canvas Gradient:** `#0d0b1f` → `#071a22` (architectures) or `#14102a` → `#101a2e` → `#0b2430` (charts), rounded corners `rx="22"`–`24`, subtle 24 px grid (`#ffffff` at `0.035–0.04` opacity).
   - **Brand Gradient:** `#a24bf5` (violet) → `#5ee0d6` (cyan/teal).
   - **Semantic Accents:**
     - `#5ee0d6` / `#a24bf5` — Primary optimal / highlight / fast reactive path
     - `#34d399` — ISO 11270 safety / Red Panda / validated pass / expert recovery
     - `#60a5fa` — Simulation / racing / secondary track
     - `#f5b041` — Thermal / watchdog / warning highlight
     - `#ef4444` → `#f472b6` — Blocking risk / VLA latency danger / pure-vision blind spot
     - `#334063` → `#6f7fa3` — Neutral slate baseline bars
   - **Typography:** `-apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif` with `font-variant-numeric: tabular-nums` on every metric/axis label.

---

## 2. Five Hard-Won SVG Gotchas (Permanently Remembered)

Never repeat these visual bugs:

1. **Z-Order Rule (Wires Behind Boxes):** Always emit ALL `<path class="wire*">` and `<path class="flow*">` elements **before** node `<rect class="box">` elements so glowing dashes flow cleanly *between* boxes and never cross box text.
2. **CSS Transform Separation Rule:** Never put a CSS `@keyframes` `transform` animation (`translateY`, `scale`, `rotate`) on the **same `<g>`** that carries an SVG `transform="translate(x y)"` attribute — CSS `transform` overrides SVG `transform` and collapses every card to `(0, 0)`. Always wrap with an outer layout `<g transform="translate(x y)">` and an inner animated `<g class="kpi">`.
3. **Arrowhead Per-Edge Rule:** SVG `marker-end` renders **only on the final subpath** of a compound `M...M...` path. Give every directed connector its own `<path d="M...H..." marker-end="url(#ah)"/>`.
4. **Visible-at-`t=0` Bar Animation Rule:** Start animated chart bars at `0%, 72% { transform: translateX(0); }` → `80%, 84% { transform: translateX(var(--d)); }` → `100% { transform: translateX(0); }` with a continuous `sheen` sweep. That way static thumbnails, reduced-motion browsers, and instant loads see 100% full bars immediately while live viewers enjoy the smooth re-sweep animation.
5. **Dedicated Legend Row Rule:** Place chart legends on their own horizontal strip (e.g., `y="124"`) rather than crowding the top-right title line, and leave ≥140 px right clearance for value labels like `57.98% BLIND SPOT`.

---

## 3. Generator & Mandatory Visual QA Workflow

1. **Code-Generate SVGs for Exact Math:** Edit `scripts/generate_svgs.py` (README/benchmarks) or `scripts/generate_track_svgs.py` (tracks/full-stack/mastery) so every bar width, tick mark, clip path, and coordinate is computed programmatically.
2. **Run & XML-Validate All 26 SVGs:**
   ```bash
   npm run svgs
   # runs: python3 scripts/generate_svgs.py && python3 scripts/generate_track_svgs.py
   ```
   Every generated file is parsed with `xml.etree.ElementTree.fromstring()` to guarantee valid XML.
3. **Headless Chrome Visual Inspection (Mandatory Before Pushing):**
   Render modified SVGs to PNGs via `google-chrome --headless=new --disable-gpu --no-sandbox --hide-scrollbars --screenshot=...` and visually inspect every PNG with `read_file` to verify zero text overlaps, zero clipped edges, crisp arrowheads, and clean contrast.
4. **Verify Every Markdown Image Link:** Confirm every relative `<img src="...">` path in `README.md`, `docs/*.md`, and `skills/**/*.md` resolves to an existing SVG under `Media/`.
