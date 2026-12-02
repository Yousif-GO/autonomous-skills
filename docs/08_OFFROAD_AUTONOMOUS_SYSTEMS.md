# Off-Road Autonomous Driving Systems (2025–2026): Commercial Landscape, Academic Frontier, Open Ecosystem & Competition Strategies

<p align="center">
  <img src="../Media/tracks/track-offroad-terrain.svg" alt="08_OFFROAD_AUTONOMOUS_SYSTEMS" width="100%">
</p>

> **Navigation:** [📚 All Manuals](./README.md) · [🚜 Off-Road Track](../skills/offroad/README.md) · [🏠 Repo Home](../README.md)

Between late 2024 and December 2026, off-road autonomous driving shifted from constrained single-OEM pilot fleets toward **scaled mixed-fleet commercialization** and **foundation-model-driven perception**. Commercially, capital and industrial partnerships concentrated around **retrofit-first heavy equipment autonomy** and **embodiment-agnostic physical AI**, while academic research moved beyond static geometric occupancy grids toward foundation-vision traversability, velocity-conditioned dynamics, 3D Gaussian occupancy, and GNSS-denied radar/thermal fusion.

> **Three Structural Evidence Limits (2025–2026):**
> 1. Commercial productivity gains, safety records, and active fleet counts are predominantly **vendor-reported** rather than independently audited.
> 2. Official **ELROB 2026** summaries name winning teams but omit sensor suites and algorithmic details.
> 3. Per-task quantitative tables from the **ORAD-3D** preprint were inaccessible; coverage is grounded in its verified dataset schema, size (57,000 frames), and five-task benchmark structure.

---

## 1. Commercial Landscape by Off-Road Vertical (2025–2026)

Two commercial dynamics define the sector:
1. **Retrofit-First Wedge:** Fleet owners avoid stranding multi-hundred-thousand-dollar legacy machinery. Reversible bolt-on kits are projected to hold **55.11%** of the global autonomous tractor market in 2026 (Fortune Business Insights) and anchor Bedrock Robotics, Gravis Robotics, Pronto, Sabanto, Bluewhite, and Carbon Robotics.
2. **Software Margin Outperformance:** Automated mining software is shifting from perpetual licenses to per-hour subscriptions delivering **>70% gross margins**, versus **25–35%** on steel-intensive trucks and loaders (Mordor Intelligence).

### Market Sizing Snapshot
- **Agriculture:** Autonomous tractors estimated at \$3.00B (2025) → **\$3.59B (2026)** → \$14.98B by 2034 (19.56% CAGR; L2/L3 = 69.46% in 2026; Fortune Business Insights). Broader ag robotics (incl. drones) ~\$9.5B in 2026 (ground ~\$2.1B, 3,400 units; Robotics Center). U.S. autonomous tractors \$0.87B → \$0.99B (2026), with LiDAR/radar modules growing at **22.6% CAGR** through 2031 (Mordor Intelligence).
- **Mining & Quarrying:** **5,684** autonomous-capable mining trucks tracked globally as of July 2026 (GlobalData); 4,600 annual deliveries in 2025 lifting trucks from \$3.53B → **\$5.07B (2026)** (GM Insights). Broader autonomous mining equipment \$4.24B → **\$4.71B (2026)** → \$11.06B by 2034 (11.27% CAGR; electric/battery growing at 15.71% CAGR; underground growing faster than open-pit at 10.59% CAGR).
- **Construction Earthmoving:** Captured the heaviest VC concentration (5 startups took **66%** of sector capital).

### Commercial Matrix (2025–2026)

| Company | Vertical | Autonomy Stack / Platform | Sensor & Architecture Approach | Key 2025–2026 Commercial & Funding Milestones |
|---|---|---|---|---|
| **John Deere** | Agriculture / Quarries | 2nd-Gen Autonomy Kit, G5 Advanced, Autonomy Precision Upgrade | 16-camera 360° stereo vision (8R/8RX/9R/9RX & 460 P-Tier ADT); adds **LiDAR** on 5ML orchard tractor for dense canopy; 2 cams/side on electric mower | CES 2025 rollout; acquired **GUSS Automation** (Sept 2025) & **Orchard AI** (Nov 2026) |
| **AgXeed** | Agriculture | AgBot T2 7 Series (230 hp, 7.8–8.2t, <30 kPa, 9t lift), 5.115T2, TraXwise | Diesel-electric tracked/wheeled; LiDAR, radar, ultrasonic, contact bumper, ISOBUS/TIM | Launched T2 7 (Nov 2025; 80 ha in 20 h @ 9–12 km/h); 3rd consecutive **TOTYBot** (Nov 2026); Carbon LaserWeeder integration in Denmark |
| **Carbon Robotics** | Agriculture | Carbon AutoTractor Retrofit (Deere 6R/8R/8RX/8RT), **Large Plant Model (LPM)**, Carbon Autonomy Ready | Vision + LPM (150M labeled plants, >100 crops, 15 countries) + real-time remote human operator exception handling | AutoTractor (Apr 2025), LPM (Feb 2026), closed-loop implement control w/ Great Plains HT1100 (2026 Farm Progress Show) |
| **Sabanto / Bluewhite / Agtonomy / Bonsai / Burro / Monarch** | Agriculture | Retrofit kits (`vOS`/`vPFM`/`vMC`; Pathfinder GEN 4 + Compass; Agtonomy; Amiga; MK V) | GNSS/RTK + cameras + obstacle sensors; Bluewhite adds LiDAR; Bonsai vision-first (>40 systems); Burro 1-pass vineyard AMRs (−30% walking) | Sabanto Precision Planting Gen 3 20\|20 per-row fault control (Oct 2026); Kubota–Agtonomy orchards (Nov 2026); Monarch MK V (\$217M total, Jan 2026); AGCO mixed-fleet kits (Mar 2025); CNH Raven spreader (−15% overlap, May 2025) |
| **Caterpillar** | Mining / Quarries | MineStar Command (Hauling, Dozing [1:4 operator ratio], Drilling, UG) | Multi-sensor radar/LiDAR/GPS + AI fleet analytics; FieldAI collaboration | **>13B tonnes** & 455M km with zero reported operating injuries (Sept 2026); Fortescue WA renewal (Mar 2026; 1,500 km remote Perth ops); Carmeuse & Luck Stone quarries |
| **Komatsu** | Mining / Quarries / Forestry | FrontRunner AHS; Smart Quarry Autonomous (w/ Pronto); Centipede forestry | Ultra-class AHS (>23% share); quarry vision + optional LiDAR/radar + Starlink | **1,000th** ultra-class truck & >11.5B tonnes (Apr 2026); Smart Quarry w/ Pronto (Aug 2025); **Tier IV** ADT deal (Nov 2026) |
| **Pronto AI (Atoms Mining)** | Mining / Quarries | OEM-Agnostic Retrofit AHS (tiered vision/LiDAR/radar editions; no fixed control room/site network) | Physics-first vision base + optional LiDAR/radar + Starlink; **ISO 26262 ASIL-D** safety via SafeAI | Acquired **SafeAI** (Jul 2025); >2M tons at Heidelberg Lake Bridgeport (8 mos); **Hitachi (LANDCROS)** global MoU (Jul 2026) |
| **Epiroc / Sandvik / Hexagon** | Mining (Surface & UG) | Epiroc LinkOA & Deep Automation; Sandvik AutoMine (Toro LH514E); Hexagon VIS (Oct 2026) | **3D LiDAR SLAM** 750 m underground (+3–4 h/day post-blast re-entry) & UG-to-surface transition | Epiroc >500M tonnes at Roy Hill (Nov 2026), Fortescue electric fleet (Apr 2025), UG-to-surface demo (Jun–Sep 2026); Barrick Nevada 15:1 truck-to-supervisor ratio |
| **Bedrock Robotics** | Construction | Bedrock Operator (same-day reversible 20–80t excavator retrofit) | LiDAR + cameras + onboard compute; E2E ML trained on tens of thousands of field hours | **\$950M+ raised** (\$270M Series B Feb 2026; \$600M Series C @ **\$4.1B val** Nov 2026); paid operator-less U.S. deployments (Aug 2026) w/ Sundt, Zachry, Haydon, etc. |
| **Gravis Robotics / TerraFirma / Built Robotics** | Construction | Gravis RACK ("Anywhere Autonomy", 6 OEMs) & Copilot; Built RPD 35 solar pile driver (224 piles/load) | Multi-sensor terrain-aware excavation (+30% claimed throughput) | Gravis **\$223M raised** (\$200M Series A Aug 2026, Conexpo 2026 U.S. launch); TerraFirma \$100M Series A (Jul 2026); Built (\$112M) + Penn xLAB dataset deal (Jun 2026) |
| **Kodama / NFA** | Forestry | Kodama physical AI thinning; NFA harvester perception ADAS | Under-canopy LiDAR for real-time tree detection, DBH, basal area & thinning lanes | Kodama \$14M total, >100k tons in 6 mos; NFA Navigare Ventures backing, Q3 2025 launch (>5,000 hrs) |
| **Overland AI / Forterra / Aeroarc** | Defense / GPS-Denied | OverDrive / OverWatch / Overture / SPARK / ULTRA (35 mph) / IBEX; Forterra AutoDrive + Lancer ATV | High-speed mapless, GPS-denied off-road; Forterra uses **Ouster REV8 OS1 Max** | Overland \$132M raised, \$34.3M Army breaching contracts (Sep 2026); Forterra \$500M+, >100 Lancers & **1,426 Ukraine missions** (88 CasEvac) |
| **Kodiak Robotics** | Oilfield Off-Road | Kodiak Driver (customer-owned driverless heavy trucks) | Modular multi-sensor stack on unpaved Permian Basin lease roads | First autonomous **triple-trailer (>135 tons)** w/ Atlas Energy (Jul 2026); scaling to 100 trucks by mid-2027 |
| **FieldAI** | Multi-Domain Physical AI | **Field Foundation Models (FFMs)** & physics-grounded Belief World Model | Embodiment-agnostic, uncertainty-aware 3D affordance reasoning without maps/GPS (critiques 2D-reliant VLAs) | \$405M raised (Aug 2025, \$2B val); media-reported \$700M round @ \$10B val (Oct 2026, unconfirmed); Cat, Ouster, Boston Dynamics, Hyundai, Innovo Dubai |

*(Also notable: Volvo TA15 w/ 150 kW autonomous charging, Scania tippers at Rio Tinto Dampier, XCMG ZNK95 to −40 °C, KAMAZ Jupiter 30, FORT Robotics >19,500 wireless E-stop units announcing SPAC in Aug 2026.)*

---

## 2. Sensor & Perception Architecture for Degraded Environments

Off-road platforms must retain uptime through airborne dust, mud-coated optics, heavy vibration, vegetation occlusion, darkness, and GNSS jamming/canopy blockage:

1. **76–81 GHz 4D Imaging Radar as Primary All-Weather Anchor:** Penetrates dust, rain, mud, smoke, and tall grass while supplying range, azimuth, elevation, and direct Doppler velocity with no moving parts. Key 2026 hardware/benchmarks: **Arbe Off-Highway 4D Imaging Radar**, **bitsensing AIR4D** (raw data for camera fusion), **Continental ARS 548 RDI** (`STONE`), and **Sensrad Hugin A3** (48×48 MIMO). *(140 GHz radar remains R&D until 2030–2035.)*
2. **Shock-Resilient Digital, Multi-Spectral & FMCW LiDAR + Thermal IR:** Field stacks favor solid-state/digital LiDAR (**Ouster REV8**, used by Forterra and FieldAI). Technology roadmaps track polarization-diverse multi-wavelength LiDAR (85.4% material classification) and TRL 7–8 FMCW 4D Doppler LiDAR. In heavy smoke or pitch darkness, CMU AirLab fuses **thermal cameras** with **MSO (Multispectral-Inertial State Estimator)** and **SuperOdometry** into 3D voxel maps.
3. **Metric Monocular Depth Trade-Offs (Low-Cost UGVs):** `LARIAD/Offroad-Nav` (`arXiv:2604.03096`, 90 sim + 9 real runs) and `X-DIABLO-X/DRISHTI` pair `Depth Anything V2` with per-frame ground-plane metric fitting + edge-outlier filtering into 2.5D elevation maps. *Measured limitation:* sharing one GPU cut `elevation_mapping_cupy` update rate from **16 Hz (LiDAR) → 6 Hz (RGB)**, and success dropped to **10%** on the hardest 30 m multi-turn slope.

---

## 3. Academic Frontier (2025–2026): Four Converging Pillars

<p align="center">
  <img src="../Media/charts/chart-offroad-traversability.svg" alt="Off-Road Foundation & VLM-Hybrid Traversability Gains" width="100%">
</p>

Comprehensive survey: *Journal of Field Robotics* (March 2026), `chaytonmin/Survey-Autonomous-Driving-in-Unstructured-Environments`.

### Pillar 1: Self-Supervised, Foundation-Vision & VLM-Hybrid Traversability
- **Label-Free VFM Adaptation:** ETH RSL `Wild Visual Navigation` (AURO 2025), `RoadRunner` (4× BEV latency cut: 500 → 140 ms on DARPA RACER desert data), CMU AirLab **`Velociraptor`** (frozen DINOv2 projected into 3D voxels → **−57% human interventions** on 400–3,150 m courses; 1-min onboard adaptation beats LiDAR-only by +30% and cross-env vision by +60%), `Online Prototype Adaptation` (10 Hz, 5.5 km), `IMOST`, `SALON` (ICRA 2025).
- **Physically Grounded VLM + Classical Hybrids:**
  - **`PIVOT`** (Barfoot Group, Sept 2026): Keeps fast geometric planning nominal and selectively queries a grounded VLM to revise local costmaps for C-BIT* → raises mixed-terrain autonomy from **59.6% → 97.0%** (grass 12.3% → 100%, woods 22.7% → 92.6%), eliminating all 8 geometry-only false stops.
  - **`VAMOS`** (RA-L 2026 / CoRL 2025): PaliGemma2-3B VLM planner + embodiment-specific affordance critics (Spot, HOUND) → **3× higher** single-robot success.
  - Complementary: `OmniVLA` (8B) / `OmniVLA-RL`, `ZeST` (uncertainty-aware VLM posterior), `CAT` (USP, IROS 2026 Capability-Aware Traversability).

### Pillar 2: Motion-Aware & 3D Gaussian Representations + OOD Safety
- **`MAT` (Motion-Aware Traversability, SAIR Lab, RSS 2026):** Predicts velocity-conditioned truncated Gaussian terrain costs in 1 perception pass and evaluates velocity analytically online → vehicles jump ditches/slow for curbs, **cutting detours by 75%**.
- **Dense 3D Occupancy & Priors:** Georgia Tech `GaussianFormer3D` (ICRA 2026, lower VRAM LiDAR+camera 3D Gaussian occupancy), MIT `INR Terrain Traversability` (Nov 2025), CMU `Structured Perception for Dynamics` (CoRL 2026) & `Global Traversability Priors` (IROS 2026).
- **OOD Safety:** MIT `Anomalies by Synthesis` (ICRA 2025 diffusion anomaly detection), `PIETRA` (RA-L 2025 physics-informed evidential DL), `ProTrav` (probabilistic elevation uncertainty), `CUSP` (CUSUM change-point perception alarms), `When to Ask for Help` (Nov 2026 aerial refinement trigger).

### Pillar 3: High-Speed Dynamics, Terramechanics & Risk-Aware Control
- **Risk-Aware Stochastic Control:** `Risk-Aware MPPI with Posterior-Function Sampling` (Dec 2026) holds online GP residual functions fixed across the entire horizon via Random Fourier Features and evaluates parallel GPU **CVaR** of obstacle-clearance shortfall (avoiding stepwise i.i.d. underestimation). Paired with **Safe Model Predictive Diffusion**, **Dynamic Parabolic CBFs** (ICRA 2026), and MIT `Streaming Flow Policy` (CoRL 2025 Oral).
- **Physics-Informed Dynamics & World Models:** 1-lap semi-parametric + variational GP ID cuts lateral velocity / yaw-rate error by **90.0% / 81.6%** in sim and **54.0% / 59.4%** on hardware (Nov 2026). GMU **`Verti-WM`** (Sept 2026) cuts prediction error 34.6% vs. data-driven and 21.7% vs. physics-only while accelerating RL **23.6×**.
- **Runtime Terramechanics Assurance:** Lightweight **Bekker pressure-sinkage monitor** (Oct 2025) with analytical upper-confidence bounds runs decoupled from the planner to enforce sinkage/rollover margins and trigger firm-ground fallback; kinematics-vs-odometry slip detector caught **148/148** slip events with 2 false positives across 56 runs.

### Pillar 4: Leading University & Institutional Labs (2025–2026)
- **CMU AirLab/RI** (Scherer, Wang, Triest): `Velociraptor`, MSO thermal SLAM, `TartanGround`, CoRL/IROS 2026.
- **ETH Zurich RSL** (Hutter, Cadena, Frey): `WVN`, `RSL-RL`, `GrandTour` (2026), `elevation_mapping_cupy v2.2.0`, ELROB 2026 Best Science Innovation.
- **GMU RobotiXX & UMD** (Xiao, Manocha): `Verti-Bench` (RSS 2025), `PIETRA`, `Verti-WM`, `MorFiC`, `TransCurriculum`, 4th & 5th BARN Challenges.
- **MIT** (Roy, How, Tedrake): `Anomalies by Synthesis`, `Streaming Flow Policy`, `INR Traversability`.
- **Barfoot Group (Toronto):** `PIVOT`, Doppler 360° radar localization.
- **UW & Overland AI / Georgia Tech LunarLab / Bonn PRBonn / Laval NorLab / Fraunhofer IOSB + UniBW Munich / CSIRO Data61 + ACFR / LTU / UCR / UPenn GRASP+xLAB / Mines / USP.**

---

## 4. Open-Source Stack, Hugging Face Models & Datasets

### Core GitHub Repositories & Simulators
- **GPU Mapping & Odometry:** `leggedrobotics/elevation_mapping_cupy` (**v2.2.0** ROS 2 Jazzy: deterministic GPU kernels, **55.3–64.2% p95 latency cut** on RTX 4090, 602×602 dilation 8.70 → **0.59 ms**; ROS-free `_core`), `PRBonn/kiss-icp` (+ `manankharwar/fusioncore` UKF), `UCR-Robotics/AG-LOAM` (COMPAG 2025, MIT), `cocel-postech/genz-lio`, `ntnu-arl/mimosa` (radar velocity factors).
- **Navigation, Planning & Control:** `LARIAD/Offroad-Nav` (Isaac Sim 4.5 + Depth Anything V2 + TEB), `X-DIABLO-X/DRISHTI` (single-RGB D* Lite + MC-dropout), `sair-lab/mat` (RSS 2026), `lunarlab-gatech/GaussianFormer3D` (ICRA 2026), `leggedrobotics/wild_visual_navigation`, `ZJU-FAST-Lab/seb_naver`, `UM-ARM-Lab/pytorch_mppi` (KMPPI), **Nav2 MPPI (`mppic`)**, `HongbiaoZ/autonomous_exploration_development_environment`.
- **Multi-Physics Simulators:** **`projectchrono/chrono` (Release 10.0.0, BSD-3)** — deformable SCM soil, SPH granular terrain, ray-traced sensors, `Chrono-Gymnasium`/`ChronoAgentic`; **`RobotiXX/Verti-Bench`** (100 real-boulder worlds × 10 tasks, 9 vehicle scales, `BenchGen.pth`).

### Hugging Face Models
- `nvidia/Alpamayo2-Edge` (2.65B VLA, tagged `off-road-autonomy` on `NVlabs/alpamayo2-edge`, Thor ≥16 GB VRAM), `NHirose/omnivla-original` (8B), `mateoguaman/vamos` (PaliGemma2-3B + affordances, CC BY-NC 4.0), `XYZ9843/GOOSE-M2F` (3rd ICRA 2026, 70.08% composite mIoU), `roboticslaburjc-org/cross-dataset-visual-offroad-segmentation` (Apache-2.0, 17 GB), `CAT-IROS-2026/cat`, `vla-model/construction-multimodel-dataset` (`yolo26_sem_construction.pt`), `mvdelibas/mars-terrain-seg-s5mars-yolo11s`.
- **Vision Backbones:** `DINOv3` (`ViT-L/16`, `ViT-H+`, `ConvNeXt-L`), `SigLIP2-Giant`, `SAM3`, `InternImage-H`, `Depth Anything V2-Small` — beat legacy ImageNet backbones by **+6 to +13+ mIoU** outdoors.

### Open Off-Road Datasets (2024–2026)
- **`ORAD-3D`** (ICRA 2026, `chaytonmin/ORAD-3D-Dataset-For-Off-Road-AD`): 57k frames, all weather/night, 5 benchmarks (2D free-space, 100×100×16 3D occupancy, GPS path planning, VLM, world models).
- **`STONE`** (ICRA 2026, `konyul/STONE`, HF `Voxel51/STONE`): 279 scenes, 6× Basler RGB + Hesai OT128 + **3× Continental ARS 548 4D radars**, 4-class 200×200×16 3D voxel traversability.
- **`GOOSE` / `GOOSE-Ex`** (`goose-dataset.de`, CC BY-SA): ~15k frames / 13k+ scans across 4 platforms (MuCAR-3, Liebherr R924 ALICE, Spot v1/v2), RGB/NIR/Thermal/LiDAR, 64 fine / 11 coarse classes.
- **`GOOSELoc`** (HF `Skyy93/GOOSELoc`): 9,356 4-season scenes + 0.20 m/px aerial orthophotos for GNSS-denied cross-view localization.
- **`FoMo`** (`fomo.norlab.ulaval.ca`, Mar 2026): 64 km boreal forest across 12 deployments (37 °C span, >1 m snow), 2× LiDAR, FMCW radar, stereo+mono RGB.
- **`LiDARDustX`** (ICRA 2025, `vincentweikey/LiDARDustX`): 30k frames from 6 LiDARs in dusty mines explicitly labeling Dust, Noise, Rainwater, Ruts.
- **`AutoMine-Nav`** (`DeSCI-aca/AutoMine-Nav`), **`DigiForests`** (`PRBonn/digiforests`) & **`TreeScope`** (`Voxel51/treescope-vat0723-multimodal`), **`AG-LOAM`** (18 farm seqs, 150 GB), **`Construction-Site-Traversability`** (`Voxel51/Construction-Site-Traversability`, 63k RGB+LiDAR, 28 classes), **`GrandTour`** / **`WildScenes`** / **`WildCross`** (metric depth), **`TartanDrive 2.0`** / **`TartanGround`**, **`MineInsight v2`**, **`OffRoadSynth`** (6,170 domain-matched synthetic images beat large generic pretraining when fine-tuned on real data).

---

## 5. Competitions (2025–2026) & Empirically Proven Winning Strategies

### A. ICRA 2025 & 2026 GOOSE 2D/3D Challenges — 6 Proven Perception Levers

<p align="center">
  <img src="../Media/charts/chart-goose-2d-backbones.svg" alt="ICRA 2026 GOOSE 2D Fine-Grained Outdoor Segmentation Backbones" width="100%">
</p>
Top 2026 2D FGSS entries beat the SegFormer baseline (29.22% composite mIoU) by **>45 points**:
1. **Self-Supervised / VLM Pretraining > Raw Parameter Count:** Replacing ConvNeXt with `DINOv3 ViT-L/16 + ViT-Adapter` jumped MIP Lab (1st) by **+13.12 mIoU** (56.68% → 69.80% dev). Under fixed Mask2Former, HFUT-LION (2nd, 75.40% test ensemble) proved `DINOv3 ViT-H+` (840M, 74.68%), `SigLIP2-Giant` (72.90%), and even `DINOv3-ConvNeXt-L` (200M, 70.40%) all beat a 3.0B ImageNet-22k `SwinV2-Giant` (66.05%).
2. **Coarse-Hierarchy Auxiliary Supervision:** Linear classifier on DINOv3 `[CLS]` supervising 11 coarse super-categories added **+1.40 mIoU** (69.80% → 71.20%).
3. **Query-Based Mask Decoders + 1024×1024 Crops:** `Mask2Former` beat `SegFormer` by **+9.1 mIoU** at 512×512; doubling crops to **1024×1024** added another **+5.9 mIoU** (+7.4 fine, +4.5 coarse).
4. **Long-Tail Imbalance Countermeasures:** Aggressive photometric distortion (brightness/contrast/saturation/hue jitter), **EMA weights** (0.9995, +1.12 mIoU), Distribution-Balanced Loss, Rare-Class Copy-Paste (85%), and dynamic IoU-aware reweighting dramatically lift tiny hazards (`debris`, `wire`, `obstacle`, `human`).
5. **Overlapping Tiling + Smooth Blending + Multi-Scale Flip TTA:** `GOOSE-M2F` gained **+10.57 mIoU** (59.51% → 70.08%) purely at inference via 896×896 sliding windows (stride 384), 2D Gaussian logit blending, and 4-scale × 2-flip TTA (~12× latency → distill for onboard use).
6. **Platform-Conditioned Prompt Tuning for Heterogeneous 3D LiDAR (`PTv3 + PPT`):** ICRA 2025 3D winner EARTHBRAIN (**82.0% mIoU**, up to **+22.59% mIoU** over baseline PTv3) used decoupled platform normalization (`car`, `alice`, `spot`) + CLIP language-anchored class alignment (`PPT-LA`) or decoupled heads (`PPT-DA`).

> **Critical Pure-Vision Blind Spot:** Even the #1 ICRA 2026 DINOv3 ensemble dropped to **57.98% IoU on Water** (3rd-place GOOSE-M2F fell to 33.9%) and scored ~0% on ultra-rare classes (`moss`, `tree-root`). Never treat 2D segmentation as a standalone obstacle detector.

### B. DARPA RACER (Completed Jan 2026; 4-UGV Swarm Oct 2026)
- Performers: UW/Overland AI and NASA JPL/Offroad Autonomy/Georgia Tech/Duality Robotics. Logged **395.8 km** across >55 runs up to **40.2 km/h** on Polaris RFVs and 12-ton Textron M5 tracked RHPs.
- **3 Takeaways:** (1) Hardware-decoupled autonomy stack porting across light UGVs and 12-ton tracked vehicles; (2) rapid in-field perception retraining as "soft" alt-PNT under GNSS denial (Fort Irwin); (3) autonomous mobility + detection with explicit human-in-the-loop engagement approval (Fort Knox Oct 2026 4-UGV swarm).

### C. 4th & 5th BARN Challenges (ICRA 2025 & 2026) — 100% Classical Physical Dominance
- Clearpath Jackal (2D LiDAR, 2 m/s), 300 sim courses + unseen physical "cold trials" (5 min setup, zero fine-tuning).
- **For two straight years, 100% of physical finalists used non-ML classical stacks:** 2025 winner SSRL (`S³-FISVFH`); 2026 winner **Team IN2BOT** (7/9 physical wins) paired **A\*** + **Corner-Aware Lookahead** (biasing lookahead outward on sharp corners) + **VFH\*** directly on LiDAR clearance + fuzzy velocity + **safety barrier**. Venue RF interference broke offboard comms → **strictly onboard autonomy required**.

### D. FRE 2025/2026, ELROB 2026 & IGVC 2025/2026
- **FRE 2026:** Team Acorn (HS Osnabrück) repeated as overall champion; differentiation shifted from algorithm generation to **multidisciplinary systems integration** (mechanical tolerances, sensor timing, ISOBUS actuation, field recovery).
- **ELROB 2026:** Winners included InterRoC (Convoying), Telerob (SAR/CasEvac), ELP & Roboverse Reply (Recon), Diehl Ziesel (Mule), and **ETH Zurich RSL** (Best Science Innovation).
- **IGVC 2025/2026:** Late GPS/integration delays prevented design-winning robots from starting AutoNav — confirming hardware/timing integration discipline as decisive.

---

## 6. Five-Point Strategic Off-Road Engineering Playbook (2026)

1. **Separate Real-Time Geometric Safety from High-Level Semantic Reasoning:** Run fast GPU elevation mapping (`elevation_mapping_cupy`), classical/MPPI control, and physics-bounded safety barriers (`Bekker` monitor / CBFs) continuously; invoke VLMs (`PIVOT`, `VAMOS`), VFMs, or world models selectively for semantics & OOD scenes.
2. **Architect for Optical Blinding from Day One:** Anchor uptime on **76–81 GHz 4D imaging radar** + **thermal IR** alongside shock-resilient digital LiDAR and stereo cameras (never rely on 2D RGB alone given 57.98% Water IoU and dust/smoke attenuation).
3. **Invest Perception Budgets in Foundation Pretraining, Photometric Diversity & Cross-Platform Norm:** `DINOv3`/`SigLIP2`/`SAM3` + 1024×1024 crops + aggressive photometric distortion + EMA + `PTv3 + PPT` outperform scaling supervised parameter counts or hoarding clear-weather frames.
4. **Condition Traversability on Kinematics, Velocity & Uncertainty:** Replace static height thresholds with velocity/capability-conditioned traversability (`MAT`, `CAT`, `Verti-WM`) and propagate horizon-consistent GP residual uncertainty into **CVaR-MPPI** rollouts.
5. **Commercialize via Mixed-Fleet Retrofits & High-Ratio Remote Supervision:** Reversible bolt-on kits paired with remote exception handling (15:1 mine supervision or live remote operators) solve immediate unit economics while collecting proprietary physical-interaction training data.
