# Complete 2024–2026 Autonomous Driving Research Index (Papers, GitHub Repos & Hugging Face)

<p align="center">
  <img src="../Media/tracks/track-research-ecosystem.svg" alt="Complete 2024-2026 Autonomous Driving Research Ecosystem" width="100%">
</p>

> **Navigation:** [📚 All Manuals](./README.md) · [🧭 Skills Map](../skills/README.md) · [🏠 Repo Home](../README.md)

A curated, verified primary-source index spanning **127 open-source GitHub repositories**, **81 canonical & 2024–2026 arXiv research papers**, and **33 Hugging Face models & datasets** across **Foundations/Math/SLAM/3DGS**, **Full-Stack Middleware/Sim/Data Flywheel**, **On-Road / Edge ADAS & Robotaxis**, **Autonomous Racing**, and **Off-Road & Field Robotics**.

> **Automated Offline Archiver:** Pull any subset (or all) of these repos, PDFs, and Hugging Face metadata cards locally with:
> ```bash
> AD_WORKSPACE=/path/to/ad-workspace python3 scripts/download_ad_research_pack.py --domain all
> # Or filter by domain: --domain street | racing | offroad | fullstack | foundations
> ```

---

## 1. Open-Source GitHub Repositories (127 Projects Across All Domains)

### A. On-Road Openpilot, Edge Compute & Full-Stack AD Platforms
| Repository | Organization | Focus & License |
|---|---|---|
| [`commaai/openpilot`](https://github.com/commaai/openpilot) | comma.ai | Open-source L2 driving system (`tinygrad`, ISP offload, world-model RL, USB 3 streaming) — MIT |
| [`commaai/opendbc`](https://github.com/commaai/opendbc) | comma.ai | Vehicle CAN DBCs & Red Panda **ISO 11270 / ISO 15622** hardware safety layer — MIT |
| [`sunnypilot/sunnypilot`](https://github.com/sunnypilot/sunnypilot) | sunnypilot | MADS lateral-only decoupling, NNLC, `mapd` offline OSM integration — MIT |
| [`422415/FrogPilot`](https://github.com/422415/FrogPilot) | FrogPilot | Always-On Lateral, granular UI tuning & asset hub — MIT |
| [`zoompilot/jetlink`](https://github.com/zoompilot/jetlink) | zoompilot | USB 3 offloading of 880M openpilot models to Jetson, Mac, Linux & mobile with `< 1.0 s` fallback |
| [`zoompilot/jetlink-model-index`](https://github.com/zoompilot/jetlink-model-index) | zoompilot | Hourly CI fingerprinting post-`#38930` `.pkl` binaries back to ONNX models |
| [`klebeer/openpilot-local-finetune`](https://github.com/klebeer/openpilot-local-finetune) | Community | Local CUDA / Apple Silicon `driving_policy.onnx` fine-tuning on `rlog.zst` via `openpilot.distill` |
| [`autowarefoundation/autoware`](https://github.com/autowarefoundation/autoware) | Autoware Foundation | Industry-standard ROS 2 open-source autonomous driving software stack — Apache-2.0 |
| [`autowarefoundation/auto_e2e`](https://github.com/autowarefoundation/auto_e2e) | Autoware Foundation | 79.9M 10 Hz camera-first BEVFormer V2 + GRU reactive planner (optional map raster) — Apache-2.0 code |
| [`ApolloAuto/apollo`](https://github.com/ApolloAuto/apollo) | Baidu Apollo | Full L4 autonomous driving platform (Apollo 10.0 supports single NVIDIA Orin) — Apache-2.0 |
| [`ApolloAuto/Apollo-Vision-Net`](https://github.com/ApolloAuto/Apollo-Vision-Net) | Baidu Apollo | Multi-camera BEVFormer + Occupancy training codebase — Apache-2.0 |
| [`ApolloAuto/Apollo-Vision-Net-Deployment`](https://github.com/ApolloAuto/Apollo-Vision-Net-Deployment) | Baidu Apollo | PyTorch → ONNX → TensorRT BEV/occupancy edge deployment plugins — Apache-2.0 |

### B. Frontier VLAs, World-Action Models & E2E Planners (2024–2026)
| Repository | Organization | Focus & License |
|---|---|---|
| [`QwenLM/Qwen-Drive-1.0`](https://github.com/QwenLM/Qwen-Drive-1.0) | Alibaba Qwen / HUST | Unified `Qwen3.5-4B` VLM + BEV 3D probe + 1.1B flow-matching planner — **Apache-2.0** |
| [`NVlabs/alpamayo1.5`](https://github.com/NVlabs/alpamayo1.5) | NVIDIA Research | 10B Cosmos-Reason2 causal reasoning VLA + diffusion action decoder — Apache-2.0 code |
| [`NVlabs/alpasim`](https://github.com/NVlabs/alpasim) | NVIDIA Research | Closed-loop neural autonomous driving simulator — Apache-2.0 |
| [`NVlabs/Hydra-MDP`](https://github.com/NVlabs/Hydra-MDP) | NVIDIA Research | Multi-target Hydra-distillation from human + rule-based teachers into compact edge planners |
| [`AutoLab-SAI-SJTU/SparseWAM`](https://github.com/AutoLab-SAI-SJTU/SparseWAM) | SJTU AutoLab | Single-front-camera World Action Model (16 register tokens/frame; 92.6 PDMS) |
| [`motional/SpanVLA`](https://github.com/motional/SpanVLA) | Motional | Sparse-KV flow-matching VLA + **NR-RFT** negative-recovery reinforcement fine-tuning |
| [`xiaomi-research/recogdrive`](https://github.com/xiaomi-research/recogdrive) | Xiaomi EV / HUST | ICLR 2026 reinforced cognitive VLA (12 driving QA datasets + NAVSIM RL) |
| [`z-lab/flashdrive`](https://github.com/z-lab/flashdrive) | Z Lab | Inference acceleration cutting `Alpamayo-1.5-10B` latency 4.7× (717 → 151 ms) |
| [`OpenDriveLab/UniAD`](https://github.com/OpenDriveLab/UniAD) | OpenDriveLab | CVPR Best Paper planning-oriented unified E2E autonomous driving |
| [`hustvl/VAD`](https://github.com/hustvl/VAD) | HUST | Vectorized scene representation for efficient E2E autonomous driving |
| [`OpenDriveLab/End-to-end-Autonomous-Driving`](https://github.com/OpenDriveLab/End-to-end-Autonomous-Driving) | OpenDriveLab | Canonical IEEE T-PAMI curated index of E2E driving, world models & VLAs |
| [`Jiaaqiliu/Awesome-Training-Ecosystem-for-E2E-AD`](https://github.com/Jiaaqiliu/Awesome-Training-Ecosystem-for-E2E-AD) | Community | Living 2024–2026 taxonomy of offline RL, diffusion policies, world models & adversarial sim |

### C. University Motion Planning, VLM Gating & Industry Benchmarks
| Repository | Organization | Focus & License |
|---|---|---|
| [`TUM-AVS/Frenetix`](https://github.com/TUM-AVS/Frenetix) | TUM-AVS | C++/Fortran Frenet trajectory sampling & single-track kinematic safety shield (`pip install frenetix`) |
| [`TUM-AVS/Frenetix-Motion-Planner`](https://github.com/TUM-AVS/Frenetix-Motion-Planner) | TUM-AVS | Multi-agent closed-loop CommonRoad Frenet motion planning framework |
| [`TUM-AVS/Frenetix-RL`](https://github.com/TUM-AVS/Frenetix-RL) | TUM-AVS | PPO adaptive cost-weight tuning over deterministic Frenet primitives |
| [`CommonRoad/commonroad-io`](https://github.com/CommonRoad/commonroad-io) | TUM CPS | Scenario I/O, C++ Drivability Checker & closed-loop testing |
| [`CommonRoad/commonroad-raceline-planner`](https://github.com/CommonRoad/commonroad-raceline-planner) | TUM CPS | Minimum-curvature reference path optimization |
| [`TUMFTM/EthicalTrajectoryPlanning`](https://github.com/TUMFTM/EthicalTrajectoryPlanning) | TUM-FTM | Risk-aware ethical trajectory planning |
| [`TUM-AVS/FM-AD-Survey`](https://github.com/TUM-AVS/FM-AD-Survey) | TUM-AVS | 348+ Foundation Models in Autonomous Driving curated survey index |
| [`AIRLab-POLIMI/ActThinkAbstain`](https://github.com/AIRLab-POLIMI/ActThinkAbstain) | PoliMi AIRLab | Complexity-aware adaptive VLA gating (**Act / Think / Abstain**) — **MIT** |
| [`AIRLab-POLIMI/BTGenBot-2`](https://github.com/AIRLab-POLIMI/BTGenBot-2) | PoliMi AIRLab | 1B SLM zero-shot Behavior Tree generation & ROS 2 recovery — **MIT** |
| [`AIRLab-POLIMI/multimodal-BT`](https://github.com/AIRLab-POLIMI/multimodal-BT) | PoliMi AIRLab | Multimodal VLM → structured Behavior Tree execution layer — **MIT** |
| [`AIRLab-POLIMI/ROAMFREE`](https://github.com/AIRLab-POLIMI/ROAMFREE) | PoliMi AIRLab | C++ pose-graph multi-sensor fusion & calibration |
| [`KIT-MRT/kitscenes`](https://github.com/KIT-MRT/kitscenes) | KIT-MRT | NeurIPS 2026 KITScenes Multimodal & LongTail API + OSM SD-map tooling |
| [`waymo-research/waymo-open-dataset`](https://github.com/waymo-research/waymo-open-dataset) | Waymo | Waymo Open Dataset & **WOD-E2E** (CVPR 2026) RFS benchmark — Apache-2.0 code |
| [`motional/nuplan-devkit`](https://github.com/motional/nuplan-devkit) | Motional | nuPlan 1,300+ hr closed-loop urban planning devkit — Apache-2.0 code |
| [`autonomousvision/navsim`](https://github.com/autonomousvision/navsim) | Autonomous Vision | Official NAVSIM v1/v2 PDMS & EPDMS simulation benchmark |
| [`wayveai/LingoQA`](https://github.com/wayveai/LingoQA) | Wayve | Driving VQA dataset & Lingo-Judge evaluator |
| [`wayveai/wayve_scenes`](https://github.com/wayveai/wayve_scenes) | Wayve | WayveScenes101 3DGS / NeRF novel-view synthesis benchmark — **MIT** code |
| [`argoverse/av2-api`](https://github.com/argoverse/av2-api) | Argoverse | Argoverse 2 stereo 3D, motion forecasting & map-change API — **MIT** code |
| [`Thinklab-SJTU/Bench2Drive`](https://github.com/Thinklab-SJTU/Bench2Drive) | SJTU ThinkLab | Closed-loop CARLA multi-ability E2E driving benchmark |

### D. Autonomous Racing Stacks, Perception & Simulators (2024–2026)
| Repository | Organization | Focus & License |
|---|---|---|
| [`TUMFTM/SPARK-camera-det`](https://github.com/TUMFTM/SPARK-camera-det) | TUM-FTM | 45 Hz unrectified FP16 TRT YOLO keypoints + EPnP/SQPnP racing 3D pose — **Apache-2.0** |
| [`TUMFTM/DPFT`](https://github.com/TUMFTM/DPFT) | TUM-FTM | Dual Perspective Fusion Transformer for camera–radar 3D detection |
| [`TUMFTM/TAM__msgs`](https://github.com/TUMFTM/TAM__msgs) | TUM Motorsport | ROS 2 Humble message definitions for TUM A2RL/IAC racing modules |
| [`ceccocats/tkDNN`](https://github.com/ceccocats/tkDNN) | UNIMORE Racing | C++/CUDA TensorRT engine powering UNIMORE's **4.5 ms** 7-camera A2RL batch detector |
| [`ForzaETH/race_stack`](https://github.com/ForzaETH/race_stack) | ETH Zurich PBL | Multi-time F1TENTH/RoboRacer winning open-source ROS 2/1 stack — **MIT** |
| [`forzaeth/rlpp`](https://github.com/forzaeth/rlpp) | ETH Zurich PBL | Residual RL over pure pursuit for zero-shot sim-to-real racing |
| [`dasGringuen/assetto_corsa_gym`](https://github.com/dasGringuen/assetto_corsa_gym) | UCSD / TU Graz | NeurIPS 2024 AssettoCorsaGym 64M-step offline RL/BC/MPC racing benchmark |
| [`tier4/AWSIM-Labs-with-prediction`](https://github.com/tier4/AWSIM-Labs-with-prediction) | TIER IV | Unity + ROS 2 photorealistic digital-twin simulator — Apache-2.0 code |
| [`Tinker-Twins/AutoDRIVE-F1TENTH-Sim-Racing`](https://github.com/Tinker-Twins/AutoDRIVE-F1TENTH-Sim-Racing) | AutoDRIVE | High-fidelity 3D multi-agent RL & camera sim for RoboRacer/F1TENTH |

### E. Off-Road & Field Robotics Stacks, SLAM, Traversability & Terramechanics (2024–2026)
| Repository | Organization | Focus & License |
|---|---|---|
| [`leggedrobotics/elevation_mapping_cupy`](https://github.com/leggedrobotics/elevation_mapping_cupy) | ETH Zurich RSL | **v2.2.0** ROS 2 Jazzy GPU 2.5D elevation & semantic mapping (0.59 ms dilation) |
| [`leggedrobotics/wild_visual_navigation`](https://github.com/leggedrobotics/wild_visual_navigation) | ETH Zurich RSL | Online self-supervised visual traversability from minutes of field demos |
| [`PRBonn/kiss-icp`](https://github.com/PRBonn/kiss-icp) | Univ. of Bonn | Parameter-free point-to-point LiDAR odometry (ROS 2, C++/Python) — **MIT** |
| [`PRBonn/digiforests`](https://github.com/PRBonn/digiforests) | Univ. of Bonn | ICRA 2025 longitudinal forestry 3D panoptic segmentation & DBH estimation |
| [`UCR-Robotics/AG-LOAM`](https://github.com/UCR-Robotics/AG-LOAM) | UC Riverside | COMPAG 2025 adaptive agricultural LiDAR SLAM & 150 GB benchmark — **MIT** |
| [`cocel-postech/genz-lio`](https://github.com/cocel-postech/genz-lio) | POSTECH | Degenerate off-road LiDAR-inertial odometry (ROS 2) |
| [`ntnu-arl/mimosa`](https://github.com/ntnu-arl/mimosa) | NTNU ARL | Multi-modal radar-velocity factor graph SLAM (ROS 2) |
| [`LARIAD/Offroad-Nav`](https://github.com/LARIAD/Offroad-Nav) | LARIAD | Isaac Sim 4.5 + Depth Anything V2 + `elevation_mapping_cupy` + TEB off-road stack |
| [`sair-lab/mat`](https://github.com/sair-lab/mat) | SAIR Lab | RSS 2026 **Motion-Aware Traversability** (velocity-conditioned Gaussians; −75% detours) |
| [`lunarlab-gatech/GaussianFormer3D`](https://github.com/lunarlab-gatech/GaussianFormer3D) | Georgia Tech | ICRA 2026 LiDAR-camera 3D Gaussian semantic occupancy |
| [`ZJU-FAST-Lab/seb_naver`](https://github.com/ZJU-FAST-Lab/seb_naver) | ZJU FAST-Lab | Car-like SE(2) trajectory planning on uneven terrain |
| [`UM-ARM-Lab/pytorch_mppi`](https://github.com/UM-ARM-Lab/pytorch_mppi) | Univ. of Michigan | GPU PyTorch MPPI & KMPPI (RBF/B-spline smoothing) controller |
| [`projectchrono/chrono`](https://github.com/projectchrono/chrono) | Project Chrono | **Release 10.0.0** multi-physics SCM deformable soil & SPH granular simulator — **BSD-3** |
| [`RobotiXX/Verti-Bench`](https://github.com/RobotiXX/Verti-Bench) | GMU RobotiXX | RSS 2025 vertically challenging terrain Chrono benchmark (100 boulder worlds × 10 tasks) |
| [`HongbiaoZ/autonomous_exploration_development_environment`](https://github.com/HongbiaoZ/autonomous_exploration_development_environment) | CMU | Ground autonomous exploration & GPS-denied mapping dev environment |
| [`chaytonmin/Survey-Autonomous-Driving-in-Unstructured-Environments`](https://github.com/chaytonmin/Survey-Autonomous-Driving-in-Unstructured-Environments) | JFR 2026 | Companion hub to the March 2026 *Journal of Field Robotics* off-road survey |
| [`chaytonmin/ORAD-3D-Dataset-For-Off-Road-AD`](https://github.com/chaytonmin/ORAD-3D-Dataset-For-Off-Road-AD) | ICRA 2026 | 57k-frame all-weather off-road 5-task benchmark (free-space, 3D occ, planning, VLM, WM) |
| [`konyul/STONE`](https://github.com/konyul/STONE) | ICRA 2026 | 6-cam + 128-ch LiDAR + **3× 4D radar** off-road 3D voxel traversability |
| [`vincentweikey/LiDARDustX`](https://github.com/vincentweikey/LiDARDustX) | ICRA 2025 | 30k-frame dusty open-pit mine LiDAR benchmark (Dust, Noise, Rainwater, Ruts labels) |
| [`DeSCI-aca/AutoMine-Nav`](https://github.com/DeSCI-aca/AutoMine-Nav) | Research | Multi-vehicle open-pit mining localization & navigation benchmark |

### F. Full-Stack Middleware, Zero-Copy IPC, SLAM, Control, Simulators & Data Flywheel (24 Core Projects)
| Repository | Organization | Focus & License |
|---|---|---|
| [`eclipse-iceoryx/iceoryx2`](https://github.com/eclipse-iceoryx/iceoryx2) | Eclipse Foundation | Rust thread-less true zero-copy shared-memory IPC (sub-µs for >4 GB/s cameras) — Apache-2.0 / MIT |
| [`eclipse-zenoh/zenoh`](https://github.com/eclipse-zenoh/zenoh) | Eclipse / ZettaScale | Pub/sub + query middleware replacing DDS multicast over Wi-Fi/VPN/multi-AV — EPL-2.0 / Apache-2.0 |
| [`dora-rs/dora`](https://github.com/dora-rs/dora) | dora-rs | v1.0 Rust/Python AI dataflow DAGs with zero-copy Apache Arrow & CUDA IPC — **Apache-2.0** |
| [`eclipse-ecal/ecal`](https://github.com/eclipse-ecal/ecal) | Eclipse Foundation | High-performance C++ automotive pub/sub middleware — Apache-2.0 |
| [`koide3/glim`](https://github.com/koide3/glim) | Kenji Koide | v1.2.2 GPU-accelerated sensor-agnostic multi-scan factor-graph SLAM — **MIT** |
| [`hku-mars/FAST_LIO`](https://github.com/hku-mars/FAST_LIO) | HKU MaRS | >100 Hz tightly coupled LiDAR-Inertial odometry (ikd-Tree) — GPL-2.0 (verify fork terms) |
| [`fzi-forschungszentrum-informatik/Lanelet2`](https://github.com/fzi-forschungszentrum-informatik/Lanelet2) | FZI / KIT | Canonical C++14/Python HD semantic vector map library (Autoware native) — **BSD-3-Clause** |
| [`BehaviorTree/BehaviorTree.CPP`](https://github.com/BehaviorTree/BehaviorTree.CPP) | Davide Faconti | v4.9 reactive C++17 Behavior Tree execution engine — **MIT** |
| [`acados/acados`](https://github.com/acados/acados) | Univ. of Freiburg | Real-time embedded nonlinear MPC compiler (BLASFEO/HPIPM/OSQP + `leap-c`) — **BSD-2-Clause** |
| [`intel/ad-rss-lib`](https://github.com/intel/ad-rss-lib) | Intel | v5.x Mobileye Responsibility-Sensitive Safety (RSS) Doer-Checker — **LGPL-2.1** |
| [`carla-simulator/carla`](https://github.com/carla-simulator/carla) | CARLA | 0.10.0+ Unreal Engine 5.5 simulator (Nanite/Lumen/Chaos, native `--ros2`) — **MIT** |
| [`tier4/AWSIM`](https://github.com/tier4/AWSIM) | TIER IV | Official Unity HDRP digital twin for Autoware (replaces archived `AWSIM-Labs`) — Apache-2.0 |
| [`isaac-sim/IsaacSim`](https://github.com/isaac-sim/IsaacSim) | NVIDIA | Open-sourced v5+/6.x OpenUSD PhysX/Newton simulator with NuRec 3DGS — Apache-2.0 repo |
| [`isaac-sim/IsaacLab`](https://github.com/isaac-sim/IsaacLab) | NVIDIA | v2.2+ massively parallel policy training & eval atop Isaac Sim — **BSD-3-Clause** |
| [`eclipse-sumo/sumo`](https://github.com/eclipse-sumo/sumo) | Eclipse Foundation | v1.28.0 city-scale microscopic multi-modal traffic simulator (TraCI/`libsumo`) — EPL-2.0 |
| [`esmini/esmini`](https://github.com/esmini/esmini) | esmini | C++ ASAM OpenSCENARIO 1.0–1.3 / OpenDRIVE / OSI scenario CI player — **MPL-2.0** |
| [`metadrive-simulator/metadrive`](https://github.com/metadrive-simulator/metadrive) | MetaDrive | Lightweight RL simulator + ScenarioNet real traffic import & openpilot bridge — **Apache-2.0** |
| [`waymo-research/waymax`](https://github.com/waymo-research/waymax) | Waymo | JAX-accelerated multi-agent simulator for WOSAC rollouts — Non-Commercial |
| [`hustvl/DiffusionDrive`](https://github.com/hustvl/DiffusionDrive) | HUST / Horizon | CVPR 2025 Highlight truncated diffusion E2E planner — **MIT code / NC Model Card** |
| [`FundamentalVision/SparseDrive`](https://github.com/FundamentalVision/SparseDrive) | Horizon / Community | Symmetric sparse perception + parallel motion planner (`V2` Apr 2026) — Apache-2.0 |
| [`OpenDriveLab/Vista`](https://github.com/OpenDriveLab/Vista) | OpenDriveLab | Open generalizable driving world model — Apache-2.0 |
| [`rerun-io/rerun`](https://github.com/rerun-io/rerun) | Rerun | v0.44.0 Rust `.rrd` temporal multimodal DB, MCAP import, SQL & MCP agent viewer — **MIT / Apache-2.0** |
| [`lichtblick-suite/lichtblick`](https://github.com/lichtblick-suite/lichtblick) | Lichtblick / BMW | Open-source community fork of Foxglove Studio for MCAP & ROS 2 playback — **MPL-2.0** |
| [`voxel51/fiftyone`](https://github.com/voxel51/fiftyone) | Voxel51 | Multimodal dataset curation, failure-mode slicing & 3D LiDAR views (+ Rerun plugin) — **Apache-2.0** |

### G. Canonical Math, SLAM, Perception, Tracking, 3DGS, World Models & Curriculum Trackers (31 Projects)
| Repository | Organization | Focus & License |
|---|---|---|
| [`autowarefoundation/autoware_universe`](https://github.com/autowarefoundation/autoware_universe) | Autoware Foundation | Production ROS 2 / C++ modular, hybrid & E2E L4 stack with MRM operators — Apache-2.0 |
| [`borglab/gtsam`](https://github.com/borglab/gtsam) | Georgia Tech | Factor graphs, Bayes Trees (`iSAM2`), Lie groups, GP factors & CUDA BA — BSD-3 |
| [`ceres-solver/ceres-solver`](https://github.com/ceres-solver/ceres-solver) | Google | Sparse nonlinear least squares, Levenberg–Marquardt, BA & sensor calibration — BSD-3 |
| [`osqp/osqp`](https://github.com/osqp/osqp) | OSQP | Library-free embeddable C ADMM convex QP solver for piecewise-jerk planning & MPC — Apache-2.0 |
| [`casadi/casadi`](https://github.com/casadi/casadi) | CasADi | Symbolic algorithmic differentiation & nonlinear optimal control expression graphs — LGPL-3.0 |
| [`open-mmlab/mmdetection3d`](https://github.com/open-mmlab/mmdetection3d) | OpenMMLab | Unified PyTorch 3D perception codebase (`PointPillars`, `CenterPoint`, `BEVFusion`, `MapTR`) — Apache-2.0 |
| [`AtsushiSakai/PythonRobotics`](https://github.com/AtsushiSakai/PythonRobotics) | Community | Minimal-dependency Python textbook implementations (EKF, PF, ICP, A\*, D\* Lite, RRT\*, Frenet, Stanley, LQR, MPC) — MIT |
| [`url-kaist/patchwork-plusplus`](https://github.com/url-kaist/patchwork-plusplus) | KAIST URL | >40 Hz adaptive 3D LiDAR ground segmentation (RNR, CZM, R-VPF, PCA R-GPF, A-GLE, TGR) — MIT |
| [`TixiaoShan/LIO-SAM`](https://github.com/TixiaoShan/LIO-SAM) | Tixiao Shan | Tightly coupled GTSAM factor-graph LiDAR-inertial SLAM with Scan-Context loops (9-axis IMU) — BSD-3 |
| [`UZ-SLAMLab/ORB_SLAM3`](https://github.com/UZ-SLAMLab/ORB_SLAM3) | UZ-SLAMLab | Monocular/stereo/RGB-D visual-inertial multi-map (Atlas) SLAM — GPL-3.0 |
| [`tier4/ndt_omp`](https://github.com/tier4/ndt_omp) | TIER IV | Multithreaded OpenMP Normal Distributions Transform (NDT) scan-to-map registration — BSD-2 |
| [`SMRT-AIST/fast_gicp`](https://github.com/SMRT-AIST/fast_gicp) | AIST | Multithreaded / GPU Generalized ICP (GICP / VGICP) point-cloud registration — BSD-3 |
| [`tianweiy/CenterPoint`](https://github.com/tianweiy/CenterPoint) | UT Austin | Anchor-free keypoint-center 3D LiDAR detection & velocity-projected tracking — MIT |
| [`fundamentalvision/BEVFormer`](https://github.com/fundamentalvision/BEVFormer) | Shanghai AI Lab | Spatiotemporal camera-only BEV Transformer perception (56.9% nuScenes test NDS) — Apache-2.0 |
| [`ADLab-AutoDrive/BEVFusion`](https://github.com/ADLab-AutoDrive/BEVFusion) | ADLab | LiDAR-Camera BEV fusion (69.6 mAP / 72.1 NDS; 54.0 mAP survival under LiDAR failure) — Apache-2.0 |
| [`NVlabs/FB-BEV`](https://github.com/NVlabs/FB-BEV) | NVIDIA Research | Forward-Backward BEV & `FB-OCC` 3D semantic occupancy (CVPR '23 Champion) — Apache-2.0 |
| [`hustvl/MapTR`](https://github.com/hustvl/MapTR) | HUST VL | Real-time online vectorized HD map construction (`MapTR` & `MapTRv2`) — MIT |
| [`xinshuoweng/AB3DMOT`](https://github.com/xinshuoweng/AB3DMOT) | CMU | 3D Kalman Filter + Hungarian bipartite matching baseline (207+ FPS on KITTI) — MIT |
| [`ifzhang/ByteTrack`](https://github.com/ifzhang/ByteTrack) | ByteDance | Two-stage multi-object tracking recovering occluded objects from low-score boxes — MIT |
| [`hustvl/DiffusionDriveV2`](https://github.com/hustvl/DiffusionDriveV2) | HUST VL | RL-constrained truncated anchor diffusion E2E driving planner — MIT code |
| [`zju3dv/street_gaussians`](https://github.com/zju3dv/street_gaussians) | ZJU 3DV | Dynamic urban 3D Gaussian Splatting street-scene reconstruction & rendering |
| [`ziyc/drivestudio`](https://github.com/ziyc/drivestudio) | DriveStudio | `OmniRe` holistic 4DGS urban reconstruction (`gsplat` + SMPL-Gaussians for pedestrians/cyclists) |
| [`JeffWang987/DriveDreamer`](https://github.com/JeffWang987/DriveDreamer) | GigaAI | Action- & text-controllable driving world model |
| [`GigaAI-research/DriveDreamer4D`](https://github.com/GigaAI-research/DriveDreamer4D) | GigaAI | World-model novel-trajectory 4DGS reconstruction data engine |
| [`OpenDriveLab/DriveLM`](https://github.com/OpenDriveLab/DriveLM) | OpenDriveLab | Graph Visual Question Answering for driving reasoning VLAs — Apache-2.0 |
| [`NVIDIA/Alpamayo-R1`](https://github.com/NVIDIA/Alpamayo-R1) | NVIDIA | 10B Chain-of-Causation reasoning VLA + conditional flow-matching (`nvidia/Alpamayo-R1-10B`) |
| [`TUMFTM/autoware_carla_leaderboard`](https://github.com/TUMFTM/autoware_carla_leaderboard) | TUM-FTM | Autoware Universe DDS bridge for CARLA Leaderboard closed-loop evaluation |
| [`nutonomy/nuscenes-devkit`](https://github.com/nutonomy/nuscenes-devkit) | Motional / nuTonomy | Official nuScenes 1,000-scene multi-sensor perception, panoptic & lidarseg devkit — Apache-2.0 code |
| [`worldbench/awesome-vla-for-ad`](https://github.com/worldbench/awesome-vla-for-ad) | Community | Living index of Vision-Language-Action (VLA) models for autonomous driving |
| [`RYNing/Awesome-Post-Training-In-Autonomous-Driving-Papers`](https://github.com/RYNing/Awesome-Post-Training-In-Autonomous-Driving-Papers) | Community | Living tracker of GRPO, DPO, RLHF & closed-loop RL post-training in AD |
| [`LincanLi98/Awesome-Data-Centric-Autonomous-Driving`](https://github.com/LincanLi98/Awesome-Data-Centric-Autonomous-Driving) | Community | Living index of closed-loop fleet data engines, shadow mining & auto-labeling |

---

## 2. Landmark Research Papers (81 Canonical & 2024–2026 Verified arXiv Index)

### A. On-Road VLAs, World Models, E2E Planners & Safety (2024–2026 + Foundational)
| arXiv ID | Year | Title & Key Contribution |
|---|---|---|
| [`2609.00111`](https://arxiv.org/abs/2609.00111) | 2026 | **Qwen-Drive-1.0:** Apache-2.0 4B VLM + BEV probe + 1.1B flow-matching planner (90.7 PDMS, 0.565 m ADE) |
| [`2611.00044`](https://arxiv.org/abs/2611.00044) | 2026 | **SparseWAM:** Single-front-camera World Action Model compressed to 16 register tokens/frame (92.6 PDMS) |
| [`2611.26294`](https://arxiv.org/abs/2611.26294) | 2026 | **BADAS-3.0:** 1B single-camera real-time video encoder & 4 lightweight perception/planning heads |
| [`2604.19710`](https://arxiv.org/abs/2604.19710) | 2026 | **SpanVLA (Motional):** Sparse-KV action bridging + **NR-RFT** negative-recovery fine-tuning |
| [`2605.12624`](https://arxiv.org/abs/2605.12624) | 2026 | **MindVLA-U1 (Li Auto):** Unified streaming architecture compressing intent to 1 CFG token for MoE diffusion |
| [`2603.14851`](https://arxiv.org/abs/2603.14851) | 2026 | **AutoMoT:** Asynchronous 4B Understanding + 1.6B Action Expert via KV-cache (89.42 Bench2Drive) |
| [`2603.05147`](https://arxiv.org/abs/2603.05147) | 2026 | **ActThinkAbstain (PoliMi):** Complexity-aware adaptive **Act / Think / Abstain** VLA gating |
| [`2602.01870`](https://arxiv.org/abs/2602.01870) | 2026 | **BTGenBot-2 (PoliMi):** 1B SLM zero-shot Behavior Tree generation & ROS 2 runtime recovery |
| [`2606.02956`](https://arxiv.org/abs/2606.02956) | 2026 | **KITScenes Multimodal:** 2,079 European scenes proving OSM SD-map priors (`SDTagNet`) boost lane AP |
| [`2603.23607`](https://arxiv.org/abs/2603.23607) | 2026 | **KITScenes LongTail:** 1,000 multilingual (EN/ES/ZH) long-tail driving reasoning scenes |
| [`2511.00088`](https://arxiv.org/abs/2511.00088) | 2025 | **Alpamayo-R1 (NVIDIA):** Bridging Chain-of-Causation reasoning and diffusion trajectory prediction |
| [`2506.08052`](https://arxiv.org/abs/2506.08052) | 2025 | **ReCogDrive (ICLR 2026):** 3-stage VQA + imitation + NAVSIM RL cognitive diffusion planner |
| [`2506.11526`](https://arxiv.org/abs/2506.11526) | 2025 | **FM-AD Survey (TUM-AVS):** 348+ paper survey of foundation models for scenario generation & analysis |
| [`2503.23463`](https://arxiv.org/abs/2503.23463) | 2025 | **OpenDriveVLA:** End-to-end Vision-Language-Action driving framework |
| [`2503.20523`](https://arxiv.org/abs/2503.20523) | 2025 | **GAIA-2 (Wayve):** Controllable multi-view generative latent diffusion driving world model |
| [`2503.12820`](https://arxiv.org/abs/2503.12820) | 2025 | **Hydra-MDP++:** Expert-guided multi-target Hydra-distillation for compact edge planners |
| [`2410.23262`](https://arxiv.org/abs/2410.23262) | 2024 | **Waymo EMMA:** End-to-end multimodal LLM co-trained on trajectories, 3D detection & road graphs |
| [`2406.15349`](https://arxiv.org/abs/2406.15349) | 2024 | **NAVSIM:** Data-driven non-reactive simulation & PDMS benchmarking |
| [`2406.06978`](https://arxiv.org/abs/2406.06978) | 2024 | **Hydra-MDP:** Multi-target teacher-student trajectory distillation |
| [`2406.03877`](https://arxiv.org/abs/2406.03877) | 2024 | **Bench2Drive:** Closed-loop CARLA multi-ability benchmark for E2E driving |
| [`2402.01443`](https://arxiv.org/abs/2402.01443) | 2024 | **TUM FRENETIX:** High-performance C++/Fortran Frenet motion planner & kinematic checker |
| [`2312.14115`](https://arxiv.org/abs/2312.14115) | 2024 | **LingoQA (Wayve, ECCV 2024):** Driving VQA benchmark & Lingo-Judge truthfulness evaluator |
| [`2306.16927`](https://arxiv.org/abs/2306.16927) | 2024 | **End-to-End AD Survey (OpenDriveLab, IEEE T-PAMI):** Canonical survey of E2E frontiers & covariate shift |
| [`2212.10156`](https://arxiv.org/abs/2212.10156) | 2023 | **UniAD (CVPR Best Paper):** Planning-oriented unified E2E architecture |
| [`1708.06374`](https://arxiv.org/abs/1708.06374) | 2017 | **Mobileye RSS:** Formal mathematical model of Responsibility-Sensitive Safety |

### B. Autonomous Racing Perception, Control & Offline RL (2024–2026)
| arXiv ID | Year | Title & Key Contribution |
|---|---|---|
| [`2611.39878`](https://arxiv.org/abs/2611.39878) | 2026 | **RoRaTrack Extension:** Cross-camera geometric attention for missing-camera motion-blur track segmentation |
| [`2610.31617`](https://arxiv.org/abs/2610.31617) | 2026 | **DiffDreamer:** Latent imagination synchronized with differentiable rigid-body physics (0.381 m error) |
| [`2610.20873`](https://arxiv.org/abs/2610.20873) | 2026 | **Gym-Khana PPO:** Zero-shot sim-to-real minimum-time spinout recovery on physical 1:10 F1TENTH |
| [`2609.08338`](https://arxiv.org/abs/2609.08338) | 2026 | **UNIMORE 7-Cam Late Fusion:** 4.5 ms tkDNN batched detection + Frenet tracker (80 m stopped-car lock @ 60 m/s) |
| [`2608.26669`](https://arxiv.org/abs/2608.26669) | 2026 | **PoliMOVE LiDAR-RADAR Tracking:** High-range target tracking powering IAC wins & 318 km/h record |
| [`2607.24320`](https://arxiv.org/abs/2607.24320) | 2026 | **Continual-RL vs. Offline IQL (ICRA 2026):** Plasticity benchmark on physical RoboRacer across track shifts |
| [`2607.19484`](https://arxiv.org/abs/2607.19484) | 2026 | **TRI Winter Drift MPC:** High-sideslip drifting emerges naturally for ice collision avoidance |
| [`2607.17813`](https://arxiv.org/abs/2607.17813) | 2026 | **A2RL Vmax (IROS 2026):** First 300 m, 8-team, 38,545-box racing 3D benchmark showing urban zero-shot collapse |
| [`2606.17936`](https://arxiv.org/abs/2606.17936) | 2026 | **TUM SPARK (ITSC 2026):** 45 Hz unrectified YOLO keypoints + EPnP/SQPnP monocular racing 3D pose |
| [`2603.27207`](https://arxiv.org/abs/2603.27207) | 2026 | **Physical F1TENTH UKF Overtaking:** 2D LiDAR + fine-tuned YOLOv8 RGB-D fusion for real-world RL |
| [`2602.08571`](https://arxiv.org/abs/2602.08571) | 2026 | **TUM Integrated A2RL Stack:** 4k-pt PointRCNN (19.8 ms) + grip maps + stability control |
| [`2602.02236`](https://arxiv.org/abs/2602.02236) | 2026 | **Event-Camera RoboRacer BC+RTRRL:** Offline behavioral cloning + step-by-step online recurrent RL |
| [`2601.15222`](https://arxiv.org/abs/2601.15222) | 2026 | **100 km/h Autonomous Drone Racing (TU Delft):** Monocular RGB+IMU+Orin NX beating FPV champions |
| [`2512.20475`](https://arxiv.org/abs/2512.20475) | 2025 | **KAIST Drift-Corrected Monocular VIO:** >50% ATE drop under motion blur & IMU saturation |
| [`2509.16894`](https://arxiv.org/abs/2509.16894) | 2025 | **End2Race:** End-to-end IL achieving 94.2% safety & 59.2% overtake rate across 2,400 F1TENTH trials |
| [`2504.09021`](https://arxiv.org/abs/2504.09021) | 2025 | **Sony AI Vision-Only Multi-Car RL (RA-L 2025):** Asymmetric recurrent actor-critic beating champions from last place |
| [`2503.02572`](https://arxiv.org/abs/2503.02572) | 2025 | **RaceVLA:** OpenVLA-based human-like competitive drone racing navigation |
| [`2409.19356`](https://arxiv.org/abs/2409.19356) | 2024 | **Event-Camera + 2D LiDAR Joint-Entropy Fusion:** Extrinsic-misalignment-tolerant high-speed perception |
| [`2408.15425`](https://arxiv.org/abs/2408.15425) | 2024 | **MIT-PITT-RW Modular ARV Software:** Multi-season IAC post-mortem on camera drivers & >150 mph motion comp |
| [`2407.16680`](https://arxiv.org/abs/2407.16680) | 2024 | **AssettoCorsaGym (NeurIPS 2024):** 64M-step offline RL/BC/MPC racing simulation benchmark |

### C. Off-Road & Field Robotics, Traversability & Vision Foundations (2024–2026)
| arXiv ID | Year | Title & Key Contribution |
|---|---|---|
| [`2609.20983`](https://arxiv.org/abs/2609.20983) | 2026 | **PIVOT (Barfoot Group):** Grounded VLM + geometric C-BIT* lifting mixed-terrain autonomy 59.6% → **97.0%** |
| [`2608.27628`](https://arxiv.org/abs/2608.27628) | 2026 | **FoMo (NorLab):** 64 km 1-year multi-season boreal forest dataset (37 °C span, >1 m snow, FMCW radar) |
| [`2604.03096`](https://arxiv.org/abs/2604.03096) | 2026 | **LARIAD Offroad-Nav:** Depth Anything V2 metric ground fit + `elevation_mapping_cupy` (16 Hz → 6 Hz trade-off) |
| [`2603.09175`](https://arxiv.org/abs/2603.09175) | 2026 | **STONE (ICRA 2026):** 6-cam + 128-ch LiDAR + **3× 4D radar** 3D voxel traversability benchmark |
| [`2602.18164`](https://arxiv.org/abs/2602.18164) | 2026 | **GrandTour (ETH RSL):** Multi-environment legged wild perception & state-estimation dataset |
| [`2602.00877`](https://arxiv.org/abs/2602.00877) | 2026 | **MAT (RSS 2026):** *Learning When to Jump* — velocity-conditioned Gaussian terrain costs (−75% detours) |
| [`2510.20818`](https://arxiv.org/abs/2510.20818) | 2025 | **VAMOS (RA-L 2026):** PaliGemma2-3B VLM + embodiment affordance critics (**3×** higher navigation success) |
| [`2510.16500`](https://arxiv.org/abs/2510.16500) | 2025 | **ORAD-3D (ICRA 2026):** 57k-frame all-weather off-road 5-task perception, planning & world-model benchmark |
| [`2509.19480`](https://arxiv.org/abs/2509.19480) | 2025 | **OmniVLA (Levine et al.):** 8B omni-modal robot navigation VLA trained on 9,500+ hrs multi-platform data |
| [`2508.10104`](https://arxiv.org/abs/2508.10104) | 2025 | **DINOv3 (Meta AI):** Self-supervised dense visual backbone dominating ICRA 2026 GOOSE (+13.1 mIoU) |
| [`2505.22805`](https://arxiv.org/abs/2505.22805) | 2025 | **Anomalies by Synthesis (MIT, ICRA 2025):** Generative diffusion models for off-road OOD anomaly detection |
| [`2505.22631`](https://arxiv.org/abs/2505.22631) | 2025 | **LiDARDustX (ICRA 2025):** 30k-frame 6-LiDAR dusty mining benchmark explicitly labeling Dust/Noise/Ruts |
| [`2505.21851`](https://arxiv.org/abs/2505.21851) | 2025 | **Streaming Flow Policy (MIT, CoRL 2025 Oral):** Reactive streaming action-space flow matching |
| [`2505.10685`](https://arxiv.org/abs/2505.10685) | 2025 | **GaussianFormer3D (Georgia Tech, ICRA 2026):** LiDAR-camera 3D Gaussian occupancy with lower VRAM |
| [`2502.14786`](https://arxiv.org/abs/2502.14786) | 2025 | **SigLIP 2 (Google DeepMind):** Dense multilingual vision-language encoder (72.90% GOOSE 2D mIoU) |
| [`2502.11426`](https://arxiv.org/abs/2502.11426) | 2025 | **Verti-Bench (GMU, RSS 2025):** 100-world Project Chrono vertically challenging terrain benchmark |
| [`2409.18788`](https://arxiv.org/abs/2409.18788) | 2024 | **GOOSE-Ex (ICRA 2025):** Multi-platform outdoor segmentation (excavator ALICE, MuCAR-3, Spot v1/v2) |
| [`2409.03005`](https://arxiv.org/abs/2409.03005) | 2024 | **PIETRA (MIT, RA-L 2025):** Physics-informed evidential deep learning for OOD off-road traversal |
| [`2406.09414`](https://arxiv.org/abs/2406.09414) | 2024 | **Depth Anything V2 (NeurIPS 2024):** Monocular depth foundation model powering low-cost off-road UGVs |
| [`2404.07110`](https://arxiv.org/abs/2404.07110) | 2024 | **Wild Visual Navigation (ETH RSL, AURO 2025):** Online self-supervised visual traversability |

### D. Canonical Foundations: Lie Math, SLAM, Perception, Planning, Diffusion/VLA & Forensics (16 Papers)
| arXiv ID | Year | Title & Key Contribution |
|---|---|---|
| [`2609.17728`](https://arxiv.org/abs/2609.17728) | 2026 | **RAF-VLA:** Future-frame latent alignment during SFT + GRPO RFT dropped at inference (**1 ms** overhead) |
| [`2411.15139`](https://arxiv.org/abs/2411.15139) | 2025 | **DiffusionDrive (CVPR '25 Highlight):** Truncated anchor-prior diffusion solving L2 mode averaging (~45 FPS) |
| [`2406.05281`](https://arxiv.org/abs/2406.05281) | 2024 | **Cruise Robotaxi Pedestrian Dragging Analysis (Koopman):** Forensic post-mortem of pre/post-impact MRC & disclosure failures |
| [`2305.10430`](https://arxiv.org/abs/2305.10430) | 2023 | **Rethinking Open-Loop Evaluation (`AD-MLP`, Zhai et al.):** Proves blind ego-kinematics MLP matches E2E on nuScenes open-loop L2 |
| [`2208.14437`](https://arxiv.org/abs/2208.14437) | 2023 | **MapTR (ICLR 2023):** Real-time online vectorized HD map construction via permutation-equivalent point sets |
| [`2207.11919`](https://arxiv.org/abs/2207.11919) | 2022 | **Patchwork++ (IROS 2022):** >40 Hz adaptive 3D LiDAR ground segmentation with RNR, CZM, R-VPF, A-GLE & TGR |
| [`2203.17270`](https://arxiv.org/abs/2203.17270) | 2022 | **BEVFormer (ECCV 2022):** Spatiotemporal camera-only BEV Transformer with deformable cross-attention |
| [`2107.06829`](https://arxiv.org/abs/2107.06829) | 2022 | **FAST-LIO2 (IEEE T-RO):** Direct IESKF LiDAR-inertial odometry with incremental `ikd-Tree` & native 6-axis IMU |
| [`2008.08063`](https://arxiv.org/abs/2008.08063) | 2020 | **AB3DMOT (IROS 2020):** 3D Kalman Filter + Hungarian matching baseline running at 207+ FPS on KITTI |
| [`2007.11898`](https://arxiv.org/abs/2007.11898) | 2021 | **ORB-SLAM3 (IEEE T-RO):** Accurate open-source visual, visual-inertial & Atlas multi-map SLAM |
| [`2006.11275`](https://arxiv.org/abs/2006.11275) | 2021 | **CenterPoint (CVPR 2021):** Anchor-free BEV center keypoint 3D LiDAR detection & velocity tracking |
| [`1812.03079`](https://arxiv.org/abs/1812.03079) | 2018 | **ChauffeurNet (Waymo, RSS 2019):** Past Motion Dropout & synthesized perturbations for drift-resilient mid-to-mid IL |
| [`1812.01537`](https://arxiv.org/abs/1812.01537) | 2018 | **A Micro Lie Theory for State Estimation in Robotics (Solà et al.):** Singularity-free $SO(3)/SE(3)$ manifold calculus |
| [`1807.08048`](https://arxiv.org/abs/1807.08048) | 2018 | **Baidu Apollo EM Motion Planner:** Frenet SL/ST Dynamic Programming + Piecewise-Jerk QP across 68,000+ closed-loop km |
| [`1711.02508`](https://arxiv.org/abs/1711.02508) | 2017 | **Quaternion Kinematics for the Error-State Kalman Filter (Solà):** Canonical ESKF formulation & manifold Jacobians |
| [`1105.1186`](https://arxiv.org/abs/1105.1186) | 2011 | **Sampling-Based Algorithms for Optimal Motion Planning (`RRT*`, Karaman & Frazzoli):** Almost-sure asymptotic optimality |

---

## 3. Hugging Face Open Models & Datasets Hub (33 Verified Checkpoints)

### Open Models (`huggingface.co/<id>`)
- **Driving VLAs & Reactive Planners:** `Qwen/Qwen-Drive-1.0-4B` (Apache-2.0), `AutowareFoundation/auto_e2e` (CC BY-NC-SA 4.0), `nvidia/Alpamayo2-Edge`, `nvidia/Alpamayo2-Super`, `nvidia/Alpamayo-1.5-10B`, `nvidia/Alpamayo-R1-10B` (OpenMDW-1.1), `Oscar-Huang/AutoMoT`, `SerValera/RaceVLA_models`, `Eachannn/VLArena`.
- **Off-Road & Generalist Robot Navigation:** `NHirose/omnivla-original` (8B), `mateoguaman/vamos` (PaliGemma2-3B + affordances), `XYZ9843/GOOSE-M2F` (70.08% GOOSE 2D), `roboticslaburjc-org/cross-dataset-visual-offroad-segmentation` (Apache-2.0), `CAT-IROS-2026/cat`, `mvdelibas/mars-terrain-seg-s5mars-yolo11s`.
- **Foundation Vision Backbones:** `facebook/dinov3-vits16`, `depth-anything/Depth-Anything-V2-Small-hf`, `nvidia/segformer-b0-finetuned-ade-512-512`.

### Open Datasets (`huggingface.co/datasets/<id>`)
- **Street & Comma:** `nvidia/PhysicalAI-Autonomous-Vehicles` (133 TB, gated), `KIT-MRT/KITScenes-Multimodal`, `kit-mrt/kitscenes-longtail` (gated), `commaai/commavq`, `commaai/commaSteeringControl`.
- **Autonomous Racing:** `a2rl-vmax/a2rl-vmax` (CC BY-NC 4.0, LiDAR+radar), `dasgringuen/assettoCorsaGym` (CC BY 4.0, 64M steps).
- **Off-Road & Field:** `Voxel51/STONE` (4D radar + 6 cam + LiDAR), `Skyy93/GOOSELoc` (4-season + orthophotos), `Voxel51/treescope-vat0723-multimodal`, `Voxel51/Construction-Site-Traversability` (63k frames), `apairo-robotics/tartandrive_offroad`, `mateoguaman/VAMOS_dataset`, `Winter24/3d_pointcloud_rubber_tree`, `vla-model/construction-multimodel-dataset`.
