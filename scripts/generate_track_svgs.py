#!/usr/bin/env python3
"""
Generate the 7 educational animated track & concept SVGs under Media/tracks/
and invoke scripts/generate_svgs.py so all 22 animated SVGs are built and
XML-validated from one deterministic pipeline.
"""

import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MEDIA_TRACKS = ROOT / "Media" / "tracks"
MEDIA_CHARTS = ROOT / "Media" / "charts"
MEDIA_TRACKS.mkdir(parents=True, exist_ok=True)
MEDIA_CHARTS.mkdir(parents=True, exist_ok=True)

FONT = '-apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif'


def write_svg(path: Path, content: str) -> None:
    content = content.strip() + "\n"
    ET.fromstring(content)
    path.write_text(content, encoding="utf-8")
    print(f"  [OK] {path.relative_to(ROOT)} ({len(content):,} bytes)")


def make_track_racing_apex() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="300" viewBox="0 0 1100 300" role="img" aria-labelledby="title desc">
  <title id="title">Autonomous Racing Track: Wheel-to-Wheel Apex Overtake &amp; 45 Hz Perception</title>
  <desc id="desc">Animated Formula circuit illustrating an autonomous ego racecar overtaking an opponent through an S-curve apex with a 45 Hz TUM SPARK keypoint cone, 4.5 ms UNIMORE 7-camera tkDNN fusion, and rear-wing radar coverage.</desc>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#110d24"/><stop offset="1" stop-color="#071d2c"/></linearGradient>
    <linearGradient id="brand" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#60a5fa"/><stop offset="0.5" stop-color="#a24bf5"/><stop offset="1" stop-color="#5ee0d6"/></linearGradient>
    <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#ffffff" stroke-opacity="0.035"/></pattern>
    <filter id="glow" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
    <style>
      text {{ font-family: {FONT}; }}
      .apex {{ fill: none; stroke: #5ee0d6; stroke-width: 2.6; stroke-dasharray: 5 14; stroke-linecap: round; animation: flow 1.1s linear infinite; }}
      .opp {{ fill: none; stroke: #f472b6; stroke-width: 2; stroke-dasharray: 4 12; opacity: 0.7; }}
      .ping {{ animation: ping 2s ease-out infinite; transform-box: fill-box; transform-origin: center; }}
      @keyframes flow {{ to {{ stroke-dashoffset: -38; }} }}
      @keyframes ping {{ 0% {{ transform: scale(0.7); opacity: 0.9; }} 100% {{ transform: scale(2.1); opacity: 0; }} }}
      @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
    </style>
  </defs>
  <rect width="1100" height="300" rx="22" fill="url(#bg)"/>
  <rect width="1100" height="300" rx="22" fill="url(#grid)"/>
  <rect x="1" y="1" width="1098" height="298" rx="21" fill="none" stroke="url(#brand)" stroke-opacity="0.55" stroke-width="1.8"/>

  <!-- Left header + telemetry cards -->
  <rect x="34" y="28" width="246" height="24" rx="12" fill="#60a5fa" fill-opacity="0.18" stroke="#60a5fa" stroke-opacity="0.45"/>
  <text x="157" y="44" text-anchor="middle" fill="#bfdbfe" font-size="11" font-weight="800" letter-spacing="2">AUTONOMOUS RACING TRACK</text>
  <text x="34" y="84" fill="#ffffff" font-size="28" font-weight="900">250–300+ km/h <tspan fill="#5ee0d6">Wheel-to-Wheel</tspan></text>
  <text x="34" y="109" fill="#9aa7bf" font-size="13.5">IAC AV-24 · A2RL EAV-25 · RoboRacer (F1TENTH) · FSD · A2RL Drone</text>

  <g transform="translate(34 134)">
    <rect width="196" height="62" rx="12" fill="#131c33" stroke="#5ee0d6" stroke-opacity="0.4"/>
    <text x="14" y="26" fill="#5ee0d6" font-size="18" font-weight="900">4.5 ms</text>
    <text x="14" y="45" fill="#cbd5e1" font-size="11.5" font-weight="700">UNIMORE 7-Cam tkDNN</text>

    <rect x="210" width="196" height="62" rx="12" fill="#1a1434" stroke="#a24bf5" stroke-opacity="0.4"/>
    <text x="224" y="26" fill="#c084fc" font-size="18" font-weight="900">45 Hz</text>
    <text x="224" y="45" fill="#cbd5e1" font-size="11.5" font-weight="700">TUM SPARK Keypoints+PnP</text>
  </g>

  <g transform="translate(34 210)">
    <rect width="196" height="62" rx="12" fill="#0f252b" stroke="#34d399" stroke-opacity="0.4"/>
    <text x="14" y="26" fill="#6ee7b7" font-size="18" font-weight="900">Vision RL</text>
    <text x="14" y="45" fill="#cbd5e1" font-size="11.5" font-weight="700">Sony AI Asymmetric Actor</text>

    <rect x="210" width="196" height="62" rx="12" fill="#291423" stroke="#f472b6" stroke-opacity="0.4"/>
    <text x="224" y="26" fill="#fda4af" font-size="18" font-weight="900">10.5 m blind</text>
    <text x="224" y="45" fill="#cbd5e1" font-size="11.5" font-weight="700">151 ms VLA @ 250 km/h</text>
  </g>

  <!-- Right Live Animated S-Curve Racing Circuit -->
  <g transform="translate(468 24)">
    <rect width="602" height="252" rx="18" fill="#091221" stroke="#223654"/>
    <!-- Asphalt ribbon -->
    <path d="M36 206 C150 206 175 74 300 74 S445 190 566 64" fill="none" stroke="#1b2942" stroke-width="58" stroke-linecap="round"/>
    <!-- Red/White Apex Curbs -->
    <path d="M240 50 Q300 40 354 56" fill="none" stroke="#ef4444" stroke-width="5" stroke-dasharray="10 8"/>
    <path d="M108 232 Q168 236 208 196" fill="none" stroke="#ef4444" stroke-width="5" stroke-dasharray="10 8"/>
    <!-- Track edges -->
    <path d="M36 206 C150 206 175 74 300 74 S445 190 566 64" fill="none" stroke="#385074" stroke-width="60" stroke-linecap="round" stroke-opacity="0.22"/>
    <!-- Opponent nominal line (pink) -->
    <path class="opp" d="M36 218 C156 218 186 90 302 88 S454 202 566 78"/>
    <!-- Ego overtaking apex line (cyan flowing) -->
    <path class="apex" d="M36 196 C144 196 168 60 298 62 S440 174 566 52"/>

    <!-- Animated Opponent Racecar (slower) -->
    <g>
      <rect x="-13" y="-7" width="26" height="14" rx="4" fill="#f472b6"/>
      <rect x="6" y="-4.5" width="5" height="9" rx="1.5" fill="#1b0b18"/>
      <animateMotion dur="5.6s" repeatCount="indefinite" rotate="auto" path="M36 218 C156 218 186 90 302 88 S454 202 566 78"/>
    </g>

    <!-- Animated Ego Racecar (faster overtake + forward SPARK vision cone) -->
    <g filter="url(#glow)">
      <path d="M12 0 L68 -20 L68 20 Z" fill="#5ee0d6" fill-opacity="0.22"/>
      <path d="M-12 0 L-44 -12 L-44 12 Z" fill="#a24bf5" fill-opacity="0.18"/>
      <rect x="-15" y="-8" width="30" height="16" rx="4.5" fill="#5ee0d6"/>
      <rect x="7" y="-5" width="5.5" height="10" rx="1.5" fill="#091221"/>
      <animateMotion dur="4.0s" repeatCount="indefinite" rotate="auto" path="M36 196 C144 196 168 60 298 62 S440 174 566 52"/>
    </g>

    <!-- Apex marker -->
    <circle class="ping" cx="298" cy="62" r="7" fill="none" stroke="#5ee0d6" stroke-width="1.6"/>
    <circle cx="298" cy="62" r="4" fill="#5ee0d6"/>
    <text x="298" y="34" text-anchor="middle" fill="#99f6e4" font-size="11" font-weight="800">APEX OVERTAKE</text>
    <text x="582" y="236" text-anchor="end" fill="#8b97ad" font-size="11"><tspan fill="#5ee0d6">■ Ego (SPARK + tkDNN)</tspan>   <tspan fill="#f472b6">■ Opponent</tspan></text>
  </g>
</svg>"""


def make_track_offroad_terrain() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="300" viewBox="0 0 1100 300" role="img" aria-labelledby="title desc">
  <title id="title">Off-Road Degraded-Environment Sensing: 4D Radar Dust Penetration &amp; PIVOT Traversability</title>
  <desc id="desc">Animated off-road scene showing a rugged UGV driving over undulating terrain through airborne dust: optical rays attenuate in dust while 76-81 GHz 4D imaging radar waves penetrate to detect solid boulders, and PIVOT distinguishes traversable tall grass from rigid obstacles.</desc>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0d1821"/><stop offset="1" stop-color="#0a2320"/></linearGradient>
    <linearGradient id="brand" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#34d399"/><stop offset="0.5" stop-color="#5ee0d6"/><stop offset="1" stop-color="#f5b041"/></linearGradient>
    <radialGradient id="dust" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#f5b041" stop-opacity="0.34"/><stop offset="1" stop-color="#f5b041" stop-opacity="0"/></radialGradient>
    <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#ffffff" stroke-opacity="0.035"/></pattern>
    <style>
      text {{ font-family: {FONT}; }}
      .radar {{ fill: none; stroke: #5ee0d6; stroke-width: 2.2; stroke-dasharray: 8 10; animation: pulseRay 1.3s linear infinite; }}
      .dust1 {{ animation: drift 4.5s ease-in-out infinite alternate; }}
      .dust2 {{ animation: drift 6s ease-in-out infinite alternate-reverse; }}
      .ping {{ animation: ping 2.2s ease-out infinite; transform-box: fill-box; transform-origin: center; }}
      @keyframes pulseRay {{ to {{ stroke-dashoffset: -36; }} }}
      @keyframes drift {{ 0% {{ transform: translateX(-14px); opacity: 0.65; }} 100% {{ transform: translateX(18px); opacity: 1; }} }}
      @keyframes ping {{ 0% {{ transform: scale(0.75); opacity: 0.9; }} 100% {{ transform: scale(2.0); opacity: 0; }} }}
      @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
    </style>
  </defs>
  <rect width="1100" height="300" rx="22" fill="url(#bg)"/>
  <rect width="1100" height="300" rx="22" fill="url(#grid)"/>
  <rect x="1" y="1" width="1098" height="298" rx="21" fill="none" stroke="url(#brand)" stroke-opacity="0.55" stroke-width="1.8"/>

  <!-- Left header + cards -->
  <rect x="34" y="28" width="246" height="24" rx="12" fill="#34d399" fill-opacity="0.18" stroke="#34d399" stroke-opacity="0.45"/>
  <text x="157" y="44" text-anchor="middle" fill="#bbf7d0" font-size="11" font-weight="800" letter-spacing="2">OFF-ROAD &amp; FIELD TRACK</text>
  <text x="34" y="84" fill="#ffffff" font-size="27" font-weight="900">Dust, Snow &amp; <tspan fill="#34d399">Unstructured</tspan></text>
  <text x="34" y="109" fill="#9aa7bf" font-size="13.5">4D Imaging Radar · DINOv3 / GOOSE · PIVOT / MAT · CVaR-MPPI</text>

  <g transform="translate(34 134)">
    <rect width="196" height="62" rx="12" fill="#0f2328" stroke="#5ee0d6" stroke-opacity="0.4"/>
    <text x="14" y="26" fill="#5ee0d6" font-size="18" font-weight="900">76–81 GHz</text>
    <text x="14" y="45" fill="#cbd5e1" font-size="11.5" font-weight="700">4D Radar Pierces Dust</text>

    <rect x="210" width="196" height="62" rx="12" fill="#0e261f" stroke="#34d399" stroke-opacity="0.4"/>
    <text x="224" y="26" fill="#6ee7b7" font-size="18" font-weight="900">97.0%</text>
    <text x="224" y="45" fill="#cbd5e1" font-size="11.5" font-weight="700">PIVOT Mixed Autonomy</text>
  </g>

  <g transform="translate(34 210)">
    <rect width="196" height="62" rx="12" fill="#171934" stroke="#a24bf5" stroke-opacity="0.4"/>
    <text x="14" y="26" fill="#c084fc" font-size="18" font-weight="900">0.59 ms</text>
    <text x="14" y="45" fill="#cbd5e1" font-size="11.5" font-weight="700">elevation_mapping_cupy</text>

    <rect x="210" width="196" height="62" rx="12" fill="#2a1c12" stroke="#f5b041" stroke-opacity="0.4"/>
    <text x="224" y="26" fill="#fcd34d" font-size="18" font-weight="900">Bekker UCB</text>
    <text x="224" y="45" fill="#cbd5e1" font-size="11.5" font-weight="700">Runtime Sinkage Shield</text>
  </g>

  <!-- Right Live Off-Road Terrain & 4D Radar Scene -->
  <g transform="translate(468 24)">
    <rect width="602" height="252" rx="18" fill="#08131a" stroke="#204046"/>
    <!-- Terrain profile -->
    <path d="M0 198 Q110 184 210 194 T410 176 Q490 162 602 184 L602 252 L0 252 Z" fill="#122726"/>
    <path d="M0 198 Q110 184 210 194 T410 176 Q490 162 602 184" fill="none" stroke="#34d399" stroke-width="2.5"/>

    <!-- Traversable tall grass (green PIVOT cost) -->
    <g stroke="#34d399" stroke-width="2.2" stroke-linecap="round">
      <path d="M250 190 L246 164 M260 190 L262 160 M270 190 L274 166 M280 189 L278 162 M290 188 L295 165"/>
    </g>
    <rect x="224" y="132" width="102" height="20" rx="10" fill="#34d399" fill-opacity="0.18" stroke="#34d399" stroke-opacity="0.5"/>
    <text x="275" y="146" text-anchor="middle" fill="#bbf7d0" font-size="10.5" font-weight="800">GRASS: PASS</text>

    <!-- Drifting Dust Cloud -->
    <g class="dust1"><ellipse cx="385" cy="148" rx="68" ry="44" fill="url(#dust)"/></g>
    <g class="dust2"><ellipse cx="420" cy="136" rx="52" ry="34" fill="url(#dust)"/></g>
    <text x="394" y="96" text-anchor="middle" fill="#fcd34d" font-size="10.5" font-weight="800">AIRBORNE DUST</text>

    <!-- Solid Boulder hidden inside/behind dust -->
    <path d="M472 174 L486 138 L522 132 L546 154 L542 178 Z" fill="#3a2433" stroke="#f472b6" stroke-width="2"/>
    <circle class="ping" cx="508" cy="154" r="10" fill="none" stroke="#f472b6" stroke-width="1.8"/>
    <rect x="454" y="98" width="114" height="20" rx="10" fill="#ef4444" fill-opacity="0.22" stroke="#f472b6" stroke-opacity="0.55"/>
    <text x="511" y="112" text-anchor="middle" fill="#fda4af" font-size="10.5" font-weight="800">BOULDER: STOP</text>

    <!-- Optical ray stops at dust -->
    <path d="M138 156 L342 146" stroke="#a24bf5" stroke-width="2" stroke-dasharray="4 4" stroke-opacity="0.65"/>
    <text x="218" y="120" fill="#c4a5ff" font-size="10" font-weight="700">RGB/LiDAR attenuated</text>

    <!-- 4D Radar rays punch straight through dust to boulder! -->
    <path class="radar" d="M138 164 L476 152"/>
    <path class="radar" d="M138 168 L474 166"/>
    <text x="330" y="218" text-anchor="middle" fill="#5ee0d6" font-size="11" font-weight="800">4D Radar penetrates dust → Doppler + 3D Lock</text>

    <!-- Animated rugged UGV riding gently along terrain -->
    <g>
      <rect x="-34" y="-22" width="68" height="24" rx="6" fill="#5ee0d6"/>
      <rect x="-24" y="-32" width="32" height="12" rx="4" fill="#112233" stroke="#5ee0d6" stroke-width="1.5"/>
      <circle cx="-20" cy="4" r="9" fill="#08131a" stroke="#5ee0d6" stroke-width="3"/>
      <circle cx="0" cy="4" r="9" fill="#08131a" stroke="#5ee0d6" stroke-width="3"/>
      <circle cx="20" cy="4" r="9" fill="#08131a" stroke="#5ee0d6" stroke-width="3"/>
      <animateMotion dur="5s" repeatCount="indefinite" path="M95 182 Q130 176 155 180 T95 182"/>
    </g>
  </g>
</svg>"""


def make_track_hardware_usb3() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="292" viewBox="0 0 1100 292" role="img" aria-labelledby="title desc">
  <title id="title">Hardware &amp; Openpilot: Comma Four ↔ Jetson Orin NX 16GB USB 3 Architecture</title>
  <desc id="desc">Animated hardware schematic showing dual HDR road cameras on comma four streaming over 700 MB/s USB 3 to an actively cooled Jetson Orin NX 16GB powered by an isolated 12V to 24V automotive DC-DC converter, with 16 GB unified RAM allocation and sub-1-second fallback.</desc>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#110c24"/><stop offset="1" stop-color="#091f2a"/></linearGradient>
    <linearGradient id="brand" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#a24bf5"/><stop offset="1" stop-color="#5ee0d6"/></linearGradient>
    <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#ffffff" stroke-opacity="0.035"/></pattern>
    <marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#5ee0d6"/></marker>
    <marker id="ahg" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#34d399"/></marker>
    <style>
      text {{ font-family: {FONT}; }}
      .flow1 {{ fill: none; stroke: #5ee0d6; stroke-width: 3; stroke-linecap: round; stroke-dasharray: 5 18; animation: f1 1.2s linear infinite; }}
      .flow2 {{ fill: none; stroke: #34d399; stroke-width: 3; stroke-linecap: round; stroke-dasharray: 5 18; animation: f2 1.2s linear infinite; }}
      @keyframes f1 {{ to {{ stroke-dashoffset: -46; }} }}
      @keyframes f2 {{ to {{ stroke-dashoffset: 46; }} }}
      @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
    </style>
  </defs>
  <rect width="1100" height="292" rx="22" fill="url(#bg)"/>
  <rect width="1100" height="292" rx="22" fill="url(#grid)"/>
  <rect x="1" y="1" width="1098" height="290" rx="21" fill="none" stroke="url(#brand)" stroke-opacity="0.55" stroke-width="1.8"/>

  <text x="34" y="42" fill="#c084fc" font-size="11.5" font-weight="800" letter-spacing="2.4">HARDWARE &amp; OPENPILOT TRACK · COMMA FOUR + JETSON ORIN NX 16GB</text>
  <text x="34" y="72" fill="#ffffff" font-size="24" font-weight="900">Single-Cable USB 3 Bridge · Isolated Power · Active Cooling</text>

  <!-- Wires BEHIND boxes -->
  <path d="M366 146 H554" stroke="#2c4e5e" stroke-width="2.4" marker-end="url(#ah)"/>
  <path class="flow1" d="M366 146 H548"/>
  <path d="M558 190 H370" stroke="#235c47" stroke-width="2.4" marker-end="url(#ahg)"/>
  <path class="flow2" d="M554 190 H374"/>

  <!-- Left: Comma Four -->
  <rect x="34" y="96" width="332" height="172" rx="16" fill="#121a30" stroke="#a24bf5" stroke-width="1.8"/>
  <text x="54" y="126" fill="#ffffff" font-size="17" font-weight="800">Comma Four (Windshield)</text>
  <text x="54" y="148" fill="#9aa7bf" font-size="12">• SD845 MAX · tinygrad + Qualcomm ISP (0.1 ms)</text>
  <text x="54" y="168" fill="#9aa7bf" font-size="12">• Wide (120°) + Narrow OX03C10 140 dB HDR</text>
  <text x="54" y="188" fill="#6ee7b7" font-size="12" font-weight="700">• Red Panda ISO 11270 + MADS (Unmodified)</text>
  <text x="54" y="208" fill="#9aa7bf" font-size="12">• Forks: sunnypilot · FrogPilot · zoompilot</text>
  <rect x="54" y="226" width="292" height="26" rx="8" fill="#34d399" fill-opacity="0.16" stroke="#34d399" stroke-opacity="0.45"/>
  <text x="200" y="243" text-anchor="middle" fill="#bbf7d0" font-size="11" font-weight="800">OBD-C POWER · &lt;1.0 s SMALL-MODEL FALLBACK</text>

  <!-- Center Labels -->
  <text x="462" y="136" text-anchor="middle" fill="#5ee0d6" font-size="11.5" font-weight="800">USB 3 Bulk (700 MB/s)</text>
  <text x="462" y="162" text-anchor="middle" fill="#9aa7bf" font-size="10.5">Dual Frames + Pose + CAN</text>
  <text x="462" y="182" text-anchor="middle" fill="#6ee7b7" font-size="11.5" font-weight="800">Bounded κ + Desire</text>
  <text x="462" y="208" text-anchor="middle" fill="#f5b041" font-size="10.5" font-weight="700">Shielded Data Cable Only</text>

  <!-- Right: Jetson Orin NX 16GB -->
  <rect x="558" y="96" width="508" height="172" rx="16" fill="#0e212e" stroke="#5ee0d6" stroke-width="1.8"/>
  <text x="578" y="126" fill="#ffffff" font-size="17" font-weight="800">Jetson Orin NX 16GB (157 TOPS · 102.4 GB/s)</text>
  <text x="578" y="147" fill="#9aa7bf" font-size="11.8">JetPack 7.2 / 6.2 on NVMe · Desktop GUI Disabled · Isolated 12V→24V (≥60W)</text>

  <!-- Stacked 16 GB RAM Budget Bar -->
  <text x="578" y="174" fill="#cbd5e1" font-size="11" font-weight="800">16 GB UNIFIED LPDDR5 BUDGET (PROFILE ON-DEVICE):</text>
  <rect x="578" y="182" width="468" height="22" rx="7" fill="#09131d" stroke="#253b4f"/>
  <rect x="580" y="184" width="84" height="18" rx="5" fill="#475569"/>
  <rect x="668" y="184" width="116" height="18" rx="5" fill="#5ee0d6"/>
  <rect x="788" y="184" width="38" height="18" rx="5" fill="#34d399"/>
  <rect x="830" y="184" width="174" height="18" rx="5" fill="#a24bf5"/>
  <text x="622" y="196.5" text-anchor="middle" fill="#ffffff" font-size="9.5" font-weight="800">OS ~3G</text>
  <text x="726" y="196.5" text-anchor="middle" fill="#09131d" font-size="9.5" font-weight="800">Reactive ~4G</text>
  <text x="807" y="196.5" text-anchor="middle" fill="#09131d" font-size="9" font-weight="800">CPU</text>
  <text x="917" y="196.5" text-anchor="middle" fill="#ffffff" font-size="9.5" font-weight="800">4-bit VLM ~6G</text>

  <!-- Thermal pill -->
  <rect x="578" y="220" width="468" height="32" rx="8" fill="#f5b041" fill-opacity="0.14" stroke="#f5b041" stroke-opacity="0.45"/>
  <text x="812" y="240" text-anchor="middle" fill="#fde68a" font-size="11.2" font-weight="800">THERMAL RULE: 40W fanless derates to 35 °C → Use Active Cooling (J4012) or 25W</text>
</svg>"""


def make_track_training_nrrft() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="300" viewBox="0 0 1100 300" role="img" aria-labelledby="title desc">
  <title id="title">Comma Four Training Pipeline: NR-RFT Intervention Mining &amp; Teacher Distillation</title>
  <desc id="desc">Animated end-to-end training flow from comma four rlog.zst and HEVC recordings through openpilot.distill, Negative-Recovery Reinforcement Fine-Tuning (NR-RFT) separating pre-intervention drift from expert recovery, and offline Apache-2.0 Qwen-Drive teacher distillation into a compact edge TensorRT/ONNX student.</desc>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#120c24"/><stop offset="1" stop-color="#091f28"/></linearGradient>
    <linearGradient id="brand" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#a24bf5"/><stop offset="0.5" stop-color="#5ee0d6"/><stop offset="1" stop-color="#34d399"/></linearGradient>
    <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#ffffff" stroke-opacity="0.035"/></pattern>
    <marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#5ee0d6"/></marker>
    <style>
      text {{ font-family: {FONT}; }}
      .h {{ fill: #ffffff; font-size: 14px; font-weight: 800; }}
      .s {{ fill: #9aa7bf; font-size: 11px; }}
      .flow {{ fill: none; stroke: #5ee0d6; stroke-width: 2.6; stroke-dasharray: 4 18; stroke-linecap: round; animation: flow 1.5s linear infinite; }}
      .rec {{ fill: none; stroke: #34d399; stroke-width: 3; stroke-dasharray: 6 10; stroke-linecap: round; animation: flow 1.2s linear infinite; }}
      @keyframes flow {{ to {{ stroke-dashoffset: -44; }} }}
      @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
    </style>
  </defs>
  <rect width="1100" height="300" rx="22" fill="url(#bg)"/>
  <rect width="1100" height="300" rx="22" fill="url(#grid)"/>
  <rect x="1" y="1" width="1098" height="298" rx="21" fill="none" stroke="url(#brand)" stroke-opacity="0.55" stroke-width="1.8"/>

  <text x="34" y="42" fill="#5ee0d6" font-size="11.5" font-weight="800" letter-spacing="2.4">TRAINING, DATA &amp; SIMULATION TRACK · NR-RFT + DISTILLATION</text>
  <text x="34" y="72" fill="#ffffff" font-size="24" font-weight="900">Turn Comma Four Disengagements Into Covariate-Shift Recovery</text>

  <!-- Wires BEHIND stage boxes -->
  <path d="M250 142 H286" stroke="#304e60" stroke-width="2.2" marker-end="url(#ah)"/>
  <path d="M510 142 H546" stroke="#304e60" stroke-width="2.2" marker-end="url(#ah)"/>
  <path d="M778 142 H814" stroke="#304e60" stroke-width="2.2" marker-end="url(#ah)"/>
  <path class="flow" d="M250 142 H810"/>

  <!-- 4 Stage Boxes -->
  <rect x="34" y="96" width="216" height="92" rx="14" fill="#131a30" stroke="#a24bf5" stroke-opacity="0.6"/>
  <text x="142" y="122" text-anchor="middle" class="h">1. Local Comma Logs</text>
  <text x="142" y="142" text-anchor="middle" class="s">rlog.zst + f/ecamera.hevc</text>
  <text x="142" y="160" text-anchor="middle" class="s">openpilot.distill (3.2 s GT)</text>
  <text x="142" y="177" text-anchor="middle" fill="#c084fc" font-size="10.5" font-weight="700">Exact OX03C10 optics</text>

  <rect x="288" y="96" width="222" height="92" rx="14" fill="#171636" stroke="#f472b6" stroke-opacity="0.6"/>
  <text x="399" y="122" text-anchor="middle" class="h">2. NR-RFT Mining</text>
  <text x="399" y="142" text-anchor="middle" class="s">−1–3 s drift = Negative</text>
  <text x="399" y="160" text-anchor="middle" class="s">+2–4 s human steer = Recovery</text>
  <text x="399" y="177" text-anchor="middle" fill="#fda4af" font-size="10.5" font-weight="700">SpanVLA asymmetric loss</text>

  <rect x="548" y="96" width="230" height="92" rx="14" fill="#102134" stroke="#5ee0d6" stroke-opacity="0.6"/>
  <text x="663" y="122" text-anchor="middle" class="h">3. Teacher → Student</text>
  <text x="663" y="142" text-anchor="middle" class="s">Qwen-Drive-1.0 (Apache-2.0)</text>
  <text x="663" y="160" text-anchor="middle" class="s">+ Hydra-MDP multi-target KD</text>
  <text x="663" y="177" text-anchor="middle" fill="#5ee0d6" font-size="10.5" font-weight="700">driving_policy.onnx / TRT</text>

  <rect x="816" y="96" width="250" height="92" rx="14" fill="#0d2822" stroke="#34d399" stroke-width="1.8"/>
  <text x="941" y="122" text-anchor="middle" class="h">4. Closed-Loop Eval</text>
  <text x="941" y="142" text-anchor="middle" class="s">CARLA · CommonRoad · AlpaSim</text>
  <text x="941" y="160" text-anchor="middle" class="s">compare_models.py 1s / 2s lat</text>
  <text x="941" y="177" text-anchor="middle" fill="#6ee7b7" font-size="10.5" font-weight="800">Enter 4-Gate Safety Check</text>

  <!-- Visual NR-RFT Drift vs Recovery Mini-Animation Strip -->
  <g transform="translate(34 206)">
    <rect width="1032" height="72" rx="14" fill="#08111e" stroke="#22354f"/>
    <path d="M24 18 H1008" stroke="#2b3f5c" stroke-dasharray="10 10"/>
    <path d="M24 54 H1008" stroke="#2b3f5c" stroke-dasharray="10 10"/>
    <!-- Red negative drift segment -->
    <path d="M40 36 C170 36 260 50 380 56" fill="none" stroke="#ef4444" stroke-width="3" stroke-dasharray="6 6"/>
    <!-- Green expert recovery curve -->
    <path class="rec" d="M380 56 C480 58 550 36 690 36 H980"/>
    <circle cx="380" cy="56" r="5.5" fill="#f5b041"/>
    <text x="380" y="28" text-anchor="middle" fill="#fde68a" font-size="10.5" font-weight="800">MANUAL INTERVENTION</text>
    <g>
      <rect x="-12" y="-7" width="24" height="14" rx="4" fill="#34d399"/>
      <animateMotion dur="4.2s" repeatCount="indefinite" rotate="auto" path="M380 56 C480 58 550 36 690 36 H980"/>
    </g>
    <text x="160" y="65" fill="#fca5a5" font-size="10.5" font-weight="700">Negative (Penalize Drift)</text>
    <text x="720" y="65" fill="#6ee7b7" font-size="10.5" font-weight="700">Expert Recovery (Up-Weight Correction)</text>
  </g>
</svg>"""


def make_track_research_ecosystem() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="290" viewBox="0 0 1100 290" role="img" aria-labelledby="title desc">
  <title id="title">Frontier Models, European Universities &amp; Industry Playbooks Convergence</title>
  <desc id="desc">Three converging sources of autonomous driving breakthroughs: Frontier open-source VLAs and WAMs, European university deterministic safety and gating stacks (TUM, PoliMi, KIT-MRT), and production industry lessons (Tesla, Waymo, Baidu, Wayve, XPeng, Zhuoyu, Mobileye, Huawei, Li Auto).</desc>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#120d26"/><stop offset="1" stop-color="#081f29"/></linearGradient>
    <linearGradient id="brand" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#a24bf5"/><stop offset="0.5" stop-color="#60a5fa"/><stop offset="1" stop-color="#5ee0d6"/></linearGradient>
    <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#ffffff" stroke-opacity="0.035"/></pattern>
    <marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#5ee0d6"/></marker>
    <style>
      text {{ font-family: {FONT}; }}
      .h {{ fill: #ffffff; font-size: 14.5px; font-weight: 800; }}
      .s {{ fill: #9aa7bf; font-size: 11.5px; }}
      .flow {{ fill: none; stroke: #5ee0d6; stroke-width: 2.5; stroke-dasharray: 4 18; stroke-linecap: round; animation: flow 1.5s linear infinite; }}
      .ring {{ fill: none; stroke: url(#brand); stroke-width: 2.2; animation: beat 2.4s ease-in-out infinite; }}
      @keyframes flow {{ to {{ stroke-dashoffset: -44; }} }}
      @keyframes beat {{ 0%, 100% {{ stroke-opacity: 0.45; }} 50% {{ stroke-opacity: 1; }} }}
      @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
    </style>
  </defs>
  <rect width="1100" height="290" rx="22" fill="url(#bg)"/>
  <rect width="1100" height="290" rx="22" fill="url(#grid)"/>
  <rect x="1" y="1" width="1098" height="288" rx="21" fill="none" stroke="url(#brand)" stroke-opacity="0.55" stroke-width="1.8"/>

  <text x="34" y="42" fill="#a78bfa" font-size="11.5" font-weight="800" letter-spacing="2.4">MODELS, UNIVERSITIES &amp; INDUSTRY TRACK · 2025–2026 SYNTHESIS</text>
  <text x="34" y="72" fill="#ffffff" font-size="24" font-weight="900">Three Pillars Converging Into Deployable Edge Autonomy</text>

  <!-- Converging wires BEHIND boxes -->
  <path d="M364 128 H430 V184 H744" stroke="#314a60" stroke-width="2" fill="none" marker-end="url(#ah)"/>
  <path d="M364 184 H744" stroke="#314a60" stroke-width="2" fill="none" marker-end="url(#ah)"/>
  <path d="M364 240 H430 V184 H744" stroke="#314a60" stroke-width="2" fill="none" marker-end="url(#ah)"/>
  <path class="flow" d="M364 128 H430 V184 H740"/>
  <path class="flow" d="M364 184 H740"/>
  <path class="flow" d="M364 240 H430 V184 H740"/>

  <!-- 3 Input Pillars -->
  <rect x="34" y="102" width="330" height="50" rx="12" fill="#1a1436" stroke="#a24bf5" stroke-opacity="0.55"/>
  <text x="50" y="124" class="h">Frontier Open Models</text>
  <text x="50" y="142" class="s">Qwen-Drive · AutoE2E · SparseWAM · Alpamayo · SpanVLA</text>

  <rect x="34" y="159" width="330" height="50" rx="12" fill="#102136" stroke="#60a5fa" stroke-opacity="0.55"/>
  <text x="50" y="181" class="h">University Robotics Stacks</text>
  <text x="50" y="199" class="s">TUM Frenetix · PoliMi ActThinkAbstain · KITScenes</text>

  <rect x="34" y="216" width="330" height="50" rx="12" fill="#0d262b" stroke="#5ee0d6" stroke-opacity="0.55"/>
  <text x="50" y="238" class="h">Industry Production Lessons</text>
  <text x="50" y="256" class="s">Tesla · Waymo · Baidu · Wayve · XPeng · Zhuoyu · Mobileye</text>

  <!-- Center Filter Pill -->
  <rect x="466" y="138" width="236" height="92" rx="14" fill="#131932" stroke="#5ee0d6" stroke-opacity="0.6"/>
  <text x="584" y="164" text-anchor="middle" class="h">Edge Feasibility Filter</text>
  <text x="584" y="185" text-anchor="middle" class="s">• Camera count match (2 front)</text>
  <text x="584" y="202" text-anchor="middle" class="s">• License check (Apache vs NC)</text>
  <text x="584" y="219" text-anchor="middle" class="s">• Closed-loop survival &gt; ADE</text>

  <!-- Right Deployable Output -->
  <rect x="748" y="114" width="318" height="140" rx="16" fill="#112233"/>
  <rect class="ring" x="748" y="114" width="318" height="140" rx="16"/>
  <text x="907" y="146" text-anchor="middle" fill="#ffffff" font-size="16" font-weight="900">Production-Grade Blueprint</text>
  <text x="907" y="172" text-anchor="middle" fill="#cbd5e1" font-size="12">10–20 Hz Fast Reactive Path</text>
  <text x="907" y="192" text-anchor="middle" fill="#cbd5e1" font-size="12">+ 20–50 Hz Deterministic Shield</text>
  <text x="907" y="212" text-anchor="middle" fill="#cbd5e1" font-size="12">+ 0.5–1 Hz Gated Desire VLM</text>
  <text x="907" y="238" text-anchor="middle" fill="#34d399" font-size="11.5" font-weight="800">VERIFIED ON REAL HARDWARE</text>
</svg>"""


def make_track_core_navigator() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="358" viewBox="0 0 1100 358" role="img" aria-labelledby="title desc">
  <title id="title">Autonomous Skills Interactive 8-Track Navigation Map</title>
  <desc id="desc">Animated routing map from ask-av across all 8 learning tracks (Core &amp; SVG Docs, Hardware &amp; Openpilot, Models &amp; Research, Training &amp; Sim, Autonomous Racing, Off-Road &amp; Field, Full-Stack E2E, and Foundations, Math &amp; Forensics) converging on av-safety-gate and the 10 Non-Negotiable Engineering Invariants.</desc>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#110c24"/><stop offset="1" stop-color="#071e28"/></linearGradient>
    <linearGradient id="brand" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#a24bf5"/><stop offset="0.5" stop-color="#5ee0d6"/><stop offset="1" stop-color="#34d399"/></linearGradient>
    <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#ffffff" stroke-opacity="0.035"/></pattern>
    <style>
      text {{ font-family: {FONT}; }}
      .h {{ fill: #ffffff; font-size: 13px; font-weight: 800; }}
      .s {{ fill: #9aa7bf; font-size: 10.5px; }}
      .flow {{ fill: none; stroke: #5ee0d6; stroke-width: 2.4; stroke-dasharray: 4 18; stroke-linecap: round; animation: flow 1.6s linear infinite; }}
      .ping {{ animation: ping 2.2s ease-out infinite; transform-box: fill-box; transform-origin: center; }}
      @keyframes flow {{ to {{ stroke-dashoffset: -44; }} }}
      @keyframes ping {{ 0% {{ transform: scale(0.8); opacity: 0.9; }} 100% {{ transform: scale(1.9); opacity: 0; }} }}
      @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
    </style>
  </defs>
  <rect width="1100" height="358" rx="22" fill="url(#bg)"/>
  <rect width="1100" height="358" rx="22" fill="url(#grid)"/>
  <rect x="1" y="1" width="1098" height="356" rx="21" fill="none" stroke="url(#brand)" stroke-opacity="0.55" stroke-width="1.8"/>

  <text x="34" y="40" fill="#5ee0d6" font-size="11.5" font-weight="800" letter-spacing="2.4">SKILL NAVIGATION MAP · 20 MODULAR SKILLS ACROSS 8 TRACKS</text>
  <text x="34" y="70" fill="#ffffff" font-size="24" font-weight="900">Pick Your Domain Track → Build Safely → Ship Verified</text>

  <!-- Routing metro wires BEHIND nodes (4 parallel rows) -->
  <path d="M214 212 H286 V122 H838 V212 H882" stroke="#2d485d" stroke-width="2" fill="none"/>
  <path d="M214 212 H286 V182 H838 V212 H882" stroke="#2d485d" stroke-width="2" fill="none"/>
  <path d="M214 212 H286 V242 H838 V212 H882" stroke="#2d485d" stroke-width="2" fill="none"/>
  <path d="M214 212 H286 V302 H838 V212 H882" stroke="#2d485d" stroke-width="2" fill="none"/>
  <path class="flow" d="M214 212 H286 V122 H838 V212 H882"/>
  <path class="flow" d="M214 212 H286 V182 H838 V212 H882"/>
  <path class="flow" d="M214 212 H286 V242 H838 V212 H882"/>
  <path class="flow" d="M214 212 H286 V302 H838 V212 H882"/>

  <!-- Start Node: ask-av -->
  <rect x="34" y="168" width="180" height="88" rx="14" fill="#1c133a" stroke="#a24bf5" stroke-width="2"/>
  <circle class="ping" cx="56" cy="192" r="5" fill="none" stroke="#c084fc" stroke-width="1.5"/>
  <circle cx="56" cy="192" r="4.5" fill="#c084fc"/>
  <text x="70" y="196" class="h">START: ask-av</text>
  <text x="50" y="218" class="s">Routes any AV prompt</text>
  <text x="50" y="235" class="s">across all 8 tracks</text>

  <!-- 8 Track Stations (2 columns × 4 rows) -->
  <rect x="322" y="96" width="224" height="52" rx="12" fill="#23142d" stroke="#f472b6" stroke-opacity="0.55"/>
  <text x="338" y="118" class="h">1. Core &amp; SVG Docs</text>
  <text x="338" y="136" class="s">ask-av · Arch Audit · av-svg-docs</text>

  <rect x="578" y="96" width="224" height="52" rx="12" fill="#131c33" stroke="#a24bf5" stroke-opacity="0.55"/>
  <text x="594" y="118" class="h">2. Hardware &amp; Openpilot</text>
  <text x="594" y="136" class="s">Comma 4 · Orin NX · JetLink · MADS</text>

  <rect x="322" y="156" width="224" height="52" rx="12" fill="#131c33" stroke="#60a5fa" stroke-opacity="0.55"/>
  <text x="338" y="178" class="h">3. Models &amp; Research</text>
  <text x="338" y="196" class="s">VLAs · TUM · PoliMi · Industry</text>

  <rect x="578" y="156" width="224" height="52" rx="12" fill="#102134" stroke="#5ee0d6" stroke-opacity="0.55"/>
  <text x="594" y="178" class="h">4. Training &amp; Sim</text>
  <text x="594" y="196" class="s">NR-RFT · Distill · CARLA · AlpaSim</text>

  <rect x="322" y="216" width="224" height="52" rx="12" fill="#151938" stroke="#60a5fa" stroke-opacity="0.6"/>
  <text x="338" y="238" class="h">5. Autonomous Racing</text>
  <text x="338" y="256" class="s">SPARK · tkDNN · Sony AI · Cosmos 3</text>

  <rect x="578" y="216" width="224" height="52" rx="12" fill="#0d2522" stroke="#34d399" stroke-opacity="0.55"/>
  <text x="594" y="238" class="h">6. Off-Road &amp; Field</text>
  <text x="594" y="256" class="s">4D Radar · GOOSE · PIVOT · Chrono</text>

  <rect x="322" y="276" width="224" height="52" rx="12" fill="#102530" stroke="#5ee0d6" stroke-opacity="0.65"/>
  <text x="338" y="298" class="h">7. Full-Stack E2E</text>
  <text x="338" y="316" class="s">Autoware 2 · iceoryx2 · NuRec · MCAP</text>

  <rect x="578" y="276" width="224" height="52" rx="12" fill="#241428" stroke="#f5b041" stroke-opacity="0.65"/>
  <text x="594" y="298" class="h">8. Math &amp; Forensics</text>
  <text x="594" y="316" class="s">Lie/SLAM/RL · ISO/UL4600 · 10 Rules</text>

  <!-- Finish Node: Safety Gate & Invariants -->
  <rect x="882" y="160" width="184" height="104" rx="14" fill="#0d2922" stroke="#34d399" stroke-width="2"/>
  <text x="974" y="187" text-anchor="middle" class="h">Safety &amp; Invariants</text>
  <text x="974" y="207" text-anchor="middle" fill="#bbf7d0" font-size="11">4 Pre-Road Gates</text>
  <text x="974" y="224" text-anchor="middle" fill="#bbf7d0" font-size="11">ISO 26262 / SOTIF / RSS</text>
  <text x="974" y="241" text-anchor="middle" fill="#6ee7b7" font-size="10.5" font-weight="800">10 FORENSIC INVARIANTS</text>
</svg>"""


def make_track_svg_design_system() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="270" viewBox="0 0 1100 270" role="img" aria-labelledby="title desc">
  <title id="title">av-svg-docs Living Design System Specimen</title>
  <desc id="desc">Visual specimen showing the permanent AutoE2E-inspired animated GitHub SVG tokens: midnight canvas, semantic color swatches, wires-behind-boxes flow, visible-at-t0 sheen bar, and zero-JS SMIL motion.</desc>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#14102a"/><stop offset="1" stop-color="#0a222d"/></linearGradient>
    <linearGradient id="brand" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#a24bf5"/><stop offset="1" stop-color="#5ee0d6"/></linearGradient>
    <linearGradient id="sheen" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffffff" stop-opacity="0"/><stop offset="0.5" stop-color="#ffffff" stop-opacity="0.55"/><stop offset="1" stop-color="#ffffff" stop-opacity="0"/></linearGradient>
    <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#ffffff" stroke-opacity="0.035"/></pattern>
    <clipPath id="sbar"><rect x="34" y="176" width="312" height="18" rx="9"/></clipPath>
    <style>
      text {{ font-family: {FONT}; }}
      .sheen {{ animation: sheen 3s ease-in-out infinite; }}
      .flow {{ fill: none; stroke: #5ee0d6; stroke-width: 2.8; stroke-dasharray: 4 16; stroke-linecap: round; animation: flow 1.3s linear infinite; }}
      .ping {{ animation: ping 2s ease-out infinite; transform-box: fill-box; transform-origin: center; }}
      @keyframes sheen {{ 0% {{ transform: translateX(0); }} 75%, 100% {{ transform: translateX(380px); }} }}
      @keyframes flow {{ to {{ stroke-dashoffset: -40; }} }}
      @keyframes ping {{ 0% {{ transform: scale(0.7); opacity: 0.9; }} 100% {{ transform: scale(2.1); opacity: 0; }} }}
      @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
    </style>
  </defs>
  <rect width="1100" height="270" rx="22" fill="url(#bg)"/>
  <rect width="1100" height="270" rx="22" fill="url(#grid)"/>
  <rect x="1" y="1" width="1098" height="268" rx="21" fill="none" stroke="url(#brand)" stroke-opacity="0.55" stroke-width="1.8"/>

  <text x="34" y="42" fill="#f472b6" font-size="11.5" font-weight="800" letter-spacing="2.4">PERMANENT DESIGN SYSTEM · av-svg-docs (AUTOE2E STRATEGY)</text>
  <text x="34" y="72" fill="#ffffff" font-size="24" font-weight="900">Zero-JS Animated SVGs Built for GitHub Markdown</text>

  <!-- Color Swatches -->
  <g transform="translate(34 94)">
    <rect width="124" height="46" rx="10" fill="#a24bf5" fill-opacity="0.2" stroke="#a24bf5"/><text x="62" y="21" text-anchor="middle" fill="#e9d5ff" font-size="11" font-weight="800">PRIMARY</text><text x="62" y="37" text-anchor="middle" fill="#cbd5e1" font-size="10">#a24bf5</text>
    <rect x="136" width="124" height="46" rx="10" fill="#5ee0d6" fill-opacity="0.18" stroke="#5ee0d6"/><text x="198" y="21" text-anchor="middle" fill="#99f6e4" font-size="11" font-weight="800">FLOW / HI</text><text x="198" y="37" text-anchor="middle" fill="#cbd5e1" font-size="10">#5ee0d6</text>
    <rect x="272" width="124" height="46" rx="10" fill="#34d399" fill-opacity="0.18" stroke="#34d399"/><text x="334" y="21" text-anchor="middle" fill="#bbf7d0" font-size="11" font-weight="800">ISO SAFETY</text><text x="334" y="37" text-anchor="middle" fill="#cbd5e1" font-size="10">#34d399</text>
    <rect x="408" width="124" height="46" rx="10" fill="#60a5fa" fill-opacity="0.18" stroke="#60a5fa"/><text x="470" y="21" text-anchor="middle" fill="#bfdbfe" font-size="11" font-weight="800">RACE / SIM</text><text x="470" y="37" text-anchor="middle" fill="#cbd5e1" font-size="10">#60a5fa</text>
    <rect x="544" width="124" height="46" rx="10" fill="#f5b041" fill-opacity="0.18" stroke="#f5b041"/><text x="606" y="21" text-anchor="middle" fill="#fde68a" font-size="11" font-weight="800">THERMAL</text><text x="606" y="37" text-anchor="middle" fill="#cbd5e1" font-size="10">#f5b041</text>
    <rect x="680" width="136" height="46" rx="10" fill="#ef4444" fill-opacity="0.18" stroke="#f472b6"/><text x="748" y="21" text-anchor="middle" fill="#fda4af" font-size="11" font-weight="800">BLIND SPOT</text><text x="748" y="37" text-anchor="middle" fill="#cbd5e1" font-size="10">#ef4444 → #f472b6</text>
    <rect x="828" width="204" height="46" rx="10" fill="#131b2e" stroke="#475569"/><text x="930" y="21" text-anchor="middle" fill="#ffffff" font-size="11" font-weight="800">VISUAL QA REQUIRED</text><text x="930" y="37" text-anchor="middle" fill="#9aa7bf" font-size="10">XML + Headless Chrome PNG</text>
  </g>

  <!-- Live Primitive Demos -->
  <text x="34" y="166" fill="#cbd5e1" font-size="11.5" font-weight="800">1. VISIBLE-AT-t0 SHEEN BAR</text>
  <rect x="34" y="176" width="312" height="18" rx="9" fill="url(#brand)"/>
  <g clip-path="url(#sbar)"><rect class="sheen" x="-30" y="176" width="70" height="18" fill="url(#sheen)"/></g>
  <text x="34" y="216" fill="#9aa7bf" font-size="11">Full bar at frame 0 + continuous metallic sweep</text>

  <text x="396" y="166" fill="#cbd5e1" font-size="11.5" font-weight="800">2. WIRES BEHIND BOXES + PING</text>
  <path d="M404 185 H680" stroke="#2d4c5e" stroke-width="2.4"/>
  <path class="flow" d="M404 185 H680"/>
  <rect x="444" y="171" width="90" height="28" rx="8" fill="#131c33" stroke="#5ee0d6"/>
  <text x="489" y="189" text-anchor="middle" fill="#ffffff" font-size="11" font-weight="700">Node A</text>
  <rect x="570" y="171" width="90" height="28" rx="8" fill="#131c33" stroke="#a24bf5"/>
  <text x="615" y="189" text-anchor="middle" fill="#ffffff" font-size="11" font-weight="700">Node B</text>
  <circle class="ping" cx="404" cy="185" r="5" fill="none" stroke="#5ee0d6" stroke-width="1.6"/>
  <circle cx="404" cy="185" r="4" fill="#5ee0d6"/>
  <text x="396" y="216" fill="#9aa7bf" font-size="11">Boxes always render above animated paths</text>

  <text x="742" y="166" fill="#cbd5e1" font-size="11.5" font-weight="800">3. SMIL TRAJECTORY MOTION</text>
  <path d="M750 192 Q835 170 910 192 T1052 182" fill="none" stroke="#34d399" stroke-width="2.4" stroke-dasharray="5 7"/>
  <g>
    <rect x="-10" y="-6" width="20" height="12" rx="3.5" fill="#5ee0d6"/>
    <animateMotion dur="3.2s" repeatCount="indefinite" rotate="auto" path="M750 192 Q835 170 910 192 T1052 182"/>
  </g>
  <text x="742" y="216" fill="#9aa7bf" font-size="11">100% native GitHub camo-safe (zero JS)</text>
</svg>"""


def make_track_8layer_fullstack() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="328" viewBox="0 0 1100 328" role="img" aria-labelledby="title desc">
  <title id="title">8-Layer Open-Source End-to-End Autonomous Driving Stack &amp; Offline Flywheel</title>
  <desc id="desc">Animated blueprint separating the 7-layer On-Vehicle Real-Time Stack (Autoware 2.0/openpilot, zero-copy iceoryx2/Zenoh over 4 GB/s, E2E/VLA Generator-Selector, GLIM/Lanelet2/acados/ad-rss-lib, TensorRT/ONNX Runtime, DBW safety firmware) from Layer 8, the Offline Multimodal Data and 3DGS Simulation Flywheel (MCAP, Rerun, FiftyOne, CVAT, CARLA UE5, AlpaSim+NuRec, Cosmos 3).</desc>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#100c22"/><stop offset="1" stop-color="#071e29"/></linearGradient>
    <linearGradient id="brand" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#a24bf5"/><stop offset="0.5" stop-color="#5ee0d6"/><stop offset="1" stop-color="#34d399"/></linearGradient>
    <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#ffffff" stroke-opacity="0.035"/></pattern>
    <marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#5ee0d6"/></marker>
    <marker id="ahg" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#34d399"/></marker>
    <marker id="ahv" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#c084fc"/></marker>
    <style>
      text {{ font-family: {FONT}; }}
      .h {{ fill: #ffffff; font-size: 13px; font-weight: 800; }}
      .s {{ fill: #9aa7bf; font-size: 10.5px; }}
      .flow {{ fill: none; stroke: #5ee0d6; stroke-width: 2.6; stroke-dasharray: 4 18; stroke-linecap: round; animation: flow 1.4s linear infinite; }}
      .flowv {{ fill: none; stroke: #c084fc; stroke-width: 2.4; stroke-dasharray: 4 20; stroke-linecap: round; animation: flow 2.0s linear infinite; }}
      @keyframes flow {{ to {{ stroke-dashoffset: -44; }} }}
      @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
    </style>
  </defs>
  <rect width="1100" height="328" rx="22" fill="url(#bg)"/>
  <rect width="1100" height="328" rx="22" fill="url(#grid)"/>
  <rect x="1" y="1" width="1098" height="326" rx="21" fill="none" stroke="url(#brand)" stroke-opacity="0.55" stroke-width="1.8"/>

  <text x="34" y="40" fill="#5ee0d6" font-size="11.5" font-weight="800" letter-spacing="2.4">FULL-STACK E2E BLUEPRINT (LATE 2026) · 8 COMPLEMENTARY LAYERS</text>
  <text x="34" y="68" fill="#ffffff" font-size="23" font-weight="900">On-Vehicle Real-Time Stack (Layers 1–7) vs. Offline Flywheel (Layer 8)</text>

  <!-- Lane containers -->
  <rect x="24" y="84" width="1052" height="114" rx="16" fill="#2dd4bf" fill-opacity="0.06" stroke="#5ee0d6" stroke-opacity="0.4"/>
  <text x="42" y="106" fill="#7ff0e3" font-size="11" font-weight="800" letter-spacing="2">ON-VEHICLE REAL-TIME STACK (10–100 Hz · &gt;4 GB/s ZERO-COPY IPC)</text>

  <rect x="24" y="212" width="1052" height="96" rx="16" fill="#a24bf5" fill-opacity="0.07" stroke="#a24bf5" stroke-opacity="0.4"/>
  <text x="42" y="234" fill="#d8b4fe" font-size="11" font-weight="800" letter-spacing="2">LAYER 8 · OFFLINE MULTIMODAL DATA &amp; 3DGS SIMULATION FLYWHEEL</text>

  <!-- Wires BEHIND boxes -->
  <path d="M236 150 H268" stroke="#2d5264" stroke-width="2.2" marker-end="url(#ah)"/>
  <path d="M478 150 H510" stroke="#2d5264" stroke-width="2.2" marker-end="url(#ah)"/>
  <path d="M724 150 H756" stroke="#2d5264" stroke-width="2.2" marker-end="url(#ah)"/>
  <path class="flow" d="M236 150 H752"/>

  <path d="M278 268 H312" stroke="#533d7a" stroke-width="2" marker-end="url(#ahv)"/>
  <path d="M558 268 H592" stroke="#533d7a" stroke-width="2" marker-end="url(#ahv)"/>
  <path d="M830 268 H864" stroke="#533d7a" stroke-width="2" marker-end="url(#ahv)"/>
  <path class="flowv" d="M278 268 H860"/>

  <!-- Flywheel vertical feedback loop arrows -->
  <path d="M976 184 V238" stroke="#533d7a" stroke-width="2" stroke-dasharray="4 4" marker-end="url(#ahv)"/>
  <path d="M138 242 V188" stroke="#256e54" stroke-width="2" stroke-dasharray="4 4" marker-end="url(#ahg)"/>

  <!-- Row 1: Layers 1-7 -->
  <rect x="40" y="118" width="196" height="66" rx="12" fill="#121b30" stroke="#5ee0d6" stroke-opacity="0.5"/>
  <text x="138" y="140" text-anchor="middle" class="h">L1 &amp; L4 · OS + Zero-Copy</text>
  <text x="138" y="158" text-anchor="middle" class="s">Autoware 2.0 · ROS 2 Jazzy/Lyrical</text>
  <text x="138" y="173" text-anchor="middle" fill="#5ee0d6" font-size="10" font-weight="700">iceoryx2 · Zenoh · dora-rs</text>

  <rect x="272" y="118" width="206" height="66" rx="12" fill="#181436" stroke="#a24bf5" stroke-opacity="0.6"/>
  <text x="375" y="140" text-anchor="middle" class="h">L2 &amp; L6 · E2E / VLA Policy</text>
  <text x="375" y="158" text-anchor="middle" class="s">AutoE2E · Meteor · Alpamayo 2</text>
  <text x="375" y="173" text-anchor="middle" fill="#c084fc" font-size="10" font-weight="700">TensorRT 10.8 · ONNX RT 1.22</text>

  <rect x="514" y="118" width="210" height="66" rx="12" fill="#102234" stroke="#60a5fa" stroke-opacity="0.6"/>
  <text x="619" y="140" text-anchor="middle" class="h">L5 · SLAM, NMPC &amp; RSS</text>
  <text x="619" y="158" text-anchor="middle" class="s">GLIM (MIT) · Lanelet2 · acados</text>
  <text x="619" y="173" text-anchor="middle" fill="#93c5fd" font-size="10" font-weight="700">ad-rss-lib · CommonRoad · BT</text>

  <rect x="760" y="118" width="298" height="66" rx="12" fill="#0d2922" stroke="#34d399" stroke-width="1.8"/>
  <text x="909" y="140" text-anchor="middle" class="h">L7 · DBW &amp; Hardware Safety</text>
  <text x="909" y="158" text-anchor="middle" fill="#bbf7d0" font-size="10.5">opendbc/panda (ISO 26262 C) · SocketCAN</text>
  <text x="909" y="173" text-anchor="middle" fill="#6ee7b7" font-size="10" font-weight="800">Autoware MRM · Redundancy Switcher</text>

  <!-- Row 2: Layer 8 Flywheel -->
  <rect x="40" y="242" width="238" height="52" rx="12" fill="#14182e" stroke="#a24bf5" stroke-opacity="0.45"/>
  <text x="159" y="264" text-anchor="middle" class="h">1. Log &amp; Replay (MCAP)</text>
  <text x="159" y="281" text-anchor="middle" class="s">Lichtblick · Rerun v0.44 · PlotJuggler</text>

  <rect x="316" y="242" width="242" height="52" rx="12" fill="#14182e" stroke="#a24bf5" stroke-opacity="0.45"/>
  <text x="437" y="264" text-anchor="middle" class="h">2. Mine &amp; Annotate</text>
  <text x="437" y="281" text-anchor="middle" class="s">FiftyOne · CVAT · Potato · Label Studio</text>

  <rect x="596" y="242" width="234" height="52" rx="12" fill="#14182e" stroke="#60a5fa" stroke-opacity="0.5"/>
  <text x="713" y="264" text-anchor="middle" class="h">3. Physics &amp; 3DGS Sim</text>
  <text x="713" y="281" text-anchor="middle" class="s">CARLA UE5 · AWSIM · AlpaSim+NuRec</text>

  <rect x="868" y="242" width="190" height="52" rx="12" fill="#12242c" stroke="#5ee0d6" stroke-opacity="0.55"/>
  <text x="963" y="264" text-anchor="middle" class="h">4. Closed-Loop CI</text>
  <text x="963" y="281" text-anchor="middle" class="s">NAVSIM v2 · Bench2Drive · HUGSIM</text>
</svg>"""


def make_middleware_and_licenses() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="474" viewBox="0 0 1000 474" role="img" aria-labelledby="title desc">
  <title id="title">Zero-Copy Middleware Matrix &amp; 3-Layer Commercial License Audit Firewall</title>
  <desc id="desc">Left panel compares zero-copy IPC and middleware options for 4+ GB/s multi-camera streams (iceoryx2, Zenoh, dora-rs, eCAL, Fast DDS). Right panel summarizes the 3-Layer Commercial License Audit Firewall separating permissive MIT/Apache-2.0/BSD-3 code from LGPL dynamic-link libraries and GPL/Non-Commercial weight and dataset traps.</desc>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#130e27"/><stop offset="1" stop-color="#081f2a"/></linearGradient>
    <linearGradient id="brand" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#a24bf5"/><stop offset="0.5" stop-color="#5ee0d6"/><stop offset="1" stop-color="#34d399"/></linearGradient>
    <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#ffffff" stroke-opacity="0.035"/></pattern>
    <style>
      text {{ font-family: {FONT}; }}
      .h {{ fill: #ffffff; font-size: 13.5px; font-weight: 800; }}
      .s {{ fill: #9aa7bf; font-size: 11px; }}
      .beat {{ animation: beat 3s ease-in-out infinite; }}
      @keyframes beat {{ 0%, 100% {{ stroke-opacity: 0.45; }} 50% {{ stroke-opacity: 1; }} }}
      @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
    </style>
  </defs>
  <rect width="1000" height="474" rx="22" fill="url(#bg)"/>
  <rect width="1000" height="474" rx="22" fill="url(#grid)"/>
  <rect x="1" y="1" width="998" height="472" rx="21" fill="none" stroke="url(#brand)" stroke-opacity="0.55" stroke-width="1.6"/>

  <text x="34" y="42" fill="#5ee0d6" font-size="11.5" font-weight="800" letter-spacing="2.4">SYSTEMS ENGINEERING &amp; COMPLIANCE · LATE 2026 PRODUCTION GUARDRAILS</text>
  <text x="34" y="74" fill="#ffffff" font-size="24" font-weight="900">Zero-Copy Middleware (&gt;4 GB/s) &amp; Commercial License Firewall</text>

  <!-- LEFT PANEL: Middleware & IPC -->
  <rect x="30" y="96" width="462" height="350" rx="16" fill="#0d1628" stroke="#2c4460"/>
  <text x="48" y="124" fill="#7ff0e3" font-size="12" font-weight="800" letter-spacing="1.8">MIDDLEWARE &amp; ZERO-COPY IPC</text>

  <rect x="46" y="138" width="430" height="54" rx="10" fill="#102530" stroke="#5ee0d6" class="beat"/>
  <text x="60" y="160" class="h">Eclipse iceoryx2 (Rust Zero-Copy)</text>
  <text x="60" y="178" class="s">Sub-µs intra-host shared memory · dozens of GB/s · rmw alpha</text>

  <rect x="46" y="200" width="430" height="54" rx="10" fill="#151936" stroke="#a24bf5" stroke-opacity="0.6"/>
  <text x="60" y="222" class="h">Zenoh (rmw_zenoh_cpp · Jazzy / Lyrical)</text>
  <text x="60" y="240" class="s">Replaces DDS multicast over Wi-Fi, VPN, cloud-edge &amp; multi-AV</text>

  <rect x="46" y="262" width="430" height="54" rx="10" fill="#121e33" stroke="#60a5fa" stroke-opacity="0.55"/>
  <text x="60" y="284" class="h">dora-rs v1.0 (Apache Arrow + CUDA IPC)</text>
  <text x="60" y="302" class="s">Rust/Python AI dataflow DAGs + Zenoh clustering (Apache-2.0)</text>

  <rect x="46" y="324" width="430" height="52" rx="10" fill="#12192b" stroke="#3b4d6b"/>
  <text x="60" y="345" class="h">Fast DDS / Cyclone DDS &amp; Eclipse eCAL</text>
  <text x="60" y="363" class="s">Universal ROS 2 default; watch serialization jitter on 6 raw cams</text>

  <rect x="46" y="384" width="430" height="48" rx="10" fill="#0d2622" stroke="#34d399" stroke-opacity="0.5"/>
  <text x="60" y="404" fill="#6ee7b7" font-size="11.5" font-weight="800">ROS 2 LYRICAL (MAY 2026 · LTS 2031)</text>
  <text x="60" y="421" class="s">EventsCBGExecutor (−10–15% CPU) · circular --max-bag-files</text>

  <!-- RIGHT PANEL: 3-Layer License Audit Firewall -->
  <rect x="508" y="96" width="462" height="350" rx="16" fill="#0d1628" stroke="#2c4460"/>
  <text x="526" y="124" fill="#f472b6" font-size="12" font-weight="800" letter-spacing="1.8">3-LAYER COMMERCIAL LICENSE FIREWALL</text>

  <!-- Green Permissive Zone -->
  <rect x="524" y="138" width="430" height="84" rx="12" fill="#0d2922" stroke="#34d399" stroke-width="1.6"/>
  <text x="540" y="161" fill="#6ee7b7" font-size="12" font-weight="800">SAFE · PERMISSIVE COMMERCIAL CORE (MIT / APACHE / BSD)</text>
  <text x="540" y="182" class="s" style="fill:#cbd5e1">Autoware 2.0 · Apollo · openpilot · GLIM · Lanelet2 · CommonRoad</text>
  <text x="540" y="200" class="s" style="fill:#cbd5e1">Qwen-Drive-1.0 · Open3D · Rerun · CVAT · Xtreme1 · MCAP · ONNX RT</text>

  <!-- Amber LGPL Zone -->
  <rect x="524" y="234" width="430" height="82" rx="12" fill="#2a1d10" stroke="#f5b041" stroke-width="1.6"/>
  <text x="540" y="257" fill="#fde68a" font-size="12" font-weight="800">CAUTION · DYNAMIC LINKING / RESTRICTED CLAUSES</text>
  <text x="540" y="278" class="s" style="fill:#e2e8f0">LGPL-2.1: ad-rss-lib, CasADi (dynamic link; watch OSQP 0.5/0.6 ABI)</text>
  <text x="540" y="296" class="s" style="fill:#e2e8f0">PhysicalAI-AV: internal AV dev OK; no redistribution / Sec. 3 terms</text>

  <!-- Red GPL / Non-Commercial Trap Zone -->
  <rect x="524" y="328" width="430" height="104" rx="12" fill="#2b121c" stroke="#ef4444" stroke-width="1.8" class="beat"/>
  <text x="540" y="351" fill="#fda4af" font-size="12" font-weight="800">BLOCKING · GPL COPYLEFT &amp; NON-COMMERCIAL TRAPS</text>
  <text x="540" y="372" class="s" style="fill:#fecdd3">GPL Copyleft: ORB-SLAM3 (GPLv3), FAST-LIVO2 (GPLv2), SUSTechPOINTS</text>
  <text x="540" y="391" class="s" style="fill:#fecdd3">NC Weights: DiffusionDrive (Model Card), Alpamayo 1, AutoE2E ckpts</text>
  <text x="540" y="410" class="s" style="fill:#fecdd3">NC Data: nuScenes, Waymo Open, Argoverse 2 (research only!)</text>
</svg>"""


def make_track_40yr_evolution_and_vmodel() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="348" viewBox="0 0 1100 348" role="img" aria-labelledby="title desc">
  <title id="title">40-Year AV Architectural Evolution (1985–2026) &amp; Interlocking Safety Stack</title>
  <desc id="desc">Top band tracks four eras of autonomous vehicle architectures from Era 1 dynamic vision and ALVINN (1985-1995), Era 2 DARPA modular L4 and HD maps (2005-2023), Era 3 planning-oriented E2E and diffusion (2023-2025), to Era 4 generative world models and reasoning VLAs (2025-2026). Bottom band illustrates the interlocking V-Model and five safety assurance frameworks: ISO 26262 FuSa, ISO 21448 SOTIF, ISO 34503 ODD, ANSI/UL 4600 GSN/SPIs, and Mobileye RSS.</desc>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#110c24"/><stop offset="0.55" stop-color="#0d182d"/><stop offset="1" stop-color="#08232c"/></linearGradient>
    <linearGradient id="brand" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#a24bf5"/><stop offset="0.5" stop-color="#60a5fa"/><stop offset="1" stop-color="#5ee0d6"/></linearGradient>
    <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#ffffff" stroke-opacity="0.035"/></pattern>
    <marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#5ee0d6"/></marker>
    <marker id="ahg" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#34d399"/></marker>
    <style>
      text {{ font-family: {FONT}; }}
      .h {{ fill: #ffffff; font-size: 13px; font-weight: 800; }}
      .s {{ fill: #9aa7bf; font-size: 10.5px; }}
      .flow {{ fill: none; stroke: #5ee0d6; stroke-width: 2.6; stroke-dasharray: 4 18; stroke-linecap: round; animation: flow 1.5s linear infinite; }}
      .flowg {{ fill: none; stroke: #34d399; stroke-width: 2.2; stroke-dasharray: 4 20; stroke-linecap: round; animation: flow 2.1s linear infinite; }}
      @keyframes flow {{ to {{ stroke-dashoffset: -44; }} }}
      @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
    </style>
  </defs>
  <rect width="1100" height="348" rx="22" fill="url(#bg)"/>
  <rect width="1100" height="348" rx="22" fill="url(#grid)"/>
  <rect x="1" y="1" width="1098" height="346" rx="21" fill="none" stroke="url(#brand)" stroke-opacity="0.55" stroke-width="1.8"/>

  <text x="34" y="40" fill="#c084fc" font-size="11.5" font-weight="800" letter-spacing="2.4">AV ENGINEERING MASTERY BLUEPRINT · 1985–2026</text>
  <text x="34" y="68" fill="#ffffff" font-size="23" font-weight="900">Four Eras of Autonomy &amp; the Interlocking 5-Standard Safety Envelope</text>

  <!-- Band 1: 4 Historical Eras -->
  <rect x="24" y="84" width="1052" height="122" rx="16" fill="#a24bf5" fill-opacity="0.06" stroke="#a24bf5" stroke-opacity="0.4"/>
  <text x="42" y="106" fill="#d8b4fe" font-size="11" font-weight="800" letter-spacing="2">ARCHITECTURAL EVOLUTION (1985–2026) · CONVERGING ON HYBRID REASONING + FORMAL SAFETY</text>

  <!-- Band 2: Interlocking Safety & V-Model -->
  <rect x="24" y="220" width="1052" height="108" rx="16" fill="#34d399" fill-opacity="0.06" stroke="#34d399" stroke-opacity="0.4"/>
  <text x="42" y="242" fill="#6ee7b7" font-size="11" font-weight="800" letter-spacing="2">INTERLOCKING SAFETY ASSURANCE &amp; V-MODEL (MIL → SIL → PIL → HIL → VIL → SHADOW FLEET)</text>

  <!-- Wires BEHIND boxes -->
  <path d="M270 156 H298" stroke="#2d5264" stroke-width="2.2" marker-end="url(#ah)"/>
  <path d="M530 156 H558" stroke="#2d5264" stroke-width="2.2" marker-end="url(#ah)"/>
  <path d="M790 156 H818" stroke="#2d5264" stroke-width="2.2" marker-end="url(#ah)"/>
  <path class="flow" d="M270 156 H814"/>

  <path d="M234 282 H256" stroke="#1e5645" stroke-width="2" marker-end="url(#ahg)"/>
  <path d="M442 282 H464" stroke="#1e5645" stroke-width="2" marker-end="url(#ahg)"/>
  <path d="M650 282 H672" stroke="#1e5645" stroke-width="2" marker-end="url(#ahg)"/>
  <path d="M858 282 H880" stroke="#1e5645" stroke-width="2" marker-end="url(#ahg)"/>
  <path class="flowg" d="M234 282 H876"/>

  <!-- Era Boxes -->
  <rect x="40" y="118" width="230" height="74" rx="12" fill="#14182e" stroke="#60a5fa" stroke-opacity="0.5"/>
  <text x="155" y="139" text-anchor="middle" fill="#93c5fd" font-size="10.5" font-weight="800">ERA 1 · 1985–1995</text>
  <text x="155" y="157" text-anchor="middle" class="h">Dynamic Vision &amp; ALVINN</text>
  <text x="155" y="174" text-anchor="middle" class="s">VaMoRs-P (1600 km) · Covariate shift</text>

  <rect x="302" y="118" width="228" height="74" rx="12" fill="#14182e" stroke="#a24bf5" stroke-opacity="0.55"/>
  <text x="416" y="139" text-anchor="middle" fill="#d8b4fe" font-size="10.5" font-weight="800">ERA 2 · 2005–2023</text>
  <text x="416" y="157" text-anchor="middle" class="h">Modular L4 &amp; HD Maps</text>
  <text x="416" y="174" text-anchor="middle" class="s">Stanley · Boss · Autoware · Apollo</text>

  <rect x="562" y="118" width="228" height="74" rx="12" fill="#122034" stroke="#5ee0d6" stroke-opacity="0.6"/>
  <text x="676" y="139" text-anchor="middle" fill="#7ff0e3" font-size="10.5" font-weight="800">ERA 3 · 2023–2025</text>
  <text x="676" y="157" text-anchor="middle" class="h">Planning-Oriented E2E</text>
  <text x="676" y="174" text-anchor="middle" class="s">UniAD · VAD · FSD v12 · DiffusionDrive</text>

  <rect x="822" y="118" width="238" height="74" rx="12" fill="#0d2922" stroke="#34d399" stroke-width="1.8"/>
  <text x="941" y="139" text-anchor="middle" fill="#6ee7b7" font-size="10.5" font-weight="800">ERA 4 · 2025–2026</text>
  <text x="941" y="157" text-anchor="middle" class="h">World Models &amp; VLAs</text>
  <text x="941" y="174" text-anchor="middle" fill="#bbf7d0" font-size="10.5">EMMA · Alpamayo-R1 · GAIA-3 · Gen-6</text>

  <!-- 5 Interlocking Standards -->
  <rect x="40" y="254" width="194" height="58" rx="11" fill="#102229" stroke="#34d399" stroke-opacity="0.55"/>
  <text x="137" y="276" text-anchor="middle" class="h">ISO 26262 (FuSa)</text>
  <text x="137" y="294" text-anchor="middle" class="s">HARA · ASIL A–D · HW Faults</text>

  <rect x="260" y="254" width="182" height="58" rx="11" fill="#102229" stroke="#5ee0d6" stroke-opacity="0.55"/>
  <text x="351" y="276" text-anchor="middle" class="h">ISO 21448 (SOTIF)</text>
  <text x="351" y="294" text-anchor="middle" class="s">4 Areas · AI Limits · Misuse</text>

  <rect x="468" y="254" width="182" height="58" rx="11" fill="#102229" stroke="#60a5fa" stroke-opacity="0.55"/>
  <text x="559" y="276" text-anchor="middle" class="h">ISO 34503 (ODD)</text>
  <text x="559" y="294" text-anchor="middle" class="s">Scenery · Env · Dynamic</text>

  <rect x="676" y="254" width="182" height="58" rx="11" fill="#151936" stroke="#a24bf5" stroke-opacity="0.6"/>
  <text x="767" y="276" text-anchor="middle" class="h">ANSI / UL 4600</text>
  <text x="767" y="294" text-anchor="middle" class="s">GSN Safety Case · Live SPIs</text>

  <rect x="884" y="254" width="176" height="58" rx="11" fill="#0d2922" stroke="#34d399" stroke-width="1.6"/>
  <text x="972" y="276" text-anchor="middle" class="h">Mobileye RSS</text>
  <text x="972" y="294" text-anchor="middle" fill="#bbf7d0" font-size="10.5">5 Formal Safety Bounds</text>
</svg>"""


def make_chart_postmortem_invariants() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="486" viewBox="0 0 1000 486" role="img" aria-labelledby="title desc">
  <title id="title">Forensic AV Post-Mortem Failure Chains Mapped to the 10 Non-Negotiable Invariants</title>
  <desc id="desc">Left panel summarizes four major real-world and methodological failure chains: Uber ATG Tempe 2018 (class-flicker track reset and disabled AEB), Cruise San Francisco 2023 (unverified MRC pullover dragging and non-disclosure), Tesla Autopilot 2016/2018 (SOTIF foreseeable misuse), and AD-MLP / Causal Confusion / L2 Mode Averaging. Right panel summarizes the 10 Non-Negotiable Engineering Invariants that prevent every failure mode.</desc>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#140d24"/><stop offset="1" stop-color="#081f29"/></linearGradient>
    <linearGradient id="brand" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ef4444"/><stop offset="0.45" stop-color="#f5b041"/><stop offset="1" stop-color="#34d399"/></linearGradient>
    <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#ffffff" stroke-opacity="0.035"/></pattern>
    <style>
      text {{ font-family: {FONT}; }}
      .h {{ fill: #ffffff; font-size: 13px; font-weight: 800; }}
      .s {{ fill: #cbd5e1; font-size: 10.8px; }}
      .m {{ fill: #9aa7bf; font-size: 10.5px; }}
      .beat {{ animation: beat 3s ease-in-out infinite; }}
      @keyframes beat {{ 0%, 100% {{ stroke-opacity: 0.45; }} 50% {{ stroke-opacity: 1; }} }}
      @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
    </style>
  </defs>
  <rect width="1000" height="486" rx="22" fill="url(#bg)"/>
  <rect width="1000" height="486" rx="22" fill="url(#grid)"/>
  <rect x="1" y="1" width="998" height="484" rx="21" fill="none" stroke="url(#brand)" stroke-opacity="0.55" stroke-width="1.6"/>

  <text x="34" y="42" fill="#fda4af" font-size="11.5" font-weight="800" letter-spacing="2.4">FORENSIC FAILURE POST-MORTEMS · SYSTEMS ANTI-PATTERNS → HARDENED INVARIANTS</text>
  <text x="34" y="72" fill="#ffffff" font-size="23" font-weight="900">Why AV Fleets Fail in the Real World &amp; the 10 Non-Negotiable Rules</text>

  <!-- LEFT PANEL: Historic & Methodological Post-Mortems -->
  <rect x="28" y="94" width="464" height="366" rx="16" fill="#0d1527" stroke="#3c2638"/>
  <text x="46" y="120" fill="#fda4af" font-size="11.8" font-weight="800" letter-spacing="1.8">REAL-WORLD CRASHES &amp; BENCHMARK TRAPS</text>

  <rect x="44" y="134" width="432" height="72" rx="11" fill="#2b121c" stroke="#ef4444" stroke-width="1.5" class="beat"/>
  <text x="58" y="155" fill="#fecdd3" font-size="12.5" font-weight="800">1. Uber ATG Tempe (2018 · NTSB/HAR-19/03)</text>
  <text x="58" y="174" class="s">Class flicker reset tracking history (5.6 s → impact); braking</text>
  <text x="58" y="191" class="s">suppressed until 1.3 s; Volvo FCW/AEB disabled; no DMS.</text>

  <rect x="44" y="216" width="432" height="72" rx="11" fill="#2b121c" stroke="#ef4444" stroke-width="1.5"/>
  <text x="58" y="237" fill="#fecdd3" font-size="12.5" font-weight="800">2. Cruise SF Dragging (2023 · arXiv:2406.05281)</text>
  <text x="58" y="256" class="s">Accelerated past VRU conflict; unverified MRC pullover dragged</text>
  <text x="58" y="273" class="s">pedestrian 20 ft (7.7 mph) + non-disclosure → $2M fines &amp; recall.</text>

  <rect x="44" y="298" width="432" height="68" rx="11" fill="#2a1d10" stroke="#f5b041" stroke-width="1.4"/>
  <text x="58" y="319" fill="#fde68a" font-size="12.5" font-weight="800">3. Tesla Autopilot (2016 / 2018 · SOTIF Misuse)</text>
  <text x="58" y="338" class="s">High-reliability L2 induces human supervision collapse when</text>
  <text x="58" y="355" class="s">ODD boundaries are oversold &amp; attention monitoring is weak.</text>

  <rect x="44" y="376" width="432" height="70" rx="11" fill="#1b1534" stroke="#a24bf5" stroke-width="1.4"/>
  <text x="58" y="397" fill="#d8b4fe" font-size="12.5" font-weight="800">4. Methodological Traps (AD-MLP · Copycat · L2)</text>
  <text x="58" y="416" class="s">Blind ego MLP matches E2E on open-loop L2; causal confusion;</text>
  <text x="58" y="433" class="s">mode averaging; VLA mismatch; PTP sync &amp; native ABI rot.</text>

  <!-- RIGHT PANEL: 10 Non-Negotiable Engineering Invariants -->
  <rect x="508" y="94" width="464" height="366" rx="16" fill="#0d1527" stroke="#1e4d40"/>
  <text x="526" y="120" fill="#6ee7b7" font-size="11.8" font-weight="800" letter-spacing="1.8">10 NON-NEGOTIABLE AGENT INVARIANTS (BLOCKING)</text>

  <rect x="524" y="134" width="432" height="114" rx="11" fill="#0d2922" stroke="#34d399" stroke-width="1.5"/>
  <text x="538" y="154" fill="#6ee7b7" font-size="11.5" font-weight="800">RUNTIME &amp; POST-COLLISION SAFETY (INV 1–4)</text>
  <text x="538" y="173" class="s">1. Decouple kinematic track persistence from semantic labels.</text>
  <text x="538" y="191" class="s">2. Keep HW-isolated safety monitors (panda C / ASIL-D AEB).</text>
  <text x="538" y="209" class="s">3. Gate post-crash MRC on 360° clearance + wheel-slip check.</text>
  <text x="538" y="227" class="s">4. Enforce defensive VRU margins at adjacent-lane conflicts.</text>

  <rect x="524" y="258" width="432" height="90" rx="11" fill="#102234" stroke="#5ee0d6" stroke-width="1.5"/>
  <text x="538" y="278" fill="#7ff0e3" font-size="11.5" font-weight="800">GEOMETRY, SYNC &amp; CLOSED-LOOP GATES (INV 5–7)</text>
  <text x="538" y="297" class="s">5. Use Lie manifolds SO(3)/SE(3) — zero Euclidean angle adds.</text>
  <text x="538" y="315" class="s">6. Audit PTP timestamps, deskewing &amp; 6- vs. 9-axis IMU first.</text>
  <text x="538" y="333" class="s">7. Reject open-loop L2; gate on Bench2Drive / NAVSIM / Waymax.</text>

  <rect x="524" y="358" width="432" height="88" rx="11" fill="#151936" stroke="#a24bf5" stroke-width="1.5"/>
  <text x="538" y="378" fill="#d8b4fe" font-size="11.5" font-weight="800">MULTI-MODAL AI, CADENCE &amp; SPIs (INV 8–10)</text>
  <text x="538" y="397" class="s">8. Fight mode averaging via dropout, diffusion/flow &amp; RL/DPO.</text>
  <text x="538" y="415" class="s">9. Separate slow VLA reasoning from fast control + RSS shield.</text>
  <text x="538" y="433" class="s">10. Bind ISO/SOTIF/UL4600 claims to live SPIs &amp; full disclosure.</text>
</svg>"""


def main() -> None:
    print("Generating 11 educational track, full-stack & mastery SVGs...")
    write_svg(MEDIA_TRACKS / "track-racing-apex.svg", make_track_racing_apex())
    write_svg(MEDIA_TRACKS / "track-offroad-terrain.svg", make_track_offroad_terrain())
    write_svg(MEDIA_TRACKS / "track-hardware-usb3.svg", make_track_hardware_usb3())
    write_svg(MEDIA_TRACKS / "track-training-nrrft.svg", make_track_training_nrrft())
    write_svg(MEDIA_TRACKS / "track-research-ecosystem.svg", make_track_research_ecosystem())
    write_svg(MEDIA_TRACKS / "track-core-navigator.svg", make_track_core_navigator())
    write_svg(MEDIA_TRACKS / "track-svg-design-system.svg", make_track_svg_design_system())
    write_svg(MEDIA_TRACKS / "track-8layer-fullstack.svg", make_track_8layer_fullstack())
    write_svg(MEDIA_CHARTS / "chart-middleware-and-licenses.svg", make_middleware_and_licenses())
    write_svg(MEDIA_TRACKS / "track-40yr-evolution-and-vmodel.svg", make_track_40yr_evolution_and_vmodel())
    write_svg(MEDIA_CHARTS / "chart-postmortem-invariants.svg", make_chart_postmortem_invariants())
    print("All 11 track, full-stack & mastery SVGs generated and XML-validated!")


if __name__ == "__main__":
    main()
