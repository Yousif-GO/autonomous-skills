#!/usr/bin/env python3
"""
Generate the animated GitHub-safe SVG documentation suite for Yousif-GO/autonomous-skills,
following the autowarefoundation/auto_e2e animated SVG design system:
  - Pure CSS @keyframes + SMIL <animateMotion> (100% GitHub camo-safe, zero JS)
  - Dark-card midnight gradient canvases, 24px micro-grid, ambient drifting orbs, specular sheen
  - Accessible <title> & <desc> tags + @media (prefers-reduced-motion: reduce)
"""

import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MEDIA_README = ROOT / "Media" / "readme"
MEDIA_CHARTS = ROOT / "Media" / "charts"
MEDIA_README.mkdir(parents=True, exist_ok=True)
MEDIA_CHARTS.mkdir(parents=True, exist_ok=True)

FONT = '-apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif'


def write_svg(path: Path, content: str) -> None:
    content = content.strip() + "\n"
    ET.fromstring(content)
    path.write_text(content, encoding="utf-8")
    print(f"  [OK] {path.relative_to(ROOT)} ({len(content):,} bytes)")


def make_section(num: str, title: str, subtitle: str, accent: str, sub_x: int) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="78" viewBox="0 0 1000 78" role="img" aria-label="{title}">
  <title>{num} {title}</title>
  <defs>
    <linearGradient id="line" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{accent}"/>
      <stop offset="1" stop-color="{accent}" stop-opacity="0"/>
    </linearGradient>
    <style>
      text {{ font-family: {FONT}; }}
      .num {{ fill: {accent}; font-size: 12px; font-weight: 800; }}
      .h {{ fill: {accent}; font-size: 28px; font-weight: 800; }}
      .s {{ fill: #8b97ad; font-size: 14px; font-weight: 500; }}
      .dot {{ animation: travel 5s ease-in-out infinite; }}
      .ping {{ animation: ping 2.2s ease-out infinite; transform-origin: 26px 39px; }}
      @keyframes travel {{ 0% {{ transform: translateX(0); opacity: 0; }} 15% {{ opacity: 1; }} 85% {{ opacity: 1; }} 100% {{ transform: translateX(620px); opacity: 0; }} }}
      @keyframes ping {{ 0% {{ transform: scale(.65); opacity: .9; }} 100% {{ transform: scale(1.9); opacity: 0; }} }}
      @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
    </style>
  </defs>
  <circle class="ping" cx="26" cy="39" r="13" fill="none" stroke="{accent}" stroke-width="2"/>
  <circle cx="26" cy="39" r="13" fill="{accent}" fill-opacity="0.16" stroke="{accent}" stroke-width="2"/>
  <text x="26" y="43.5" text-anchor="middle" class="num">{num}</text>
  <text x="56" y="44" class="h">{title}</text>
  <text x="{sub_x}" y="44" class="s">{subtitle}</text>
  <rect x="56" y="62" width="940" height="2" rx="1" fill="url(#line)"/>
  <circle class="dot" cx="60" cy="63" r="3.5" fill="{accent}"/>
</svg>"""


def make_hero() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="310" viewBox="0 0 1200 310" role="img" aria-labelledby="title desc">
  <title id="title">Autonomous Skills — Full-Spectrum Autonomous Vehicle Engineering for Antigravity &amp; Claude Code</title>
  <desc id="desc">Modular, safety-first autonomous driving engineering skills spanning street edge ADAS on comma four and Jetson Orin NX 16GB, 250-300 km/h autonomous racing, and degraded-environment off-road field robotics.</desc>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#110c24"/><stop offset="0.52" stop-color="#0d172b"/><stop offset="1" stop-color="#07222b"/>
    </linearGradient>
    <linearGradient id="brand" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#a24bf5"/><stop offset="0.5" stop-color="#60a5fa"/><stop offset="1" stop-color="#5ee0d6"/>
    </linearGradient>
    <linearGradient id="shine" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#ffffff" stop-opacity="0"/><stop offset="0.5" stop-color="#ffffff" stop-opacity="0.06"/><stop offset="1" stop-color="#ffffff" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="orb1" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#5ee0d6" stop-opacity="0.20"/><stop offset="1" stop-color="#5ee0d6" stop-opacity="0"/></radialGradient>
    <radialGradient id="orb2" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#a24bf5" stop-opacity="0.22"/><stop offset="1" stop-color="#a24bf5" stop-opacity="0"/></radialGradient>
    <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M24 0H0V24" fill="none" stroke="#ffffff" stroke-opacity="0.04"/>
    </pattern>
    <clipPath id="card"><rect x="2" y="2" width="1196" height="306" rx="24"/></clipPath>
    <filter id="glow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <style>
      text {{ font-family: {FONT}; }}
      .orb1 {{ animation: d1 13s ease-in-out infinite alternate; }}
      .orb2 {{ animation: d2 16s ease-in-out infinite alternate; }}
      .shine {{ animation: sweep 8s ease-in-out infinite; }}
      .radar {{ animation: spin 5s linear infinite; transform-origin: 990px 150px; }}
      .pulse {{ animation: pulse 2.6s ease-out infinite; transform-origin: 990px 150px; }}
      .flow {{ fill: none; stroke: #5ee0d6; stroke-width: 2.6; stroke-linecap: round; stroke-dasharray: 4 18; animation: flow 1.5s linear infinite; }}
      .flow2 {{ fill: none; stroke: #a24bf5; stroke-width: 2.2; stroke-linecap: round; stroke-dasharray: 3 22; animation: flow 2.1s linear infinite; }}
      @keyframes d1 {{ to {{ transform: translate(-55px, 28px); }} }}
      @keyframes d2 {{ to {{ transform: translate(65px, -30px); }} }}
      @keyframes sweep {{ 0% {{ transform: translateX(-420px); }} 55%, 100% {{ transform: translateX(1450px); }} }}
      @keyframes spin {{ to {{ transform: rotate(360deg); }} }}
      @keyframes pulse {{ 0% {{ transform: scale(0.45); opacity: 0.85; }} 100% {{ transform: scale(1.15); opacity: 0; }} }}
      @keyframes flow {{ to {{ stroke-dashoffset: -44; }} }}
      @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
    </style>
  </defs>

  <rect x="2" y="2" width="1196" height="306" rx="24" fill="url(#bg)"/>
  <g clip-path="url(#card)">
    <rect width="1200" height="310" fill="url(#grid)"/>
    <circle class="orb1" cx="980" cy="70" r="240" fill="url(#orb1)"/>
    <circle class="orb2" cx="190" cy="260" r="260" fill="url(#orb2)"/>
    <g class="shine"><rect x="0" y="0" width="320" height="310" fill="url(#shine)" transform="skewX(-18)"/></g>
  </g>
  <rect x="2" y="2" width="1196" height="306" rx="24" fill="none" stroke="url(#brand)" stroke-opacity="0.55" stroke-width="2"/>

  <!-- Left Copy -->
  <rect x="48" y="38" width="296" height="26" rx="13" fill="#a24bf5" fill-opacity="0.18" stroke="#a24bf5" stroke-opacity="0.45"/>
  <text x="196" y="55" text-anchor="middle" fill="#d8c4ff" font-size="11.5" font-weight="800" letter-spacing="2">ANTIGRAVITY · CLAUDE CODE · ROS 2</text>

  <text x="48" y="120" fill="#ffffff" font-size="50" font-weight="900" letter-spacing="-0.5">Autonomous <tspan fill="url(#brand)">Skills</tspan></text>
  <text x="48" y="156" fill="#cbd5e1" font-size="17" font-weight="500">Full-spectrum autonomous vehicle engineering — grounded in real 2026</text>
  <text x="48" y="180" fill="#9aa7bf" font-size="15.5">hardware, closed-loop benchmarks, and ISO 11270 safety invariants.</text>

  <!-- 3 domain chips -->
  <g transform="translate(48 214)">
    <rect width="212" height="50" rx="12" fill="#141c33" stroke="#5ee0d6" stroke-opacity="0.45"/>
    <circle cx="20" cy="25" r="5" fill="#5ee0d6"/>
    <text x="34" y="22" fill="#ffffff" font-size="13" font-weight="800">On-Road &amp; Edge AD</text>
    <text x="34" y="39" fill="#9aa7bf" font-size="11">L2–L4 · VLAs · Safety</text>

    <rect x="228" width="218" height="50" rx="12" fill="#1a1433" stroke="#a24bf5" stroke-opacity="0.45"/>
    <circle cx="248" cy="25" r="5" fill="#c084fc"/>
    <text x="262" y="22" fill="#ffffff" font-size="13" font-weight="800">Autonomous Racing</text>
    <text x="262" y="39" fill="#9aa7bf" font-size="11">IAC · A2RL · FSD · RoboRacer</text>

    <rect x="462" width="224" height="50" rx="12" fill="#10242c" stroke="#34d399" stroke-opacity="0.45"/>
    <circle cx="482" cy="25" r="5" fill="#34d399"/>
    <text x="496" y="22" fill="#ffffff" font-size="13" font-weight="800">Off-Road &amp; Field</text>
    <text x="496" y="39" fill="#9aa7bf" font-size="11">Ag · Mining · 4D Radar · Sim</text>
  </g>

  <!-- Right Animated Sensor & Trajectory Scene -->
  <g>
    <circle cx="990" cy="150" r="108" fill="#0b1526" fill-opacity="0.82" stroke="#283c5c" stroke-width="1.4"/>
    <circle cx="990" cy="150" r="74" fill="none" stroke="#5ee0d6" stroke-opacity="0.16" stroke-dasharray="4 6"/>
    <circle cx="990" cy="150" r="42" fill="none" stroke="#a24bf5" stroke-opacity="0.22" stroke-dasharray="3 5"/>
    <circle class="pulse" cx="990" cy="150" r="90" fill="none" stroke="#5ee0d6" stroke-width="1.8"/>
    <path class="radar" d="M990 150 L990 46 A104 104 0 0 1 1068 84 Z" fill="#5ee0d6" fill-opacity="0.16"/>
    <path d="M898 208 C936 184 960 136 990 126 S1048 108 1082 86" fill="none" stroke="#2c3e5e" stroke-width="2.4"/>
    <path class="flow" d="M898 208 C936 184 960 136 990 126 S1048 108 1082 86"/>
    <path class="flow2" d="M898 218 C945 200 978 160 1012 148 S1058 130 1086 112"/>
    <g filter="url(#glow)">
      <rect x="-11" y="-7" width="22" height="14" rx="4" fill="#5ee0d6"/>
      <rect x="4" y="-4.5" width="4.5" height="9" rx="1.5" fill="#0d172b"/>
      <animateMotion dur="3.8s" repeatCount="indefinite" rotate="auto" path="M898 208 C936 184 960 136 990 126 S1048 108 1082 86"/>
    </g>
    <circle cx="952" cy="108" r="4" fill="#f472b6"/>
    <circle cx="1042" cy="170" r="4" fill="#f5b041"/>
    <circle cx="1026" cy="96" r="3.5" fill="#34d399"/>
    <text x="990" y="286" text-anchor="middle" fill="#7c8da8" font-size="11" font-weight="700" letter-spacing="1.8">PERCEPTION · PLANNING · SAFETY</text>
  </g>
</svg>"""


def make_pillars() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="236" viewBox="0 0 1000 236" role="img" aria-labelledby="title desc">
  <title id="title">Three Autonomous Driving Domains Covered</title>
  <desc id="desc">Street and Edge ADAS on comma four and Jetson Orin NX 16GB; High-speed and scaled autonomous racing; Degraded-environment off-road and field robotics.</desc>
  <defs>
    <linearGradient id="c1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b1236"/><stop offset="1" stop-color="#0e0b1d"/></linearGradient>
    <linearGradient id="c2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#11233a"/><stop offset="1" stop-color="#0a1322"/></linearGradient>
    <linearGradient id="c3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d2a2c"/><stop offset="1" stop-color="#081719"/></linearGradient>
    <style>
      text {{ font-family: {FONT}; }}
      .k {{ font-size: 11.5px; font-weight: 800; letter-spacing: 2.2px; }}
      .h {{ fill: #ffffff; font-size: 20px; font-weight: 800; }}
      .s {{ fill: #9aa7bf; font-size: 13px; }}
      .card {{ animation: rise 6s ease-in-out infinite; }}
      .card2 {{ animation-delay: -2s; }}
      .card3 {{ animation-delay: -4s; }}
      .sweep {{ animation: sweep 3.2s linear infinite; transform-origin: 42px 32px; }}
      .dash {{ stroke-dasharray: 6 6; animation: dash 1.2s linear infinite; }}
      .spin {{ animation: spin 10s linear infinite; transform-origin: 42px 32px; }}
      @keyframes rise {{ 0%, 100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-4px); }} }}
      @keyframes sweep {{ to {{ transform: rotate(360deg); }} }}
      @keyframes dash {{ to {{ stroke-dashoffset: -24; }} }}
      @keyframes spin {{ to {{ transform: rotate(360deg); }} }}
      @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
    </style>
  </defs>

  <g class="card">
    <rect x="4" y="12" width="320" height="212" rx="20" fill="url(#c1)" stroke="#a24bf5" stroke-opacity="0.5"/>
    <g transform="translate(28 28)">
      <circle cx="42" cy="32" r="28" fill="#a24bf5" fill-opacity="0.12" stroke="#a24bf5" stroke-opacity="0.5"/>
      <path d="M42 32 L42 6 A26 26 0 0 1 65 19 Z" fill="#c4a5ff" fill-opacity="0.38" class="sweep"/>
      <rect x="31" y="24" width="22" height="16" rx="4" fill="#c4a5ff"/>
      <circle cx="42" cy="32" r="4.5" fill="#1b1236"/>
    </g>
    <text x="28" y="120" class="k" fill="#c4a5ff">ON-ROAD &amp; EDGE AD</text>
    <text x="28" y="148" class="h">L2+ Retrofits to L4 Stacks</text>
    <text x="28" y="174" class="s">VLAs, BEV planners, openpilot/Autoware,</text>
    <text x="28" y="193" class="s">TUM Frenetix, PoliMi gating &amp; ISO 11270.</text>
  </g>

  <g class="card card2">
    <rect x="340" y="12" width="320" height="212" rx="20" fill="url(#c2)" stroke="#60a5fa" stroke-opacity="0.5"/>
    <g transform="translate(364 28)">
      <path d="M4 54 C24 52 34 16 58 14 S84 32 100 8" fill="none" stroke="#93c5fd" stroke-width="3" class="dash"/>
      <circle cx="4" cy="54" r="5" fill="#93c5fd"/>
      <circle cx="100" cy="8" r="5" fill="#34d399"/>
      <rect x="-7" y="-4" width="14" height="8" rx="3" fill="#ffffff">
        <animateMotion dur="2.6s" repeatCount="indefinite" rotate="auto" path="M4 54 C24 52 34 16 58 14 S84 32 100 8"/>
      </rect>
    </g>
    <text x="364" y="120" class="k" fill="#93c5fd">AUTONOMOUS RACING</text>
    <text x="364" y="148" class="h">250–300+ km/h &amp; Scaled</text>
    <text x="364" y="174" class="s">TUM SPARK, 4.5 ms 7-cam tkDNN, Sony AI</text>
    <text x="364" y="193" class="s">vision RL, TRI drift &amp; Cosmos 3 Nano.</text>
  </g>

  <g class="card card3">
    <rect x="676" y="12" width="320" height="212" rx="20" fill="url(#c3)" stroke="#5ee0d6" stroke-opacity="0.5"/>
    <g transform="translate(700 28)">
      <g class="spin">
        <circle cx="42" cy="32" r="26" fill="none" stroke="#5ee0d6" stroke-width="2.8" stroke-dasharray="13 7"/>
      </g>
      <path d="M18 44 L34 26 L46 36 L58 20 L70 44" fill="none" stroke="#7ff0e3" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
    </g>
    <text x="700" y="120" class="k" fill="#7ff0e3">OFF-ROAD &amp; FIELD</text>
    <text x="700" y="148" class="h">Dust, Snow &amp; Unstructured</text>
    <text x="700" y="174" class="s">4D radar, DINOv3/GOOSE, PIVOT/MAT,</text>
    <text x="700" y="193" class="s">CVaR-MPPI, Bekker &amp; Chrono 10.0.</text>
  </g>
</svg>"""


def make_stats() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="120" viewBox="0 0 1000 120" role="img" aria-labelledby="title desc">
  <title id="title">Autonomous Skills at a glance</title>
  <desc id="desc">17 modular skills, 11 reference manuals, 96 curated GitHub repos, and 65 verified 2024-2026 arXiv papers across full-stack, street, racing, and off-road autonomy.</desc>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#140f2a"/><stop offset="1" stop-color="#0a2027"/>
    </linearGradient>
    <linearGradient id="brand" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#c084fc"/><stop offset="1" stop-color="#5ee0d6"/>
    </linearGradient>
    <style>
      text {{ font-family: {FONT}; }}
      .v {{ fill: url(#brand); font-size: 36px; font-weight: 800; }}
      .u {{ fill: #c7d2e4; font-size: 16px; font-weight: 700; }}
      .l {{ fill: #8b97ad; font-size: 12px; font-weight: 700; letter-spacing: 1.5px; }}
      .bar {{ animation: fill 4s ease-in-out infinite; transform-box: fill-box; transform-origin: left; }}
      .b2 {{ animation-delay: -1s; }} .b3 {{ animation-delay: -2s; }} .b4 {{ animation-delay: -3s; }}
      @keyframes fill {{ 0%, 100% {{ transform: scaleX(.35); opacity: .6; }} 50% {{ transform: scaleX(1); opacity: 1; }} }}
      @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
    </style>
  </defs>
  <rect x="1" y="1" width="998" height="118" rx="20" fill="url(#bg)" stroke="url(#brand)" stroke-opacity="0.45"/>
  <path d="M250 24V96M500 24V96M750 24V96" stroke="#ffffff" stroke-opacity="0.08"/>
  <g transform="translate(34 0)">
    <text x="0" y="60" class="v">17<tspan class="u" dx="6">skills</tspan></text>
    <text x="0" y="84" class="l">MODULAR WORKFLOWS</text>
    <rect class="bar" x="0" y="96" width="176" height="3" rx="1.5" fill="url(#brand)"/>
  </g>
  <g transform="translate(284 0)">
    <text x="0" y="60" class="v">11<tspan class="u" dx="6">manuals</tspan></text>
    <text x="0" y="84" class="l">2024–2026 FIELD DOCS</text>
    <rect class="bar b2" x="0" y="96" width="176" height="3" rx="1.5" fill="url(#brand)"/>
  </g>
  <g transform="translate(534 0)">
    <text x="0" y="60" class="v">96<tspan class="u" dx="6">repos</tspan></text>
    <text x="0" y="84" class="l">OPEN CODEBASES</text>
    <rect class="bar b3" x="0" y="96" width="176" height="3" rx="1.5" fill="url(#brand)"/>
  </g>
  <g transform="translate(784 0)">
    <text x="0" y="60" class="v">65<tspan class="u" dx="6">papers</tspan></text>
    <text x="0" y="84" class="l">ARXIV + 33 HF HUBS</text>
    <rect class="bar b4" x="0" y="96" width="176" height="3" rx="1.5" fill="url(#brand)"/>
  </g>
</svg>"""


def make_footer() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="88" viewBox="0 0 1000 88" role="img" aria-label="Autonomous Skills Footer">
  <title>Autonomous Skills — Real Autonomous Systems Engineering</title>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#140f2a"/><stop offset="0.5" stop-color="#0e1b30"/><stop offset="1" stop-color="#08242b"/>
    </linearGradient>
    <linearGradient id="brand" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#a24bf5"/><stop offset="1" stop-color="#5ee0d6"/>
    </linearGradient>
    <style>
      text {{ font-family: {FONT}; }}
      .flow {{ fill: none; stroke: url(#brand); stroke-width: 2; stroke-dasharray: 6 14; animation: flow 2.4s linear infinite; }}
      @keyframes flow {{ to {{ stroke-dashoffset: -40; }} }}
      @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
    </style>
  </defs>
  <rect x="1" y="1" width="998" height="86" rx="18" fill="url(#bg)" stroke="url(#brand)" stroke-opacity="0.45"/>
  <path class="flow" d="M24 72 H976"/>
  <text x="500" y="38" text-anchor="middle" fill="#ffffff" font-size="16" font-weight="800">Yousif-GO / autonomous-skills</text>
  <text x="500" y="59" text-anchor="middle" fill="#9aa7bf" font-size="12.5">Safety-first autonomous vehicle engineering for Google Antigravity, Claude Code &amp; ROS 2 · MIT License</text>
</svg>"""


def make_dual_loop_arch() -> str:
    # NOTE: All wires & animated flows are drawn BEFORE the node boxes (matching auto_e2e)
    # so boxes sit cleanly on top and flowing pulses never cross box text!
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="770" viewBox="0 0 1200 770" role="img" aria-labelledby="title desc">
  <title id="title">Comma Four + Jetson Orin NX 16GB Dual-Loop Architecture</title>
  <desc id="desc">Three cooperating frequency lanes: a 0.5-1 Hz gated 4-bit Qwen-Drive-1.0 VLM via PoliMi ActThinkAbstain and Behavior Trees emitting discrete Desire intent; a 10-20 Hz reactive loop with TUM Frenetix 20-50 Hz single-track CPU kinematic shield on Jetson Orin NX 16GB; and a 100 Hz MADS lateral-only controller with unmodified Red Panda ISO 11270 safety and sub-1-second USB 3 fail-safe on comma four.</desc>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0d0b1f"/><stop offset="1" stop-color="#071a22"/></linearGradient>
    <linearGradient id="brand" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#a24bf5"/><stop offset="1" stop-color="#5ee0d6"/></linearGradient>
    <linearGradient id="shield" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1d1440"/><stop offset="1" stop-color="#0f3a3d"/></linearGradient>
    <linearGradient id="panda" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0f3b2c"/><stop offset="1" stop-color="#14532d"/></linearGradient>
    <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#ffffff" stroke-opacity="0.035"/></pattern>
    <marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#7dd3c8"/></marker>
    <marker id="ahv" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#c084fc"/></marker>
    <marker id="ahg" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#34d399"/></marker>
    <filter id="glow" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
    <style>
      text {{ font-family: {FONT}; }}
      .h {{ fill: #ffffff; font-size: 14.5px; font-weight: 700; }}
      .s {{ fill: #9aa7bf; font-size: 11.5px; }}
      .lane {{ font-size: 12.5px; font-weight: 800; letter-spacing: 2.2px; }}
      .box {{ fill: #111a2c; stroke: #2b3955; stroke-width: 1.4; }}
      .wire {{ fill: none; stroke: #3d5a66; stroke-width: 2; }}
      .wirev {{ fill: none; stroke: #55427d; stroke-width: 1.8; stroke-dasharray: 5 4; }}
      .wireg {{ fill: none; stroke: #256e54; stroke-width: 2.2; }}
      .flow {{ fill: none; stroke: #5ee0d6; stroke-width: 2.6; stroke-linecap: round; stroke-dasharray: 3 22; animation: flow 1.5s linear infinite; }}
      .flowv {{ fill: none; stroke: #c084fc; stroke-width: 2.2; stroke-linecap: round; stroke-dasharray: 3 26; animation: flow 2.4s linear infinite; }}
      .flowg {{ fill: none; stroke: #34d399; stroke-width: 2.8; stroke-linecap: round; stroke-dasharray: 4 18; animation: flow 1.1s linear infinite; }}
      .ring {{ fill: none; stroke: url(#brand); stroke-width: 2.4; animation: ring 2.4s ease-in-out infinite; }}
      .beat {{ animation: beat 2.2s ease-in-out infinite; }}
      @keyframes flow {{ to {{ stroke-dashoffset: -50; }} }}
      @keyframes ring {{ 0%, 100% {{ stroke-opacity: .45; }} 50% {{ stroke-opacity: 1; }} }}
      @keyframes beat {{ 0%, 100% {{ opacity: .6; }} 50% {{ opacity: 1; }} }}
      @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
    </style>
  </defs>

  <rect width="1200" height="770" rx="24" fill="url(#bg)"/>
  <rect width="1200" height="770" rx="24" fill="url(#grid)"/>
  <rect x="1" y="1" width="1198" height="768" rx="23" fill="none" stroke="url(#brand)" stroke-opacity="0.5" stroke-width="2"/>

  <text x="38" y="48" fill="#ffffff" font-size="25" font-weight="800">Setup 3 · Comma Four + Jetson Orin NX 16GB Dual-Loop Stack</text>
  <text x="38" y="72" class="s" font-size="13.5">Decoupled slow semantic reasoning (0.5–1 Hz), fast reactive control (10–20 Hz), kinematic shield (20–50 Hz), and ISO 11270 safety (100 Hz).</text>

  <!-- LANE BACKGROUNDS -->
  <rect x="24" y="94" width="1152" height="148" rx="18" fill="#a24bf5" fill-opacity="0.07" stroke="#a24bf5" stroke-opacity="0.42"/>
  <text x="44" y="122" class="lane" fill="#d8b4fe">SLOW ADAPTIVE REASONING · 0.5–1 Hz GATED (ORIN NX GPU · ~4–6 GB RAM)</text>
  <g transform="translate(888 106)"><rect width="268" height="22" rx="11" fill="#a24bf5" fill-opacity="0.2"/><text x="134" y="15" text-anchor="middle" fill="#e9d5ff" font-size="11" font-weight="800">NEVER IN 10–20 Hz STEERING LOOP</text></g>

  <rect x="24" y="260" width="1152" height="196" rx="18" fill="#2dd4bf" fill-opacity="0.06" stroke="#2dd4bf" stroke-opacity="0.5"/>
  <text x="44" y="288" class="lane" fill="#7ff0e3">FAST REACTIVE LOOP · 10–20 Hz GPU/DLA + 20–50 Hz CPU SHIELD (ORIN NX · ~2.5–4.5 GB RAM)</text>

  <rect x="24" y="478" width="1152" height="268" rx="18" fill="#34d399" fill-opacity="0.06" stroke="#34d399" stroke-opacity="0.55" stroke-width="1.6"/>
  <text x="44" y="504" class="lane" fill="#6ee7b7">COMMA FOUR HARDWARE SAFETY &amp; ACTUATION · 100 Hz (UNMODIFIED ISO 11270)</text>
  <g transform="translate(744 488)" class="beat"><rect width="268" height="22" rx="11" fill="#34d399" fill-opacity="0.22"/><text x="134" y="15" text-anchor="middle" fill="#bbf7d0" font-size="11" font-weight="800">FAIL-SAFE FALLBACK &lt; 1.0 s</text></g>

  <!-- ALL WIRES & FLOWS FIRST (strictly behind boxes!) -->
  <!-- Lane 1 wires -->
  <path class="wirev" d="M264 181H308" marker-end="url(#ahv)"/>
  <path class="wirev" d="M560 181H604" marker-end="url(#ahv)"/>
  <path class="wirev" d="M850 181H894" marker-end="url(#ahv)"/>
  <path class="flowv" d="M264 181H894"/>
  <!-- Vertical Desire wire from Lane 1 to Lane 2 -->
  <path class="wirev" d="M1050 220V306" marker-end="url(#ahv)"/>
  <path class="flowv" d="M1050 220V306"/>

  <!-- Lane 2 wires -->
  <path class="wire" d="M264 371H308" marker-end="url(#ah)"/>
  <path class="wire" d="M596 371H640" marker-end="url(#ah)"/>
  <path class="wire" d="M898 371H942" marker-end="url(#ah)"/>
  <path class="flow" d="M264 371H942"/>

  <!-- Bridge wire from Lane 2 Bounded Curvature down to Lane 3 plannerd (routed cleanly below Lane 3 title!) -->
  <path class="wireg" d="M1050 434V516H162V526" marker-end="url(#ahg)"/>
  <path class="flowg" d="M1050 434V516H162V526"/>

  <!-- Lane 3 wires -->
  <path class="wireg" d="M280 570H324" marker-end="url(#ahg)"/>
  <path class="wireg" d="M572 570H616" marker-end="url(#ahg)"/>
  <path class="wireg" d="M894 570H938" marker-end="url(#ahg)"/>
  <path class="flowg" d="M280 570H938"/>

  <!-- LANE 1 BOXES (sit cleanly on top of wires) -->
  <rect class="box" x="44" y="142" width="220" height="78" rx="12"/>
  <text x="154" y="169" text-anchor="middle" class="h">ActThinkAbstain Gate</text>
  <text x="154" y="188" text-anchor="middle" class="s">PoliMi AIRLab (MIT)</text>
  <text x="154" y="205" text-anchor="middle" class="s">Sleeps on straight roads</text>

  <rect class="box" x="310" y="142" width="250" height="78" rx="12" style="fill:#1c133a;stroke:#7c3aed"/>
  <text x="435" y="169" text-anchor="middle" class="h">4-bit Qwen-Drive-1.0-4B</text>
  <text x="435" y="188" text-anchor="middle" class="s">Apache-2.0 · GGUF / TRT-LLM</text>
  <text x="435" y="205" text-anchor="middle" class="s">Wakes at forks, merges &amp; hazards</text>

  <rect class="box" x="606" y="142" width="244" height="78" rx="12"/>
  <text x="728" y="169" text-anchor="middle" class="h">multimodal-BT Layer</text>
  <text x="728" y="188" text-anchor="middle" class="s">PoliMi Behavior Tree (MIT)</text>
  <text x="728" y="205" text-anchor="middle" class="s">Isolates VLM explanation drift</text>

  <rect class="box" x="896" y="142" width="260" height="78" rx="12" style="fill:#23143d;stroke:#a855f7"/>
  <text x="1026" y="169" text-anchor="middle" class="h">Discrete Desire Vector</text>
  <text x="1026" y="188" text-anchor="middle" class="s">100-value openpilot maneuver</text>
  <text x="1026" y="205" text-anchor="middle" class="s">Keep · Lane Change · Turn</text>

  <!-- LANE 2 BOXES -->
  <rect class="box" x="44" y="308" width="220" height="126" rx="12"/>
  <text x="154" y="336" text-anchor="middle" class="h">Dual Cam + OSM Prior</text>
  <text x="154" y="357" text-anchor="middle" class="s">Wide (120°) + Narrow HDR</text>
  <text x="154" y="375" text-anchor="middle" class="s">locationd Pose + CarState</text>
  <text x="154" y="393" text-anchor="middle" class="s">mapd OSM SD-Map geometry</text>
  <text x="154" y="415" text-anchor="middle" fill="#5ee0d6" font-size="11" font-weight="700">USB 3 Bulk (700 MB/s)</text>

  <rect class="box" x="310" y="308" width="286" height="126" rx="12"/>
  <text x="453" y="336" text-anchor="middle" class="h">Fast Vision-to-Path Policy</text>
  <text x="453" y="358" text-anchor="middle" class="s">• SparseWAM (1 front cam, TRT FP16)</text>
  <text x="453" y="377" text-anchor="middle" class="s">• Front-Adapted AutoE2E (79.9M, 10 Hz)</text>
  <text x="453" y="396" text-anchor="middle" class="s">• OR JetLink 880M RL Model (20 Hz)</text>
  <text x="453" y="418" text-anchor="middle" fill="#93c5fd" font-size="11" font-weight="700">Outputs waypoints &amp; curvature</text>

  <rect x="642" y="308" width="256" height="126" rx="14" fill="url(#shield)" filter="url(#glow)"/>
  <rect class="ring" x="642" y="308" width="256" height="126" rx="14"/>
  <text x="770" y="336" text-anchor="middle" class="h">TUM Frenetix Shield</text>
  <text x="770" y="357" text-anchor="middle" class="s" style="fill:#cbd5e1">8-Core Cortex-A78AE CPU · &lt;0.5 GB</text>
  <text x="770" y="376" text-anchor="middle" class="s" style="fill:#cbd5e1">Single-track kinematic feasibility</text>
  <text x="770" y="395" text-anchor="middle" class="s" style="fill:#cbd5e1">Wheelbase · Max κ · Lateral Jerk</text>
  <text x="770" y="418" text-anchor="middle" fill="#5ee0d6" font-size="11" font-weight="800">REJECTS INFEASIBLE SWERVES</text>

  <rect class="box" x="944" y="308" width="212" height="126" rx="12"/>
  <text x="1050" y="340" text-anchor="middle" class="h">Bounded Curvature</text>
  <text x="1050" y="362" text-anchor="middle" class="s">Validated lateral target</text>
  <text x="1050" y="381" text-anchor="middle" class="s">+ Desire flags over USB 3</text>
  <text x="1050" y="408" text-anchor="middle" fill="#f5b041" font-size="11" font-weight="700">Watchdog heartbeat</text>

  <!-- LANE 3 BOXES -->
  <rect class="box" x="44" y="528" width="236" height="84" rx="12"/>
  <text x="162" y="555" text-anchor="middle" class="h">plannerd / modeld Shim</text>
  <text x="162" y="575" text-anchor="middle" class="s">USB disconnect → TAKE CONTROL</text>
  <text x="162" y="593" text-anchor="middle" class="s">+ on-device small model fallback</text>

  <rect class="box" x="326" y="528" width="246" height="84" rx="12"/>
  <text x="449" y="555" text-anchor="middle" class="h">100 Hz controlsd + MADS</text>
  <text x="449" y="575" text-anchor="middle" class="s">Lateral-only steering authority</text>
  <text x="449" y="593" text-anchor="middle" class="s">Speed = Human Pedals / Stock ACC</text>

  <rect x="618" y="528" width="276" height="84" rx="12" fill="url(#panda)" stroke="#34d399" stroke-width="1.8"/>
  <text x="756" y="555" text-anchor="middle" class="h">Red Panda (opendbc/safety)</text>
  <text x="756" y="575" text-anchor="middle" class="s" style="fill:#bbf7d0">ISO 11270 / 15622 · 0.9 s / 1 m cap</text>
  <text x="756" y="593" text-anchor="middle" class="s" style="fill:#bbf7d0">Torque &amp; rate ceilings + IR DM active</text>

  <rect class="box" x="940" y="528" width="216" height="84" rx="12"/>
  <text x="1048" y="555" text-anchor="middle" class="h">CAN FD EPS Actuation</text>
  <text x="1048" y="575" text-anchor="middle" class="s">Vehicle steering bus (OBD-C)</text>
  <text x="1048" y="593" text-anchor="middle" class="s">Instant driver override always</text>

  <!-- Live lateral lane-centering trajectory preview strip -->
  <g transform="translate(44 634)">
    <rect width="1112" height="90" rx="14" fill="#091220" stroke="#22354f"/>
    <path d="M28 60 H1084" stroke="#2b3f5c" stroke-dasharray="12 12"/>
    <path d="M28 20 H1084" stroke="#2b3f5c" stroke-dasharray="12 12"/>
    <path d="M44 40 C240 40 380 44 540 36 S830 24 1060 32" fill="none" stroke="#a24bf5" stroke-width="2.6" stroke-opacity="0.7"/>
    <path d="M44 40 C240 40 380 42 540 38 S830 28 1060 34" fill="none" stroke="#34d399" stroke-width="3" stroke-dasharray="2 10" stroke-linecap="round"/>
    <g>
      <rect x="-15" y="-9" width="30" height="18" rx="5" fill="#5ee0d6"/>
      <rect x="6" y="-5.5" width="6" height="11" rx="2" fill="#091220" fill-opacity="0.6"/>
      <animateMotion dur="5s" repeatCount="indefinite" rotate="auto" path="M44 40 C240 40 380 42 540 38 S830 28 1060 34"/>
    </g>
    <text x="1092" y="80" text-anchor="end" class="s" style="font-size:11.5px"><tspan fill="#c4a5ff">━ Neural Proposal</tspan>   <tspan fill="#6ee7b7">┅ Frenetix + Panda Bounded Path</tspan></text>
  </g>
</svg>"""


def make_bar_chart(
    filename_title: str,
    eyebrow: str,
    heading: str,
    subheading: str,
    left_col_title: str,
    left_col_sub: str,
    left_max: float,
    left_ticks: list[tuple[float, str]],
    right_col_title: str,
    right_col_sub: str,
    right_max: float,
    right_ticks: list[tuple[float, str]],
    rows: list[dict],
    legend_items: list[tuple[str, str]],
    footnote: str,
) -> str:
    """Reusable auto_e2e-style dual-column animated horizontal bar chart (visible at t=0 + smooth re-sweep)."""
    bar_max_w = 248.0
    left_x = 276
    right_x = 648
    row_h = 52
    top_y = 204
    height = top_y + len(rows) * row_h + 76
    plot_bottom = top_y + len(rows) * row_h - 6

    clip_bars = []
    delay_css = []
    row_elems = []

    for i, r in enumerate(rows):
        y_center = top_y + i * row_h + 15
        y_bar = y_center - 9
        w1 = max(10.0, (r["v1"] / left_max) * bar_max_w)
        w2 = max(10.0, (r["v2"] / right_max) * bar_max_w)
        d1 = i * 0.08
        d2 = 0.14 + i * 0.08
        delay_css.append(f".a{i} {{ --d: -{w1:.2f}px; animation-delay: {d1:.2f}s; }}")
        delay_css.append(f".f{i} {{ --d: -{w2:.2f}px; animation-delay: {d2:.2f}s; }}")

        hi = r.get("highlight", False)
        warn = r.get("warn", False)
        fill_id = "url(#warn)" if warn else ("url(#brand)" if hi else "url(#slate)")
        txt_col = "#ffffff" if (hi or warn) else "#c7d2e4"
        label_col = "#ffffff" if (hi or warn) else "#d5dceb"

        if hi or warn:
            clip_bars.append(f'<clipPath id="ba{i}"><rect x="{left_x}" y="{y_bar:.1f}" width="{w1:.2f}" height="18" rx="9"/></clipPath>')
            clip_bars.append(f'<clipPath id="bf{i}"><rect x="{right_x}" y="{y_bar:.1f}" width="{w2:.2f}" height="18" rx="9"/></clipPath>')

        band_svg = ""
        if hi:
            band_svg = f"""
  <rect class="band" x="24" y="{y_center - 22}" width="952" height="44" rx="14" fill="url(#band)"/>
  <rect x="24" y="{y_center - 16}" width="3.5" height="32" rx="1.75" fill="url(#brand)"/>
  <circle class="ping" cx="48" cy="{y_center}" r="6.5" fill="none" stroke="#c084fc" stroke-width="1.6"/>
  <circle cx="48" cy="{y_center}" r="6" fill="url(#brand)"/>"""
        elif warn:
            band_svg = f"""
  <rect class="band" x="24" y="{y_center - 22}" width="952" height="44" rx="14" fill="url(#bandWarn)"/>
  <rect x="24" y="{y_center - 16}" width="3.5" height="32" rx="1.75" fill="url(#warn)"/>
  <circle class="ping" cx="48" cy="{y_center}" r="6.5" fill="none" stroke="#f472b6" stroke-width="1.6"/>
  <circle cx="48" cy="{y_center}" r="6" fill="url(#warn)"/>"""
        else:
            band_svg = f'\n  <circle cx="48" cy="{y_center}" r="4" fill="#3b4a66"/>'

        sub = r.get("sub", "")
        if sub:
            name_svg = f"""
  <text x="64" y="{y_center - 1}" fill="{label_col}" font-size="14" font-weight="{'800' if hi or warn else '700'}">{r['name']}</text>
  <text x="64" y="{y_center + 14}" fill="#9aa7bf" font-size="10.8" font-weight="600">{sub}</text>"""
        else:
            name_svg = f'\n  <text x="64" y="{y_center + 5}" fill="{label_col}" font-size="14" font-weight="{"800" if hi or warn else "700"}">{r["name"]}</text>'

        def bar_block(col_x: int, w: float, cls: str, val_str: str, clip_col: str, clip_bar: str) -> str:
            if hi or warn:
                return f"""
  <rect x="{col_x}" y="{y_bar:.1f}" width="{bar_max_w:.0f}" height="18" rx="9" fill="#ffffff" fill-opacity="0.045"/>
  <g clip-path="url(#{clip_col})">
    <g class="ride {cls}">
      <rect x="{col_x}" y="{y_bar:.1f}" width="{w:.2f}" height="18" rx="9" fill="{fill_id}" filter="url(#glow)"/>
      <g clip-path="url(#{clip_bar})"><rect class="sheen" x="{col_x - 70}" y="{y_bar:.1f}" width="70" height="18" fill="url(#sheen)"/></g>
    </g>
    <text class="fade num {cls}" x="{col_x + w + 10:.2f}" y="{y_center + 5}" fill="{txt_col}" font-size="13.5" font-weight="800">{val_str}</text>
  </g>"""
            return f"""
  <rect x="{col_x}" y="{y_bar:.1f}" width="{bar_max_w:.0f}" height="18" rx="9" fill="#ffffff" fill-opacity="0.045"/>
  <g clip-path="url(#{clip_col})">
    <rect class="ride {cls}" x="{col_x}" y="{y_bar:.1f}" width="{w:.2f}" height="18" rx="9" fill="{fill_id}"/>
    <text class="fade num {cls}" x="{col_x + w + 10:.2f}" y="{y_center + 5}" fill="{txt_col}" font-size="13.5" font-weight="700">{val_str}</text>
  </g>"""

        row_elems.append(
            band_svg
            + name_svg
            + bar_block(left_x, w1, f"a{i}", r["s1"], "clip-a", f"ba{i}")
            + bar_block(right_x, w2, f"f{i}", r["s2"], "clip-f", f"bf{i}")
        )

    def ticks_svg(base_x: int, vmax: float, ticks: list[tuple[float, str]]) -> str:
        out = []
        for idx, (val, lbl) in enumerate(ticks):
            tx = base_x + (val / vmax) * bar_max_w
            if idx == 0:
                out.append(f'<path d="M{tx:.1f} 182V{plot_bottom}" stroke="#ffffff" stroke-opacity="0.16"/>')
            else:
                out.append(f'<path d="M{tx:.1f} 182V{plot_bottom}" stroke="#ffffff" stroke-opacity="0.06" stroke-dasharray="2 5"/>')
            out.append(f'<text x="{tx:.1f}" y="{plot_bottom + 20}" fill="#6b7891" font-size="11.5" font-weight="600" text-anchor="middle" class="num">{lbl}</text>')
        return "\n  ".join(out)

    # Dedicated clean legend strip on its own line (y=132) so it NEVER collides with headings!
    legend_svg_parts = []
    lx = 36
    for grad_id, lbl in legend_items:
        legend_svg_parts.append(f'<rect x="{lx}" y="124" width="20" height="10" rx="5" fill="url(#{grad_id})"/>')
        legend_svg_parts.append(f'<text x="{lx + 28}" y="133" fill="#cbd5e1" font-size="12" font-weight="700">{lbl}</text>')
        lx += 36 + len(lbl) * 7.6 + 24

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{height}" viewBox="0 0 1000 {height}" role="img" aria-labelledby="title desc">
  <title id="title">{filename_title}</title>
  <desc id="desc">{heading} — {subheading}</desc>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#14102a"/><stop offset="0.55" stop-color="#101a2e"/><stop offset="1" stop-color="#0b2430"/></linearGradient>
    <linearGradient id="brand" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#a24bf5"/><stop offset="1" stop-color="#5ee0d6"/></linearGradient>
    <linearGradient id="warn" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ef4444"/><stop offset="1" stop-color="#f472b6"/></linearGradient>
    <linearGradient id="edge" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#a24bf5"/><stop offset="0.5" stop-color="#f472b6"/><stop offset="1" stop-color="#5ee0d6"/></linearGradient>
    <linearGradient id="slate" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#334063"/><stop offset="1" stop-color="#6f7fa3"/></linearGradient>
    <linearGradient id="band" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#a24bf5" stop-opacity="0.25"/><stop offset="0.65" stop-color="#5ee0d6" stop-opacity="0.08"/><stop offset="1" stop-color="#5ee0d6" stop-opacity="0"/></linearGradient>
    <linearGradient id="bandWarn" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ef4444" stop-opacity="0.22"/><stop offset="0.65" stop-color="#f472b6" stop-opacity="0.07"/><stop offset="1" stop-color="#f472b6" stop-opacity="0"/></linearGradient>
    <linearGradient id="sheen" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffffff" stop-opacity="0"/><stop offset="0.5" stop-color="#ffffff" stop-opacity="0.55"/><stop offset="1" stop-color="#ffffff" stop-opacity="0"/></linearGradient>
    <linearGradient id="shine" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffffff" stop-opacity="0"/><stop offset="0.5" stop-color="#ffffff" stop-opacity="0.06"/><stop offset="1" stop-color="#ffffff" stop-opacity="0"/></linearGradient>
    <radialGradient id="orbTeal" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#5ee0d6" stop-opacity="0.16"/><stop offset="1" stop-color="#5ee0d6" stop-opacity="0"/></radialGradient>
    <radialGradient id="orbPurple" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#a24bf5" stop-opacity="0.18"/><stop offset="1" stop-color="#a24bf5" stop-opacity="0"/></radialGradient>
    <filter id="glow" filterUnits="userSpaceOnUse" x="0" y="0" width="1000" height="{height}">
      <feGaussianBlur in="SourceGraphic" stdDeviation="5" result="blur"/>
      <feColorMatrix in="blur" type="matrix" values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 0.7 0" result="soft"/>
      <feMerge><feMergeNode in="soft"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <clipPath id="card"><rect x="2" y="2" width="996" height="{height - 4}" rx="22"/></clipPath>
    <clipPath id="clip-a"><rect x="{left_x}" y="174" width="356" height="{plot_bottom - 150}"/></clipPath>
    <clipPath id="clip-f"><rect x="{right_x}" y="174" width="340" height="{plot_bottom - 150}"/></clipPath>
    {"".join(clip_bars)}
    <style>
      .num {{ font-variant-numeric: tabular-nums; }}
      .ride {{ animation: ride 9.5s infinite both; }}
      .fade {{ animation: ride 9.5s infinite both, fade 9.5s infinite both; }}
      @keyframes ride {{
        0%, 72% {{ transform: translateX(0); animation-timing-function: cubic-bezier(.7, 0, .84, 0); }}
        80%, 84% {{ transform: translateX(var(--d)); animation-timing-function: cubic-bezier(.16, 1, .3, 1); }}
        100% {{ transform: translateX(0); }}
      }}
      @keyframes fade {{ 0%, 74% {{ opacity: 1; }} 80%, 85% {{ opacity: 0; }} 94%, 100% {{ opacity: 1; }} }}
      .sheen {{ animation: sheen 3.6s cubic-bezier(.45, 0, .25, 1) infinite; }}
      @keyframes sheen {{ 0% {{ transform: translateX(0); }} 70%, 100% {{ transform: translateX(340px); }} }}
      .band {{ animation: breathe 3.2s ease-in-out infinite; }}
      @keyframes breathe {{ 0%, 100% {{ opacity: .62; }} 50% {{ opacity: 1; }} }}
      .ping {{ animation: ping 2.4s ease-out infinite; transform-box: fill-box; transform-origin: center; }}
      @keyframes ping {{ 0% {{ transform: scale(1); opacity: .85; }} 100% {{ transform: scale(2.1); opacity: 0; }} }}
      .shine {{ animation: sweep 8s ease-in-out infinite; }}
      @keyframes sweep {{ 0% {{ transform: translateX(-460px); }} 55%, 100% {{ transform: translateX(1300px); }} }}
      .orb1 {{ animation: drift1 14s ease-in-out infinite alternate; }}
      .orb2 {{ animation: drift2 17s ease-in-out infinite alternate; }}
      @keyframes drift1 {{ to {{ transform: translate(-70px, 40px); }} }}
      @keyframes drift2 {{ to {{ transform: translate(90px, -50px); }} }}
      {" ".join(delay_css)}
      @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
    </style>
  </defs>
  <g font-family='{FONT}'>
  <rect x="2" y="2" width="996" height="{height - 4}" rx="22" fill="url(#bg)"/>
  <g clip-path="url(#card)">
    <circle class="orb1" cx="880" cy="70" r="220" fill="url(#orbTeal)"/>
    <circle class="orb2" cx="140" cy="{height - 60}" r="240" fill="url(#orbPurple)"/>
    <g class="shine"><rect x="0" y="0" width="340" height="{height}" fill="url(#shine)" transform="skewX(-18)"/></g>
  </g>
  <rect x="2" y="2" width="996" height="{height - 4}" rx="22" fill="none" stroke="url(#edge)" stroke-opacity="0.55" stroke-width="1.5"/>
  <text x="36" y="46" fill="#f472b6" font-size="12" font-weight="800" letter-spacing="2.8">{eyebrow}</text>
  <text x="36" y="82" fill="#ffffff" font-size="25" font-weight="800">{heading}</text>
  <text x="36" y="106" fill="#a9b6cc" font-size="13.5">{subheading}</text>

  {"".join(legend_svg_parts)}

  <text x="{left_x}" y="168" fill="#e2e8f0" font-size="14" font-weight="800">{left_col_title}<tspan dx="8" fill="#8b97ad" font-size="11.5" font-weight="600">{left_col_sub}</tspan></text>
  {ticks_svg(left_x, left_max, left_ticks)}
  <text x="{right_x}" y="168" fill="#e2e8f0" font-size="14" font-weight="800">{right_col_title}<tspan dx="8" fill="#8b97ad" font-size="11.5" font-weight="600">{right_col_sub}</tspan></text>
  {ticks_svg(right_x, right_max, right_ticks)}
  <path d="M36 178H968" stroke="#ffffff" stroke-opacity="0.08"/>
  {"".join(row_elems)}
  <text x="36" y="{height - 20}" fill="#7c8da8" font-size="11.5">{footnote}</text>
  </g>
</svg>"""


def make_single_bar_chart(
    filename_title: str,
    eyebrow: str,
    heading: str,
    subheading: str,
    vmax: float,
    ticks: list[tuple[float, str]],
    rows: list[dict],
    callout_title: str,
    callout_body: str,
) -> str:
    bar_x = 348
    bar_max_w = 468.0
    row_h = 44
    top_y = 164
    height = top_y + len(rows) * row_h + 104
    plot_bottom = top_y + len(rows) * row_h - 4

    clips = []
    delays = []
    elems = []
    for i, r in enumerate(rows):
        yc = top_y + i * row_h + 15
        yb = yc - 9
        w = max(10.0, (r["v"] / vmax) * bar_max_w)
        d = i * 0.07
        delays.append(f".b{i} {{ --d: -{w:.2f}px; animation-delay: {d:.2f}s; }}")
        hi = r.get("highlight", False)
        warn = r.get("warn", False)
        fill = "url(#warn)" if warn else ("url(#brand)" if hi else "url(#slate)")
        if hi or warn:
            clips.append(f'<clipPath id="cb{i}"><rect x="{bar_x}" y="{yb:.1f}" width="{w:.2f}" height="18" rx="9"/></clipPath>')
            band = "url(#bandWarn)" if warn else "url(#band)"
            stroke_c = "#f472b6" if warn else "#c084fc"
            elems.append(f"""
  <rect class="band" x="24" y="{yc - 19}" width="952" height="38" rx="12" fill="{band}"/>
  <rect x="24" y="{yc - 14}" width="3.5" height="28" rx="1.75" fill="{fill}"/>
  <circle class="ping" cx="46" cy="{yc}" r="5.5" fill="none" stroke="{stroke_c}" stroke-width="1.5"/>
  <circle cx="46" cy="{yc}" r="5" fill="{fill}"/>""")
        else:
            elems.append(f'\n  <circle cx="46" cy="{yc}" r="3.8" fill="#3b4a66"/>')

        elems.append(f'\n  <text x="62" y="{yc + 4.5}" fill="{"#ffffff" if (hi or warn) else "#d5dceb"}" font-size="13.5" font-weight="{"800" if (hi or warn) else "600"}">{r["name"]}</text>')
        elems.append(f'\n  <rect x="{bar_x}" y="{yb:.1f}" width="{bar_max_w:.0f}" height="18" rx="9" fill="#ffffff" fill-opacity="0.045"/>')
        if hi or warn:
            elems.append(f"""
  <g clip-path="url(#clip-main)">
    <g class="ride b{i}">
      <rect x="{bar_x}" y="{yb:.1f}" width="{w:.2f}" height="18" rx="9" fill="{fill}" filter="url(#glow)"/>
      <g clip-path="url(#cb{i})"><rect class="sheen" x="{bar_x - 80}" y="{yb:.1f}" width="80" height="18" fill="url(#sheen)"/></g>
    </g>
    <text class="fade num b{i}" x="{bar_x + w + 12:.2f}" y="{yc + 5}" fill="#ffffff" font-size="13" font-weight="800">{r["s"]}</text>
  </g>""")
        else:
            elems.append(f"""
  <g clip-path="url(#clip-main)">
    <rect class="ride b{i}" x="{bar_x}" y="{yb:.1f}" width="{w:.2f}" height="18" rx="9" fill="{fill}"/>
    <text class="fade num b{i}" x="{bar_x + w + 12:.2f}" y="{yc + 5}" fill="#c7d2e4" font-size="13" font-weight="700">{r["s"]}</text>
  </g>""")

    ticks_svg = []
    for idx, (val, lbl) in enumerate(ticks):
        tx = bar_x + (val / vmax) * bar_max_w
        if idx == 0:
            ticks_svg.append(f'<path d="M{tx:.1f} 148V{plot_bottom}" stroke="#ffffff" stroke-opacity="0.16"/>')
        else:
            ticks_svg.append(f'<path d="M{tx:.1f} 148V{plot_bottom}" stroke="#ffffff" stroke-opacity="0.06" stroke-dasharray="2 5"/>')
        ticks_svg.append(f'<text x="{tx:.1f}" y="{plot_bottom + 18}" fill="#6b7891" font-size="11.5" font-weight="600" text-anchor="middle" class="num">{lbl}</text>')

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{height}" viewBox="0 0 1000 {height}" role="img" aria-labelledby="title desc">
  <title id="title">{filename_title}</title>
  <desc id="desc">{heading} — {subheading}</desc>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#14102a"/><stop offset="0.55" stop-color="#101a2e"/><stop offset="1" stop-color="#0b2430"/></linearGradient>
    <linearGradient id="brand" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#a24bf5"/><stop offset="1" stop-color="#5ee0d6"/></linearGradient>
    <linearGradient id="warn" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ef4444"/><stop offset="1" stop-color="#f59e0b"/></linearGradient>
    <linearGradient id="edge" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#a24bf5"/><stop offset="0.5" stop-color="#f472b6"/><stop offset="1" stop-color="#5ee0d6"/></linearGradient>
    <linearGradient id="slate" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#334063"/><stop offset="1" stop-color="#6f7fa3"/></linearGradient>
    <linearGradient id="band" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#a24bf5" stop-opacity="0.22"/><stop offset="0.7" stop-color="#5ee0d6" stop-opacity="0.07"/><stop offset="1" stop-color="#5ee0d6" stop-opacity="0"/></linearGradient>
    <linearGradient id="bandWarn" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ef4444" stop-opacity="0.22"/><stop offset="0.7" stop-color="#f59e0b" stop-opacity="0.06"/><stop offset="1" stop-color="#f59e0b" stop-opacity="0"/></linearGradient>
    <linearGradient id="sheen" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffffff" stop-opacity="0"/><stop offset="0.5" stop-color="#ffffff" stop-opacity="0.55"/><stop offset="1" stop-color="#ffffff" stop-opacity="0"/></linearGradient>
    <radialGradient id="orbTeal" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#5ee0d6" stop-opacity="0.16"/><stop offset="1" stop-color="#5ee0d6" stop-opacity="0"/></radialGradient>
    <radialGradient id="orbPurple" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#a24bf5" stop-opacity="0.18"/><stop offset="1" stop-color="#a24bf5" stop-opacity="0"/></radialGradient>
    <filter id="glow" filterUnits="userSpaceOnUse" x="0" y="0" width="1000" height="{height}">
      <feGaussianBlur in="SourceGraphic" stdDeviation="5" result="blur"/>
      <feColorMatrix in="blur" type="matrix" values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 0.7 0" result="soft"/>
      <feMerge><feMergeNode in="soft"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <clipPath id="card"><rect x="2" y="2" width="996" height="{height - 4}" rx="22"/></clipPath>
    <clipPath id="clip-main"><rect x="{bar_x}" y="140" width="635" height="{plot_bottom - 130}"/></clipPath>
    {"".join(clips)}
    <style>
      .num {{ font-variant-numeric: tabular-nums; }}
      .ride {{ animation: ride 9.5s infinite both; }}
      .fade {{ animation: ride 9.5s infinite both, fade 9.5s infinite both; }}
      @keyframes ride {{
        0%, 72% {{ transform: translateX(0); animation-timing-function: cubic-bezier(.7, 0, .84, 0); }}
        80%, 84% {{ transform: translateX(var(--d)); animation-timing-function: cubic-bezier(.16, 1, .3, 1); }}
        100% {{ transform: translateX(0); }}
      }}
      @keyframes fade {{ 0%, 74% {{ opacity: 1; }} 80%, 85% {{ opacity: 0; }} 94%, 100% {{ opacity: 1; }} }}
      .sheen {{ animation: sheen 3.6s cubic-bezier(.45, 0, .25, 1) infinite; }}
      @keyframes sheen {{ 0% {{ transform: translateX(0); }} 70%, 100% {{ transform: translateX(540px); }} }}
      .band {{ animation: breathe 3.2s ease-in-out infinite; }}
      @keyframes breathe {{ 0%, 100% {{ opacity: .62; }} 50% {{ opacity: 1; }} }}
      .ping {{ animation: ping 2.4s ease-out infinite; transform-box: fill-box; transform-origin: center; }}
      @keyframes ping {{ 0% {{ transform: scale(1); opacity: .85; }} 100% {{ transform: scale(2.1); opacity: 0; }} }}
      .orb1 {{ animation: drift1 14s ease-in-out infinite alternate; }}
      .orb2 {{ animation: drift2 17s ease-in-out infinite alternate; }}
      @keyframes drift1 {{ to {{ transform: translate(-70px, 40px); }} }}
      @keyframes drift2 {{ to {{ transform: translate(90px, -50px); }} }}
      {" ".join(delays)}
      @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
    </style>
  </defs>
  <g font-family='{FONT}'>
  <rect x="2" y="2" width="996" height="{height - 4}" rx="22" fill="url(#bg)"/>
  <g clip-path="url(#card)">
    <circle class="orb1" cx="880" cy="70" r="220" fill="url(#orbTeal)"/>
    <circle class="orb2" cx="140" cy="{height - 60}" r="240" fill="url(#orbPurple)"/>
  </g>
  <rect x="2" y="2" width="996" height="{height - 4}" rx="22" fill="none" stroke="url(#edge)" stroke-opacity="0.55" stroke-width="1.5"/>
  <text x="36" y="46" fill="#5ee0d6" font-size="12" font-weight="800" letter-spacing="2.8">{eyebrow}</text>
  <text x="36" y="82" fill="#ffffff" font-size="25" font-weight="800">{heading}</text>
  <text x="36" y="107" fill="#a9b6cc" font-size="13.5">{subheading}</text>
  <path d="M36 134H964" stroke="#ffffff" stroke-opacity="0.08"/>
  {"".join(ticks_svg)}
  {"".join(elems)}
  <rect x="36" y="{height - 66}" width="928" height="44" rx="12" fill="#ef4444" fill-opacity="0.11" stroke="#f472b6" stroke-opacity="0.4"/>
  <text x="54" y="{height - 39}" fill="#fda4af" font-size="12.2" font-weight="800">{callout_title}<tspan dx="8" fill="#e2e8f0" font-weight="500">{callout_body}</tspan></text>
  </g>
</svg>"""


def make_4_safety_gates() -> str:
    # Each arrow connector is its own <path> so marker-end renders cleanly on ALL 3 transitions!
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="334" viewBox="0 0 1200 334" role="img" aria-labelledby="title desc">
  <title id="title">Mandatory 4-Gate Pre-Road Validation &amp; ISO 11270 Safety Protocol</title>
  <desc id="desc">Sequential safety gates required before any custom driving model or Jetson bridge touches a public road: Gate 1 Offline Shadow Replay, Gate 2 Closed-Loop Simulation, Gate 3 On-Car Shadow Telemetry, Gate 4 Empty-Lot Hardware Fail-Safe Drill under 1.0 second.</desc>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0e0c21"/><stop offset="1" stop-color="#071d26"/></linearGradient>
    <linearGradient id="brand" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#a24bf5"/><stop offset="0.5" stop-color="#5ee0d6"/><stop offset="1" stop-color="#34d399"/></linearGradient>
    <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#ffffff" stroke-opacity="0.035"/></pattern>
    <marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#5ee0d6"/></marker>
    <style>
      text {{ font-family: {FONT}; }}
      .h {{ fill: #ffffff; font-size: 16px; font-weight: 800; }}
      .s {{ fill: #9aa7bf; font-size: 12px; }}
      .wire {{ fill: none; stroke: #2c4a5e; stroke-width: 2.6; }}
      .flow {{ fill: none; stroke: url(#brand); stroke-width: 3; stroke-linecap: round; stroke-dasharray: 5 20; animation: flow 1.6s linear infinite; }}
      .p1 {{ animation: glow 4.8s ease-in-out infinite; }}
      .p2 {{ animation: glow 4.8s ease-in-out infinite; animation-delay: 1.2s; }}
      .p3 {{ animation: glow 4.8s ease-in-out infinite; animation-delay: 2.4s; }}
      .p4 {{ animation: glow 4.8s ease-in-out infinite; animation-delay: 3.6s; }}
      @keyframes flow {{ to {{ stroke-dashoffset: -50; }} }}
      @keyframes glow {{ 0%, 60%, 100% {{ stroke-opacity: 0.45; }} 25% {{ stroke-opacity: 1; }} }}
      @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
    </style>
  </defs>

  <rect width="1200" height="334" rx="22" fill="url(#bg)"/>
  <rect width="1200" height="334" rx="22" fill="url(#grid)"/>
  <rect x="1" y="1" width="1198" height="332" rx="21" fill="none" stroke="url(#brand)" stroke-opacity="0.5" stroke-width="1.8"/>

  <text x="36" y="44" fill="#34d399" font-size="12" font-weight="800" letter-spacing="2.6">MANDATORY PRE-ROAD SAFETY PROTOCOL · ISO 11270 / MADS</text>
  <text x="36" y="76" fill="#ffffff" font-size="24" font-weight="800">Four Sequential Gates Before Public-Road Actuation</text>

  <!-- Separate connector paths so every transition renders an arrowhead -->
  <path class="wire" d="M276 196H316" marker-end="url(#ah)"/>
  <path class="wire" d="M562 196H602" marker-end="url(#ah)"/>
  <path class="wire" d="M848 196H888" marker-end="url(#ah)"/>
  <path class="flow" d="M276 196H312M562 196H598M848 196H884"/>

  <g transform="translate(36 108)">
    <rect width="240" height="178" rx="16" fill="#131932" stroke="#a24bf5" stroke-width="2" class="p1"/>
    <rect x="16" y="16" width="76" height="22" rx="11" fill="#a24bf5" fill-opacity="0.22"/>
    <text x="54" y="31" text-anchor="middle" fill="#d8b4fe" font-size="11" font-weight="800">GATE 01</text>
    <text x="16" y="66" class="h">Offline Shadow Replay</text>
    <text x="16" y="90" class="s">Held-out rlog.zst + HEVC</text>
    <text x="16" y="109" class="s">compare_models.py 1s/2s lat</text>
    <text x="16" y="128" class="s">Zero NaN / curvature spikes</text>
    <text x="16" y="158" fill="#c084fc" font-size="11" font-weight="700">Workstation / Laptop</text>
  </g>

  <g transform="translate(322 108)">
    <rect width="240" height="178" rx="16" fill="#111d34" stroke="#60a5fa" stroke-width="2" class="p2"/>
    <rect x="16" y="16" width="76" height="22" rx="11" fill="#60a5fa" fill-opacity="0.22"/>
    <text x="54" y="31" text-anchor="middle" fill="#bfdbfe" font-size="11" font-weight="800">GATE 02</text>
    <text x="16" y="66" class="h">Closed-Loop Sim</text>
    <text x="16" y="90" class="s">CARLA · CommonRoad</text>
    <text x="16" y="109" class="s">NVIDIA AlpaSim / Chrono</text>
    <text x="16" y="128" class="s">Closes 9–68% turn-gap risk</text>
    <text x="16" y="158" fill="#93c5fd" font-size="11" font-weight="700">Covariate-Shift Recovery</text>
  </g>

  <g transform="translate(608 108)">
    <rect width="240" height="178" rx="16" fill="#0e2230" stroke="#5ee0d6" stroke-width="2" class="p3"/>
    <rect x="16" y="16" width="76" height="22" rx="11" fill="#5ee0d6" fill-opacity="0.22"/>
    <text x="54" y="31" text-anchor="middle" fill="#99f6e4" font-size="11" font-weight="800">GATE 03</text>
    <text x="16" y="66" class="h">On-Car Shadow Log</text>
    <text x="16" y="90" class="s">Jetson read-only on USB 3</text>
    <text x="16" y="109" class="s">Log p99 latency &amp; USB drops</text>
    <text x="16" y="128" class="s">Verify 40W vs 25W thermals</text>
    <text x="16" y="158" fill="#5ee0d6" font-size="11" font-weight="700">Frenetix Rejection Audit</text>
  </g>

  <g transform="translate(894 108)">
    <rect width="270" height="178" rx="16" fill="#0d2922" stroke="#34d399" stroke-width="2.2" class="p4"/>
    <rect x="16" y="16" width="76" height="22" rx="11" fill="#34d399" fill-opacity="0.22"/>
    <text x="54" y="31" text-anchor="middle" fill="#bbf7d0" font-size="11" font-weight="800">GATE 04</text>
    <text x="16" y="66" class="h">Hardware Fail-Safe Drill</text>
    <text x="16" y="90" class="s">Unmodified opendbc/safety/</text>
    <text x="16" y="109" class="s">Unplug USB 3 in empty lot</text>
    <text x="16" y="128" class="s">TAKE CONTROL + fallback &lt;1.0 s</text>
    <text x="16" y="158" fill="#6ee7b7" font-size="11" font-weight="800">MADS Lateral-Only Cleared</text>
  </g>

  <text x="36" y="314" fill="#7c8da8" font-size="11.5">Never skip closed-loop testing: models scoring 88.6–91.7 EPDMS open-loop drop to 9–68% turn survival closed-loop.</text>
</svg>"""


def make_offroad_traversability() -> str:
    # NOTE: Outer <g transform="translate(...)"> separates layout from inner <g class="kpi"> CSS animation!
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="476" viewBox="0 0 1000 476" role="img" aria-labelledby="title desc">
  <title id="title">Off-Road Foundation &amp; VLM-Hybrid Traversability Gains (2025–2026)</title>
  <desc id="desc">PIVOT raises mixed-terrain autonomy from 59.6% to 97.0% overall, 12.3% to 100% in grass, and 22.7% to 92.6% in woods compared to geometry-only baselines, alongside Velociraptor (-57% interventions), MAT (-75% detours), Verti-WM (23.6x RL speedup), and PTv3+PPT (82.0% 3D mIoU).</desc>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#120f26"/><stop offset="1" stop-color="#082128"/></linearGradient>
    <linearGradient id="brand" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#a24bf5"/><stop offset="1" stop-color="#5ee0d6"/></linearGradient>
    <linearGradient id="slate" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#334063"/><stop offset="1" stop-color="#64748b"/></linearGradient>
    <filter id="glow" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
    <clipPath id="clip-p"><rect x="210" y="130" width="760" height="190"/></clipPath>
    <style>
      text {{ font-family: {FONT}; }}
      .num {{ font-variant-numeric: tabular-nums; }}
      .ride {{ animation: ride 9.5s infinite both; }}
      .fade {{ animation: ride 9.5s infinite both, fade 9.5s infinite both; }}
      @keyframes ride {{ 0%, 72% {{ transform: translateX(0); animation-timing-function: cubic-bezier(.7,0,.84,0); }} 80%, 84% {{ transform: translateX(var(--d)); animation-timing-function: cubic-bezier(.16,1,.3,1); }} 100% {{ transform: translateX(0); }} }}
      @keyframes fade {{ 0%, 74% {{ opacity: 1; }} 80%, 85% {{ opacity: 0; }} 94%, 100% {{ opacity: 1; }} }}
      .g1 {{ --d: -562px; animation-delay: 0.00s; }} .b1 {{ --d: -345px; animation-delay: 0.08s; }}
      .g2 {{ --d: -580px; animation-delay: 0.16s; }} .b2 {{ --d: -71px; animation-delay: 0.24s; }}
      .g3 {{ --d: -537px; animation-delay: 0.32s; }} .b3 {{ --d: -132px; animation-delay: 0.40s; }}
      .kpi {{ animation: rise 5.5s ease-in-out infinite; }}
      .k2 {{ animation-delay: -1.4s; }} .k3 {{ animation-delay: -2.8s; }} .k4 {{ animation-delay: -4.2s; }}
      @keyframes rise {{ 0%, 100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-4px); }} }}
      @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
    </style>
  </defs>

  <rect x="2" y="2" width="996" height="472" rx="22" fill="url(#bg)" stroke="url(#brand)" stroke-opacity="0.5" stroke-width="1.6"/>
  <text x="36" y="44" fill="#5ee0d6" font-size="12" font-weight="800" letter-spacing="2.6">OFF-ROAD TRAVERSABILITY · PIVOT HYBRID VS. GEOMETRY-ONLY (SEPT 2026)</text>
  <text x="36" y="78" fill="#ffffff" font-size="24" font-weight="800">Physically Grounded VLM + Classical Planning</text>
  <text x="36" y="102" fill="#9aa7bf" font-size="13.5">Autonomy rate (%) across unstructured terrains; eliminates all 8 geometry-only false-positive stops.</text>

  <rect x="640" y="64" width="18" height="10" rx="5" fill="url(#brand)"/>
  <text x="666" y="73" fill="#ffffff" font-size="12" font-weight="700">PIVOT (VLM + C-BIT*)</text>
  <rect x="826" y="64" width="18" height="10" rx="5" fill="url(#slate)"/>
  <text x="852" y="73" fill="#9aa7bf" font-size="12" font-weight="600">Geometry-Only</text>

  <text x="36" y="160" fill="#ffffff" font-size="14.5" font-weight="700">Overall Mixed</text>
  <text x="36" y="176" fill="#8b97ad" font-size="11">+37.4 pts autonomy</text>
  <rect x="210" y="142" width="580" height="15" rx="7.5" fill="#ffffff" fill-opacity="0.05"/>
  <rect x="210" y="162" width="580" height="15" rx="7.5" fill="#ffffff" fill-opacity="0.04"/>
  <g clip-path="url(#clip-p)">
    <rect class="ride g1" x="210" y="142" width="562.6" height="15" rx="7.5" fill="url(#brand)" filter="url(#glow)"/>
    <text class="fade num g1" x="784" y="154" fill="#ffffff" font-size="13.5" font-weight="800">97.0%</text>
    <rect class="ride b1" x="210" y="162" width="345.7" height="15" rx="7.5" fill="url(#slate)"/>
    <text class="fade num b1" x="566" y="174" fill="#9aa7bf" font-size="12.5" font-weight="700">59.6%</text>
  </g>

  <text x="36" y="220" fill="#ffffff" font-size="14.5" font-weight="700">Tall Grass</text>
  <text x="36" y="236" fill="#8b97ad" font-size="11">Compressible foliage</text>
  <rect x="210" y="202" width="580" height="15" rx="7.5" fill="#ffffff" fill-opacity="0.05"/>
  <rect x="210" y="222" width="580" height="15" rx="7.5" fill="#ffffff" fill-opacity="0.04"/>
  <g clip-path="url(#clip-p)">
    <rect class="ride g2" x="210" y="202" width="580.0" height="15" rx="7.5" fill="url(#brand)" filter="url(#glow)"/>
    <text class="fade num g2" x="802" y="214" fill="#ffffff" font-size="13.5" font-weight="800">100.0%</text>
    <rect class="ride b2" x="210" y="222" width="71.3" height="15" rx="7.5" fill="url(#slate)"/>
    <text class="fade num b2" x="292" y="234" fill="#9aa7bf" font-size="12.5" font-weight="700">12.3%</text>
  </g>

  <text x="36" y="280" fill="#ffffff" font-size="14.5" font-weight="700">Dense Woods</text>
  <text x="36" y="296" fill="#8b97ad" font-size="11">Canopy + brush</text>
  <rect x="210" y="262" width="580" height="15" rx="7.5" fill="#ffffff" fill-opacity="0.05"/>
  <rect x="210" y="282" width="580" height="15" rx="7.5" fill="#ffffff" fill-opacity="0.04"/>
  <g clip-path="url(#clip-p)">
    <rect class="ride g3" x="210" y="262" width="537.1" height="15" rx="7.5" fill="url(#brand)" filter="url(#glow)"/>
    <text class="fade num g3" x="758" y="274" fill="#ffffff" font-size="13.5" font-weight="800">92.6%</text>
    <rect class="ride b3" x="210" y="282" width="131.7" height="15" rx="7.5" fill="url(#slate)"/>
    <text class="fade num b3" x="352" y="294" fill="#9aa7bf" font-size="12.5" font-weight="700">22.7%</text>
  </g>

  <!-- 4 Companion Off-Road Breakthrough KPI Cards (outer translate + inner animated group!) -->
  <g transform="translate(36 338)">
    <g><g class="kpi">
      <rect width="218" height="108" rx="14" fill="#161433" stroke="#a24bf5" stroke-opacity="0.45"/>
      <text x="16" y="34" fill="#c084fc" font-size="26" font-weight="900">−57%</text>
      <text x="16" y="56" fill="#ffffff" font-size="13" font-weight="700">CMU Velociraptor</text>
      <text x="16" y="75" fill="#9aa7bf" font-size="11">Fewer interventions via</text>
      <text x="16" y="90" fill="#9aa7bf" font-size="11">frozen DINOv2 3D voxels</text>
    </g></g>
    <g transform="translate(236 0)"><g class="kpi k2">
      <rect width="218" height="108" rx="14" fill="#102038" stroke="#60a5fa" stroke-opacity="0.45"/>
      <text x="16" y="34" fill="#93c5fd" font-size="26" font-weight="900">−75%</text>
      <text x="16" y="56" fill="#ffffff" font-size="13" font-weight="700">MAT (RSS 2026)</text>
      <text x="16" y="75" fill="#9aa7bf" font-size="11">Path detours via velocity-</text>
      <text x="16" y="90" fill="#9aa7bf" font-size="11">conditioned Gaussian costs</text>
    </g></g>
    <g transform="translate(472 0)"><g class="kpi k3">
      <rect width="218" height="108" rx="14" fill="#0d262c" stroke="#5ee0d6" stroke-opacity="0.45"/>
      <text x="16" y="34" fill="#5ee0d6" font-size="26" font-weight="900">23.6×</text>
      <text x="16" y="56" fill="#ffffff" font-size="13" font-weight="700">GMU Verti-WM</text>
      <text x="16" y="75" fill="#9aa7bf" font-size="11">Faster RL training on</text>
      <text x="16" y="90" fill="#9aa7bf" font-size="11">Verti-Bench boulder worlds</text>
    </g></g>
    <g transform="translate(708 0)"><g class="kpi k4">
      <rect width="220" height="108" rx="14" fill="#0d2922" stroke="#34d399" stroke-opacity="0.45"/>
      <text x="16" y="34" fill="#6ee7b7" font-size="26" font-weight="900">82.0%</text>
      <text x="16" y="56" fill="#ffffff" font-size="13" font-weight="700">PTv3 + PPT (GOOSE 3D)</text>
      <text x="16" y="75" fill="#9aa7bf" font-size="11">Multi-platform 3D LiDAR</text>
      <text x="16" y="90" fill="#9aa7bf" font-size="11">mIoU (+22.59% on ALICE)</text>
    </g></g>
  </g>
</svg>"""


def main() -> None:
    print("Generating polished animated GitHub SVGs...")

    write_svg(MEDIA_README / "hero.svg", make_hero())
    write_svg(MEDIA_README / "pillars.svg", make_pillars())
    write_svg(MEDIA_README / "stats.svg", make_stats())
    write_svg(MEDIA_README / "footer.svg", make_footer())
    write_svg(MEDIA_README / "section-01-architecture.svg", make_section("01", "Domains &amp; Architectures", "On-road dual-loop, 250+ km/h racing, and degraded off-road stacks", "#a24bf5", 422))
    write_svg(MEDIA_README / "section-02-benchmarks.svg", make_section("02", "Benchmarks &amp; Physics", "Compute limits, VLA latency reality, and outdoor perception", "#5ee0d6", 398))
    write_svg(MEDIA_README / "section-03-safety.svg", make_section("03", "Safety &amp; Training", "Mandatory 4-gate validation, NR-RFT, and 2024–2026 research pack", "#34d399", 336))
    write_svg(MEDIA_README / "section-04-catalog.svg", make_section("04", "Skill Catalog", "17 progressive-disclosure skills across 7 tracks", "#60a5fa", 254))
    write_svg(MEDIA_README / "section-05-quickstart.svg", make_section("05", "30-Second Setup", "Install once for Google Antigravity, Claude Code, or Gemini CLI", "#f472b6", 292))

    write_svg(MEDIA_CHARTS / "arch-dual-loop-comma4.svg", make_dual_loop_arch())
    write_svg(MEDIA_CHARTS / "flow-4-safety-gates.svg", make_4_safety_gates())

    write_svg(
        MEDIA_CHARTS / "compare-hardware-compute.svg",
        make_bar_chart(
            filename_title="Edge Compute Comparison: Comma Four vs Orin Nano vs Orin NX 16GB vs Chestnut eGPU",
            eyebrow="HARDWARE REALITY CHECK · EDGE COMPUTE COMPARISON",
            heading="Memory Capacity &amp; Bandwidth Bottlenecks",
            subheading="Orin NX 16GB doubles VRAM over Nano/Chestnut for dual-loop VLM + TensorRT; 40W fanless derates to 35 °C.",
            left_col_title="Memory Capacity",
            left_col_sub="unified / VRAM (GB)",
            left_max=20.0,
            left_ticks=[(0, "0"), (4, "4"), (8, "8"), (12, "12"), (16, "16 GB")],
            right_col_title="Memory Bandwidth",
            right_col_sub="peak internal (GB/s)",
            right_max=320.0,
            right_ticks=[(0, "0"), (80, "80"), (160, "160"), (240, "240"), (320, "320 GB/s")],
            rows=[
                {"name": "Jetson Orin NX 16GB", "sub": "157 TOPS · 2× DLA · HW H.265/AV1", "v1": 16.0, "s1": "16 GB", "v2": 102.4, "s2": "102.4 GB/s", "highlight": True},
                {"name": "Chestnut eGPU (RX 9060)", "sub": "AMD tinygrad only · $899 kit", "v1": 8.0, "s1": "8 GB", "v2": 288.0, "s2": "288 GB/s"},
                {"name": "Jetson Orin Nano Super", "sub": "67 TOPS · NO HW video encoder", "v1": 8.0, "s1": "8 GB", "v2": 102.0, "s2": "~102 GB/s"},
                {"name": "Comma Four (SD845 MAX)", "sub": "Standalone · tinygrad + ISP", "v1": 4.0, "s1": "Mobile*", "v2": 29.9, "s2": "29.9 GB/s"},
            ],
            legend_items=[("brand", "Recommended Dual-Loop Research Host"), ("slate", "Alternative Edge Hardware")],
            footnote="*Comma four exact RAM is undisclosed on comma.ai specs; bar reflects mobile LPDDR ceiling (external compute required for VLMs).",
        ),
    )

    write_svg(
        MEDIA_CHARTS / "chart-vla-latency-blind-distance.svg",
        make_bar_chart(
            filename_title="Inference Latency vs Blind Forward Travel at 250 km/h",
            eyebrow="REAL-TIME PHYSICS · WHY VLAs CANNOT DRIVE THE 50–100 Hz LOOP",
            heading="Perception &amp; VLA Latency vs. Blind Travel @ 250 km/h",
            subheading="At 250 km/h (69.4 m/s), even FlashDrive-accelerated Alpamayo-1.5 (151 ms) travels 10.5 m blind.",
            left_col_title="Inference Latency",
            left_col_sub="ms per pass (lower = safer)",
            left_max=760.0,
            left_ticks=[(0, "0"), (200, "200"), (400, "400"), (600, "600"), (760, "760 ms")],
            right_col_title="Blind Travel @ 250 km/h",
            right_col_sub="metres @ 69.4 m/s",
            right_max=55.0,
            right_ticks=[(0, "0"), (15, "15"), (30, "30"), (45, "45"), (55, "55 m")],
            rows=[
                {"name": "BME FRT Cone Classifier", "sub": "FSD LiDAR RF (98.33% F1)", "v1": 3.13, "s1": "3.1 ms", "v2": 0.22, "s2": "0.22 m", "highlight": True},
                {"name": "UNIMORE 7-Cam tkDNN", "sub": "A2RL batched RTX 6000 Ada", "v1": 4.5, "s1": "4.5 ms", "v2": 0.31, "s2": "0.31 m", "highlight": True},
                {"name": "AutoE2E Reactive (79.9M)", "sub": "~76 FPS on RTX 5080 (SwinV2-T)", "v1": 13.2, "s1": "13.2 ms", "v2": 0.92, "s2": "0.92 m", "highlight": True},
                {"name": "TUM Pruned PointRCNN", "sub": "A2RL 4,000-pt 200 m tracker", "v1": 19.8, "s1": "19.8 ms", "v2": 1.38, "s2": "1.38 m"},
                {"name": "Alpamayo-1.5 + FlashDrive", "sub": "4.7× speedup · RTX PRO 6000", "v1": 151.0, "s1": "151 ms", "v2": 10.49, "s2": "10.5 m", "warn": True},
                {"name": "SparseWAM (PyTorch ref)", "sub": "1 front cam (convert to TRT)", "v1": 164.0, "s1": "164 ms", "v2": 11.39, "s2": "11.4 m"},
                {"name": "Alpamayo-R1 + FlashDrive", "sub": "3.9× speedup · 10B VLA", "v1": 211.0, "s1": "211 ms", "v2": 14.65, "s2": "14.7 m", "warn": True},
                {"name": "Alpamayo-1.5 Unoptimized", "sub": "10B VLA · offline teacher only", "v1": 717.0, "s1": "717 ms", "v2": 49.79, "s2": "49.8 m", "warn": True},
            ],
            legend_items=[("brand", "Sub-20 ms Control Safe"), ("slate", "Baseline / Needs TRT"), ("warn", "Too Slow for 50–100 Hz Loop")],
            footnote="Rule: Keep fast control ≤20 ms (10–100 Hz) and confine VLAs to 0.5–1 Hz gated Desire / AutoMoT strategy or offline auto-labeling.",
        ),
    )

    write_svg(
        MEDIA_CHARTS / "chart-goose-2d-backbones.svg",
        make_single_bar_chart(
            filename_title="ICRA 2026 GOOSE 2D Fine-Grained Outdoor Segmentation Benchmark",
            eyebrow="OFF-ROAD PERCEPTION · ICRA 2026 GOOSE 2D FGSS (56 FINE / 11 COARSE CLASSES)",
            heading="Self-Supervised Vision Foundation Models Dominate Outdoors",
            subheading="Pretraining recipe (DINOv3, SigLIP2) beats raw ImageNet-22k parameter scaling (3.0B SwinV2-Giant).",
            vmax=85.0,
            ticks=[(0, "0%"), (20, "20%"), (40, "40%"), (60, "60%"), (80, "80% mIoU")],
            rows=[
                {"name": "HFUT-LION Ensemble (DINOv3+SigLIP2)", "v": 75.40, "s": "75.40% test", "highlight": True},
                {"name": "DINOv3 ViT-H+ (840M, Mask2Former)", "v": 74.68, "s": "74.68%", "highlight": True},
                {"name": "SigLIP2-Giant (1.87B, Mask2Former)", "v": 72.90, "s": "72.90%"},
                {"name": "MIP Lab DINOv3-L + Coarse [CLS]", "v": 71.20, "s": "71.20% dev", "highlight": True},
                {"name": "DINOv3-ConvNeXt-L (only 200M!)", "v": 70.40, "s": "70.40%"},
                {"name": "GOOSE-M2F (Swin-L + Tiled TTA)", "v": 70.08, "s": "70.08% test"},
                {"name": "SwinV2-Giant (3.0B, ImageNet-22k)", "v": 66.05, "s": "66.05%"},
                {"name": "Water Class IoU (Even #1 Ensemble)", "v": 57.98, "s": "57.98% BLIND SPOT", "warn": True},
                {"name": "Official SegFormer Baseline", "v": 29.22, "s": "29.22%"},
            ],
            callout_title="PURE-VISION BLIND SPOT:",
            callout_body="Water drops to 57.98% IoU (33.9% in GOOSE-M2F) &amp; moss/tree-root ~0% → Anchor uptime on 4D imaging radar + thermal IR.",
        ),
    )

    write_svg(MEDIA_CHARTS / "chart-offroad-traversability.svg", make_offroad_traversability())

    print("All 15 polished animated SVGs generated and XML-validated successfully!")


if __name__ == "__main__":
    main()
