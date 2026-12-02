# Hardware & Openpilot Baseline (Comma Four, Jetson Orin NX 16GB, Chestnut eGPU)

<p align="center">
  <img src="../Media/tracks/track-hardware-usb3.svg" alt="01_HARDWARE_AND_OPENPILOT_BASELINE" width="100%">
</p>

> **Navigation:** [📚 All Manuals](./README.md) · [🔧 Hardware Track](../skills/hardware-and-openpilot/README.md) · [🏠 Repo Home](../README.md)

This document details the exact hardware specifications, openpilot 0.9.8–0.11.2 architectural evolution, MADS lateral-only decoupling, offline navigation primitives, and thermal/power constraints for building on top of a **comma four**.

---

## 1. Comma Four Hardware Specification & Ceilings

According to comma.ai's product specifications, the **comma four** packs the compute, sensor suite, and functionality of the legacy comma 3X into one-fifth the physical volume, optimized for quiet sustained thermal operation on the windshield.

| Hardware Subsystem | Comma Four Specification | Implication for Custom ML & External Compute |
|---|---|---|
| **SoC & GPU** | Qualcomm Snapdragon 845 MAX; community hardware guides list Adreno 630 GPU and ~29.9 GB/s peak internal bandwidth | ~9.6× lower internal bandwidth than an external desktop RX 9060; restricts on-device inference to compact `tinygrad` models |
| **System RAM** | Exact RAM capacity is not disclosed on comma.ai's official product page | Insufficient for multi-billion-parameter VLMs; external compute is required for large driving or reasoning models |
| **Road & Cabin Cameras** | Dual road-facing cameras (wide + narrow long-range; third-party reports list ~120° wide FOV) + 1 interior IR driver-monitoring camera; inherits comma 3X's OX03C10 2.5 MP (1920×1280) 140 dB HDR sensors | Strictly forward-looking road perception (no side/rear coverage); 6-camera BEV checkpoints require front-only adaptation or extra cameras; wide + narrow pair is **not** a matched wide-angle binocular stereo pair |
| **Ports & Vehicle Bus** | OBD-C (native CAN FD via SPI-connected integrated Red Panda) + auxiliary USB 3.1 Gen 2 port | Auxiliary USB 3 port supports 700 MB/s bulk DMA frame streaming (Chestnut) or JetLink host compute over USB 3 |
| **Sensors & Storage** | 128 GB built-in storage (~10 hours rolling video), 3D accelerometer/gyroscope, high-precision GPS, LTE, Wi-Fi, 1.9" OLED | Supplies fused PoseKalman odometry (`locationd`), CAN state (`CarState`), and synchronized `rlog.zst` + `fcamera.hevc` + `ecamera.hevc` logs for offline training |

---

## 2. Openpilot Architectural Evolution (0.9.8 → 0.11.2)

Between March 2025 and October 2026, three major shifts inside openpilot transformed external-compute and custom-policy development:

1. **openpilot 0.9.8 (March 2025) — tinygrad & Qualcomm ISP Offload:**
   - Replaced Qualcomm SNPE/thneed with **tinygrad** on the Snapdragon GPU.
   - Offloaded raw Bayer camera processing to the Qualcomm ISP, processing both road cameras in **0.1 ms** while saving **10 ms** of end-to-end latency and **500 mW** of power.
2. **openpilot 0.10.0 (Aug 2025) → 0.11.0 (Mar 2026) → 0.11.2 (Aug–Oct 2026) — World-Model RL:**
   - Transitioned from pure behavioral cloning to reinforcement learning inside a learned driving simulator (reported by community documentation as a 4B-parameter training world model).
3. **openpilot 0.11.2 — 880M Chestnut-Class Models & USB 3 Frame Streaming (PR #38684):**
   - Introduced **880M-parameter** "chestnut-class" driving models (~15× parameters and ~55× compute of the 0.11.1 on-device model).
   - Enabled full-frame road-camera copying over the auxiliary USB 3 port, unlocking both comma's Chestnut eGPU and community USB 3 hosts like **zoompilot/jetlink** on NVIDIA Jetson.
   - *Model Artifact Note:* Commits after openpilot `#38930` frequently ship only precompiled tinygrad `.pkl` binaries without ONNX exports. **`zoompilot/jetlink-model-index`** runs an hourly CI pipeline matching `.pkl` tensor fingerprints byte-for-byte back to ONNX models.

---

## 3. Edge Compute Comparison: Comma Four vs. Jetson Orin Nano vs. Jetson Orin NX 16GB vs. Chestnut eGPU

<p align="center">
  <img src="../Media/charts/compare-hardware-compute.svg" alt="Edge Compute Comparison: Memory Capacity & Bandwidth" width="100%">
</p>

> **Critical Hardware Clarification:** NVIDIA's **Jetson Orin Nano** caps at **8 GB RAM** (67 TOPS INT8 sparse in Super Mode, **no hardware video encoder**). The 16 GB Nano-form-factor module is the **Jetson Orin NX 16GB**.

| Spec / Capability | Comma Four (Standalone) | Jetson Orin Nano Super 8GB | Jetson Orin NX 16GB (Super Mode) | Comma Chestnut eGPU (RX 9060 8GB) |
|---|---|---|---|---|
| **Compute (Peak)** | SD845 MAX / Adreno 630 | 67 TOPS (INT8 sparse) | **157 TOPS (INT8 sparse)** | Desktop RDNA4 GPU (RX 9060) |
| **Memory Capacity** | Mobile LPDDR (undisclosed) | 8 GB unified LPDDR5 | **16 GB unified LPDDR5** | 8 GB GDDR6 VRAM |
| **Memory Bandwidth** | ~29.9 GB/s | ~102 GB/s (68–102 GB/s) | **102.4 GB/s** | **288 GB/s** |
| **Video Encode / DLA** | Qualcomm ISP/HVX | No HW video encoder | **HW H.265/AV1 enc/dec + 2× NVDLA v2** | AMD VCN |
| **Power Profile** | Windshield thermal budget | Up to 25 W Super Mode | 15 W / 25 W / **40 W MAXN SUPER** (JetPack 6.2+/7.2) | USB4/PCIe (ASM2464PD) + 12V eGPU |
| **Software Ecosystem** | tinygrad / openpilot | CUDA, TensorRT, ROS 2, JetLink | **CUDA, TensorRT, ROS 2, JetLink, Frenetix, llama.cpp** | AMD-only tinygrad (official openpilot 0.11.2) |
| **Best Use Case** | Daily baseline + data logging | Budget JetLink 880M host | **Custom dual-loop research stack + VLM + planner + JetLink** | Turnkey official openpilot 880M big models ($249 dock / $899 ready-to-drive) |

### In-Cabin Thermal & Power Engineering for Jetson Orin NX 16GB
- **Severe Thermal Derating at 40 W:** Fanless industrial Orin NX enclosures rated to **55 °C** ambient at 15–25 W drop to a **35 °C ambient limit at 40 W**.
- **Mitigation:** Use an actively cooled automotive/robotics enclosure (e.g., **Seeed reComputer Robotics J4012**, rated −20 °C to 60 °C with 19–54 V DC wide input) and configure an automatic fallback to the **25 W** power profile during peak summer cabin heat.
- **Storage:** Orin NX modules have **no onboard eMMC** — boot from an industrial-temp NVMe SSD.
- **Power & Cabling:** Use a dedicated automotive 12 V → 19–24 V (≥60 W) DC-DC converter with ignition management (completely isolated from comma four's OBD-C power) and a shielded **USB 3 data cable** (every connector/hub must support USB 3; charge-only cables fail).

---

## 4. Lateral-Only Decoupling (MADS), Navigation Primitives, & Fork Matrix

Stock openpilot couples lateral steering (ALC) and longitudinal speed (ACC) under one engagement state. Community forks decouple them cleanly:

| Openpilot Fork | Lateral-Only Implementation | Navigation & Map Capabilities | External Compute / Model Ecosystem |
|---|---|---|---|
| **sunnypilot** (2025 rewrite; synced with openpilot 0.11.1+ in June 2026) | **MADS** (Modular Assistive Driving System) + **NNLC** (Neural Network Lateral Control) | Integrates `@pfeiferj`'s **`mapd`** offline OpenStreetMap layer for Speed Limit Assist & Map-based Turn Speed Control (MTSC) | On-device Driving Model Manager (80+ models) |
| **FrogPilot** | **Always-On Lateral** with granular on-device toggles | Navigation/map settings & dynamic UI model switching | Curated FrogPilot-Resources model/asset hub |
| **zoompilot** (sunnypilot fork; all sunnypilot cars + enhanced Mazda EPS) | **MADS** + Speed-Dependent Self-Tune across 7–9 velocity bands | Inherits sunnypilot/openpilot `mapd` offline map tiles (`map_ways.py`) | Native **`jetlink`** client for 880M big models over USB 3 (Jetson, Mac, Linux, mobile) |
| **StarPilot** | Community openpilot features across comma 3, 3X, and four | Galaxy UI model/system management | Native **JetLink** protocol 3 + community Chestnut support |

### Navigation & Control Interfaces Inside Openpilot
- **Navigate on openpilot:** Injects destination map context into `modeld` (gated behind Experimental mode in stock openpilot) so the policy keeps left/right at highway forks and exits.
- **`Desire` Command Vector:** Standard `modeld` input accepts a **100-value `Desire` vector** (5 seconds of maneuver intent), traffic convention, and historical curvatures. This is the cleanest, safest interface for injecting high-level navigation decisions from an external VLM or Behavior Tree.
- **Panda Hardware Safety Gate (`opendbc/safety/`):** `controlsd` runs at **100 Hz**, while the integrated Red Panda independently enforces vehicle-specific steering torque ceilings, torque ramp rates, driver override detection, and watchdog timeouts aligned with **ISO 11270** and **ISO 15622** (max lateral actuation constrained to 0.9 s per 1 m lateral deviation).
- **Regulatory Context:** Openpilot remains a supervised Level 2 ADAS under active federal scrutiny following a September 2026 NHTSA investigation into comma.ai crashes. Keeping longitudinal control under human/stock ACC via MADS and leaving `opendbc/safety/` + driver monitoring completely untouched is mandatory.
