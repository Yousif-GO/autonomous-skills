#!/usr/bin/env python3
"""
Download the comprehensive 2024-2026 Autonomous Driving Research Pack across ALL
domains covered by Yousif-GO/autonomous-skills:
  - 127 open-source GitHub repositories (shallow --depth 1)
  - 81 canonical & 2024-2026 arXiv research paper PDFs
  - 33 Hugging Face model & dataset metadata cards (README + API JSON; no TB binary bloat)

Usage:
  AD_WORKSPACE=/path/to/ad-workspace python3 scripts/download_ad_research_pack.py
  AD_WORKSPACE=/path/to/ad-workspace python3 scripts/download_ad_research_pack.py --domain racing
  AD_WORKSPACE=/path/to/ad-workspace python3 scripts/download_ad_research_pack.py --domain offroad
  AD_WORKSPACE=/path/to/ad-workspace python3 scripts/download_ad_research_pack.py --domain street
  AD_WORKSPACE=/path/to/ad-workspace python3 scripts/download_ad_research_pack.py --domain fullstack
  AD_WORKSPACE=/path/to/ad-workspace python3 scripts/download_ad_research_pack.py --domain foundations
"""

import argparse
import concurrent.futures
import json
import os
import subprocess
import time
import urllib.request
from pathlib import Path

ROOT = Path(os.environ.get("AD_WORKSPACE", Path.cwd())).resolve()
REPOS_DIR = ROOT / "repos"
PAPERS_DIR = ROOT / "papers"
HF_DIR = ROOT / "huggingface"
MANIFEST_PATH = ROOT / "download_manifest.json"

# GitHub repositories grouped by domain
GITHUB_REPOS = {
    "street": [
        ("openpilot_ecosystem/openpilot", "https://github.com/commaai/openpilot.git"),
        ("openpilot_ecosystem/opendbc", "https://github.com/commaai/opendbc.git"),
        ("openpilot_ecosystem/sunnypilot", "https://github.com/sunnypilot/sunnypilot.git"),
        ("openpilot_ecosystem/FrogPilot", "https://github.com/422415/FrogPilot.git"),
        ("openpilot_ecosystem/zoompilot-jetlink", "https://github.com/zoompilot/jetlink.git"),
        ("openpilot_ecosystem/zoompilot-jetlink-model-index", "https://github.com/zoompilot/jetlink-model-index.git"),
        ("openpilot_ecosystem/openpilot-local-finetune", "https://github.com/klebeer/openpilot-local-finetune.git"),
        ("frontier_models/Qwen-Drive-1.0", "https://github.com/QwenLM/Qwen-Drive-1.0.git"),
        ("frontier_models/auto_e2e", "https://github.com/autowarefoundation/auto_e2e.git"),
        ("frontier_models/SparseWAM", "https://github.com/AutoLab-SAI-SJTU/SparseWAM.git"),
        ("frontier_models/SpanVLA", "https://github.com/motional/SpanVLA.git"),
        ("frontier_models/recogdrive", "https://github.com/xiaomi-research/recogdrive.git"),
        ("frontier_models/Hydra-MDP", "https://github.com/NVlabs/Hydra-MDP.git"),
        ("frontier_models/alpamayo1.5", "https://github.com/NVlabs/alpamayo1.5.git"),
        ("frontier_models/alpasim", "https://github.com/NVlabs/alpasim.git"),
        ("frontier_models/flashdrive", "https://github.com/z-lab/flashdrive.git"),
        ("frontier_models/UniAD", "https://github.com/OpenDriveLab/UniAD.git"),
        ("frontier_models/VAD", "https://github.com/hustvl/VAD.git"),
        ("universities/TUM-Frenetix", "https://github.com/TUM-AVS/Frenetix.git"),
        ("universities/TUM-Frenetix-Motion-Planner", "https://github.com/TUM-AVS/Frenetix-Motion-Planner.git"),
        ("universities/TUM-Frenetix-RL", "https://github.com/TUM-AVS/Frenetix-RL.git"),
        ("universities/TUM-commonroad-io", "https://github.com/CommonRoad/commonroad-io.git"),
        ("universities/TUM-commonroad-raceline-planner", "https://github.com/CommonRoad/commonroad-raceline-planner.git"),
        ("universities/TUM-EthicalTrajectoryPlanning", "https://github.com/TUMFTM/EthicalTrajectoryPlanning.git"),
        ("universities/TUM-FM-AD-Survey", "https://github.com/TUM-AVS/FM-AD-Survey.git"),
        ("universities/POLIMI-ActThinkAbstain", "https://github.com/AIRLab-POLIMI/ActThinkAbstain.git"),
        ("universities/POLIMI-BTGenBot-2", "https://github.com/AIRLab-POLIMI/BTGenBot-2.git"),
        ("universities/POLIMI-multimodal-BT", "https://github.com/AIRLab-POLIMI/multimodal-BT.git"),
        ("universities/POLIMI-ROAMFREE", "https://github.com/AIRLab-POLIMI/ROAMFREE.git"),
        ("universities/KIT-MRT-kitscenes", "https://github.com/KIT-MRT/kitscenes.git"),
        ("universities/OpenDriveLab-E2E-AD", "https://github.com/OpenDriveLab/End-to-end-Autonomous-Driving.git"),
        ("universities/Awesome-Training-Ecosystem-E2E-AD", "https://github.com/Jiaaqiliu/Awesome-Training-Ecosystem-for-E2E-AD.git"),
        ("industry/autoware", "https://github.com/autowarefoundation/autoware.git"),
        ("industry/apollo", "https://github.com/ApolloAuto/apollo.git"),
        ("industry/Apollo-Vision-Net", "https://github.com/ApolloAuto/Apollo-Vision-Net.git"),
        ("industry/Apollo-Vision-Net-Deployment", "https://github.com/ApolloAuto/Apollo-Vision-Net-Deployment.git"),
        ("industry/waymo-open-dataset", "https://github.com/waymo-research/waymo-open-dataset.git"),
        ("industry/nuplan-devkit", "https://github.com/motional/nuplan-devkit.git"),
        ("industry/navsim", "https://github.com/autonomousvision/navsim.git"),
        ("industry/Bench2Drive", "https://github.com/Thinklab-SJTU/Bench2Drive.git"),
        ("industry/wayve-LingoQA", "https://github.com/wayveai/LingoQA.git"),
        ("industry/wayve-wayve_scenes", "https://github.com/wayveai/wayve_scenes.git"),
        ("industry/argoverse-av2-api", "https://github.com/argoverse/av2-api.git"),
    ],
    "racing": [
        ("racing/TUM-SPARK-camera-det", "https://github.com/TUMFTM/SPARK-camera-det.git"),
        ("racing/TUM-DPFT", "https://github.com/TUMFTM/DPFT.git"),
        ("racing/TUM-TAM-msgs", "https://github.com/TUMFTM/TAM__msgs.git"),
        ("racing/UNIMORE-tkDNN", "https://github.com/ceccocats/tkDNN.git"),
        ("racing/ForzaETH-race_stack", "https://github.com/ForzaETH/race_stack.git"),
        ("racing/ForzaETH-rlpp", "https://github.com/forzaeth/rlpp.git"),
        ("racing/assetto_corsa_gym", "https://github.com/dasGringuen/assetto_corsa_gym.git"),
        ("racing/AWSIM-Labs-with-prediction", "https://github.com/tier4/AWSIM-Labs-with-prediction.git"),
        ("racing/AutoDRIVE-F1TENTH-Sim-Racing", "https://github.com/Tinker-Twins/AutoDRIVE-F1TENTH-Sim-Racing.git"),
    ],
    "fullstack": [
        ("fullstack/iceoryx2", "https://github.com/eclipse-iceoryx/iceoryx2.git"),
        ("fullstack/zenoh", "https://github.com/eclipse-zenoh/zenoh.git"),
        ("fullstack/dora", "https://github.com/dora-rs/dora.git"),
        ("fullstack/ecal", "https://github.com/eclipse-ecal/ecal.git"),
        ("fullstack/glim", "https://github.com/koide3/glim.git"),
        ("fullstack/FAST_LIO", "https://github.com/hku-mars/FAST_LIO.git"),
        ("fullstack/Lanelet2", "https://github.com/fzi-forschungszentrum-informatik/Lanelet2.git"),
        ("fullstack/BehaviorTree.CPP", "https://github.com/BehaviorTree/BehaviorTree.CPP.git"),
        ("fullstack/acados", "https://github.com/acados/acados.git"),
        ("fullstack/ad-rss-lib", "https://github.com/intel/ad-rss-lib.git"),
        ("fullstack/carla", "https://github.com/carla-simulator/carla.git"),
        ("fullstack/AWSIM", "https://github.com/tier4/AWSIM.git"),
        ("fullstack/IsaacSim", "https://github.com/isaac-sim/IsaacSim.git"),
        ("fullstack/IsaacLab", "https://github.com/isaac-sim/IsaacLab.git"),
        ("fullstack/sumo", "https://github.com/eclipse-sumo/sumo.git"),
        ("fullstack/esmini", "https://github.com/esmini/esmini.git"),
        ("fullstack/metadrive", "https://github.com/metadrive-simulator/metadrive.git"),
        ("fullstack/waymax", "https://github.com/waymo-research/waymax.git"),
        ("fullstack/DiffusionDrive", "https://github.com/hustvl/DiffusionDrive.git"),
        ("fullstack/SparseDrive", "https://github.com/FundamentalVision/SparseDrive.git"),
        ("fullstack/Vista", "https://github.com/OpenDriveLab/Vista.git"),
        ("fullstack/rerun", "https://github.com/rerun-io/rerun.git"),
        ("fullstack/lichtblick", "https://github.com/lichtblick-suite/lichtblick.git"),
        ("fullstack/fiftyone", "https://github.com/voxel51/fiftyone.git"),
    ],
    "offroad": [
        ("offroad/elevation_mapping_cupy", "https://github.com/leggedrobotics/elevation_mapping_cupy.git"),
        ("offroad/wild_visual_navigation", "https://github.com/leggedrobotics/wild_visual_navigation.git"),
        ("offroad/kiss-icp", "https://github.com/PRBonn/kiss-icp.git"),
        ("offroad/digiforests", "https://github.com/PRBonn/digiforests.git"),
        ("offroad/AG-LOAM", "https://github.com/UCR-Robotics/AG-LOAM.git"),
        ("offroad/genz-lio", "https://github.com/cocel-postech/genz-lio.git"),
        ("offroad/mimosa", "https://github.com/ntnu-arl/mimosa.git"),
        ("offroad/Offroad-Nav", "https://github.com/LARIAD/Offroad-Nav.git"),
        ("offroad/MAT", "https://github.com/sair-lab/mat.git"),
        ("offroad/GaussianFormer3D", "https://github.com/lunarlab-gatech/GaussianFormer3D.git"),
        ("offroad/seb_naver", "https://github.com/ZJU-FAST-Lab/seb_naver.git"),
        ("offroad/pytorch_mppi", "https://github.com/UM-ARM-Lab/pytorch_mppi.git"),
        ("offroad/projectchrono", "https://github.com/projectchrono/chrono.git"),
        ("offroad/Verti-Bench", "https://github.com/RobotiXX/Verti-Bench.git"),
        ("offroad/cmu-exploration-dev-env", "https://github.com/HongbiaoZ/autonomous_exploration_development_environment.git"),
        ("offroad/Survey-Unstructured-AD", "https://github.com/chaytonmin/Survey-Autonomous-Driving-in-Unstructured-Environments.git"),
        ("offroad/ORAD-3D", "https://github.com/chaytonmin/ORAD-3D-Dataset-For-Off-Road-AD.git"),
        ("offroad/STONE", "https://github.com/konyul/STONE.git"),
        ("offroad/LiDARDustX", "https://github.com/vincentweikey/LiDARDustX.git"),
        ("offroad/AutoMine-Nav", "https://github.com/DeSCI-aca/AutoMine-Nav.git"),
    ],
    "foundations": [
        ("foundations/autoware_universe", "https://github.com/autowarefoundation/autoware_universe.git"),
        ("foundations/gtsam", "https://github.com/borglab/gtsam.git"),
        ("foundations/ceres-solver", "https://github.com/ceres-solver/ceres-solver.git"),
        ("foundations/osqp", "https://github.com/osqp/osqp.git"),
        ("foundations/casadi", "https://github.com/casadi/casadi.git"),
        ("foundations/mmdetection3d", "https://github.com/open-mmlab/mmdetection3d.git"),
        ("foundations/PythonRobotics", "https://github.com/AtsushiSakai/PythonRobotics.git"),
        ("foundations/patchwork-plusplus", "https://github.com/url-kaist/patchwork-plusplus.git"),
        ("foundations/LIO-SAM", "https://github.com/TixiaoShan/LIO-SAM.git"),
        ("foundations/ORB_SLAM3", "https://github.com/UZ-SLAMLab/ORB_SLAM3.git"),
        ("foundations/ndt_omp", "https://github.com/tier4/ndt_omp.git"),
        ("foundations/fast_gicp", "https://github.com/SMRT-AIST/fast_gicp.git"),
        ("foundations/CenterPoint", "https://github.com/tianweiy/CenterPoint.git"),
        ("foundations/BEVFormer", "https://github.com/fundamentalvision/BEVFormer.git"),
        ("foundations/BEVFusion", "https://github.com/ADLab-AutoDrive/BEVFusion.git"),
        ("foundations/FB-BEV", "https://github.com/NVlabs/FB-BEV.git"),
        ("foundations/MapTR", "https://github.com/hustvl/MapTR.git"),
        ("foundations/AB3DMOT", "https://github.com/xinshuoweng/AB3DMOT.git"),
        ("foundations/ByteTrack", "https://github.com/ifzhang/ByteTrack.git"),
        ("foundations/DiffusionDriveV2", "https://github.com/hustvl/DiffusionDriveV2.git"),
        ("foundations/street_gaussians", "https://github.com/zju3dv/street_gaussians.git"),
        ("foundations/drivestudio", "https://github.com/ziyc/drivestudio.git"),
        ("foundations/DriveDreamer", "https://github.com/JeffWang987/DriveDreamer.git"),
        ("foundations/DriveDreamer4D", "https://github.com/GigaAI-research/DriveDreamer4D.git"),
        ("foundations/DriveLM", "https://github.com/OpenDriveLab/DriveLM.git"),
        ("foundations/Alpamayo-R1", "https://github.com/NVIDIA/Alpamayo-R1.git"),
        ("foundations/autoware_carla_leaderboard", "https://github.com/TUMFTM/autoware_carla_leaderboard.git"),
        ("foundations/nuscenes-devkit", "https://github.com/nutonomy/nuscenes-devkit.git"),
        ("foundations/awesome-vla-for-ad", "https://github.com/worldbench/awesome-vla-for-ad.git"),
        ("foundations/Awesome-Post-Training-AD", "https://github.com/RYNing/Awesome-Post-Training-In-Autonomous-Driving-Papers.git"),
        ("foundations/Awesome-Data-Centric-AD", "https://github.com/LincanLi98/Awesome-Data-Centric-Autonomous-Driving.git"),
    ],
}

# Verified 2024-2026 (+ foundational) arXiv PDFs grouped by domain
ARXIV_PAPERS = {
    "street": [
        ("Qwen-Drive-1.0_2609.00111.pdf", "https://arxiv.org/pdf/2609.00111.pdf", "Qwen-Drive-1.0"),
        ("SparseWAM_2611.00044.pdf", "https://arxiv.org/pdf/2611.00044.pdf", "SparseWAM: 16 Register Tokens"),
        ("BADAS-3.0_2611.26294.pdf", "https://arxiv.org/pdf/2611.26294.pdf", "BADAS-3.0"),
        ("SpanVLA_2604.19710.pdf", "https://arxiv.org/pdf/2604.19710.pdf", "SpanVLA + NR-RFT"),
        ("LiAuto-MindVLA-U1_2605.12624.pdf", "https://arxiv.org/pdf/2605.12624.pdf", "MindVLA-U1"),
        ("AutoMoT_2603.14851.pdf", "https://arxiv.org/pdf/2603.14851.pdf", "AutoMoT Asynchronous MoT VLA"),
        ("POLIMI-ActThinkAbstain_2603.05147.pdf", "https://arxiv.org/pdf/2603.05147.pdf", "ActThinkAbstain"),
        ("POLIMI-BTGenBot-2_2602.01870.pdf", "https://arxiv.org/pdf/2602.01870.pdf", "BTGenBot-2"),
        ("KITScenes-Multimodal_2606.02956.pdf", "https://arxiv.org/pdf/2606.02956.pdf", "KITScenes Multimodal"),
        ("KITScenes-LongTail_2603.23607.pdf", "https://arxiv.org/pdf/2603.23607.pdf", "KITScenes LongTail"),
        ("Alpamayo-R1_2511.00088.pdf", "https://arxiv.org/pdf/2511.00088.pdf", "NVIDIA Alpamayo-R1"),
        ("ReCogDrive_2506.08052.pdf", "https://arxiv.org/pdf/2506.08052.pdf", "ReCogDrive"),
        ("TUM-FM-AD-Survey_2506.11526.pdf", "https://arxiv.org/pdf/2506.11526.pdf", "TUM FM-AD Survey"),
        ("OpenDriveVLA_2503.23463.pdf", "https://arxiv.org/pdf/2503.23463.pdf", "OpenDriveVLA"),
        ("Wayve-GAIA-2_2503.20523.pdf", "https://arxiv.org/pdf/2503.20523.pdf", "Wayve GAIA-2"),
        ("Hydra-MDP-PP_2503.12820.pdf", "https://arxiv.org/pdf/2503.12820.pdf", "Hydra-MDP++"),
        ("Waymo-EMMA_2410.23262.pdf", "https://arxiv.org/pdf/2410.23262.pdf", "Waymo EMMA"),
        ("NAVSIM_2406.15349.pdf", "https://arxiv.org/pdf/2406.15349.pdf", "NAVSIM"),
        ("Hydra-MDP_2406.06978.pdf", "https://arxiv.org/pdf/2406.06978.pdf", "Hydra-MDP"),
        ("Bench2Drive_2406.03877.pdf", "https://arxiv.org/pdf/2406.03877.pdf", "Bench2Drive"),
        ("TUM-Frenetix_2402.01443.pdf", "https://arxiv.org/pdf/2402.01443.pdf", "TUM FRENETIX"),
        ("Wayve-LingoQA_2312.14115.pdf", "https://arxiv.org/pdf/2312.14115.pdf", "Wayve LingoQA"),
        ("OpenDriveLab-E2E-Survey_2306.16927.pdf", "https://arxiv.org/pdf/2306.16927.pdf", "OpenDriveLab E2E Survey"),
        ("OpenDriveLab-UniAD_2212.10156.pdf", "https://arxiv.org/pdf/2212.10156.pdf", "UniAD"),
        ("Mobileye-RSS_1708.06374.pdf", "https://arxiv.org/pdf/1708.06374.pdf", "Mobileye RSS"),
    ],
    "racing": [
        ("RoRaTrack-MissingCam_2611.39878.pdf", "https://arxiv.org/pdf/2611.39878.pdf", "RoRaTrack Missing-Camera Segmentation"),
        ("DiffDreamer_2610.31617.pdf", "https://arxiv.org/pdf/2610.31617.pdf", "DiffDreamer"),
        ("GymKhana-PPO_2610.20873.pdf", "https://arxiv.org/pdf/2610.20873.pdf", "Gym-Khana Spinout Recovery"),
        ("UNIMORE-7Cam-Fusion_2609.08338.pdf", "https://arxiv.org/pdf/2609.08338.pdf", "UNIMORE 7-Cam Late Fusion"),
        ("PoliMOVE-LiDAR-Radar_2608.26669.pdf", "https://arxiv.org/pdf/2608.26669.pdf", "PoliMOVE Target Tracking"),
        ("RoboRacer-IQL-Plasticity_2607.24320.pdf", "https://arxiv.org/pdf/2607.24320.pdf", "Continual-RL vs Offline IQL"),
        ("TRI-Winter-Drift-MPC_2607.19484.pdf", "https://arxiv.org/pdf/2607.19484.pdf", "TRI High-Sideslip Winter MPC"),
        ("A2RL-Vmax_2607.17813.pdf", "https://arxiv.org/pdf/2607.17813.pdf", "A2RL Vmax IROS 2026"),
        ("TUM-SPARK_2606.17936.pdf", "https://arxiv.org/pdf/2606.17936.pdf", "TUM SPARK Keypoints+PnP"),
        ("F1TENTH-RGBD-UKF_2603.27207.pdf", "https://arxiv.org/pdf/2603.27207.pdf", "Physical F1TENTH LiDAR+RGBD UKF"),
        ("TUM-A2RL-Stack_2602.08571.pdf", "https://arxiv.org/pdf/2602.08571.pdf", "TUM Integrated A2RL Stack"),
        ("EventCam-RTRRL_2602.02236.pdf", "https://arxiv.org/pdf/2602.02236.pdf", "Event-Camera BC + RTRRL"),
        ("TUDelft-Drone-100kmh_2601.15222.pdf", "https://arxiv.org/pdf/2601.15222.pdf", "100 km/h Autonomous Drone Racing"),
        ("KAIST-Drone-VIO_2512.20475.pdf", "https://arxiv.org/pdf/2512.20475.pdf", "KAIST Drift-Corrected VIO"),
        ("End2Race_2509.16894.pdf", "https://arxiv.org/pdf/2509.16894.pdf", "End2Race Head-to-Head IL"),
        ("SonyAI-Vision-GTSophy_2504.09021.pdf", "https://arxiv.org/pdf/2504.09021.pdf", "Sony AI Vision-Only Multi-Car RL"),
        ("RaceVLA_2503.02572.pdf", "https://arxiv.org/pdf/2503.02572.pdf", "RaceVLA Drone Navigation"),
        ("EventCam-LiDAR-Fusion_2409.19356.pdf", "https://arxiv.org/pdf/2409.19356.pdf", "Event-Camera + 2D LiDAR Fusion"),
        ("MIT-PITT-RW-ARV_2408.15425.pdf", "https://arxiv.org/pdf/2408.15425.pdf", "MIT-PITT-RW Modular ARV Software"),
        ("AssettoCorsaGym_2407.16680.pdf", "https://arxiv.org/pdf/2407.16680.pdf", "AssettoCorsaGym NeurIPS 2024"),
    ],
    "offroad": [
        ("PIVOT-Barfoot_2609.20983.pdf", "https://arxiv.org/pdf/2609.20983.pdf", "PIVOT Physically Informed VLM Traversability"),
        ("FoMo-NorLab_2608.27628.pdf", "https://arxiv.org/pdf/2608.27628.pdf", "FoMo Multi-Season Boreal Forest"),
        ("LARIAD-Offroad-Nav_2604.03096.pdf", "https://arxiv.org/pdf/2604.03096.pdf", "LARIAD Offroad-Nav"),
        ("STONE-4DRadar_2603.09175.pdf", "https://arxiv.org/pdf/2603.09175.pdf", "STONE 4D Radar Traversability"),
        ("ETH-GrandTour_2602.18164.pdf", "https://arxiv.org/pdf/2602.18164.pdf", "ETH GrandTour Wild Dataset"),
        ("MAT-Jump-Offroad_2602.00877.pdf", "https://arxiv.org/pdf/2602.00877.pdf", "MAT Learning When to Jump"),
        ("VAMOS_2510.20818.pdf", "https://arxiv.org/pdf/2510.20818.pdf", "VAMOS Hierarchical VLA + Affordance"),
        ("ORAD-3D_2510.16500.pdf", "https://arxiv.org/pdf/2510.16500.pdf", "ORAD-3D Off-Road Benchmark"),
        ("OmniVLA_2509.19480.pdf", "https://arxiv.org/pdf/2509.19480.pdf", "OmniVLA Robot Navigation"),
        ("DINOv3_2508.10104.pdf", "https://arxiv.org/pdf/2508.10104.pdf", "Meta AI DINOv3"),
        ("MIT-Anomalies-Synthesis_2505.22805.pdf", "https://arxiv.org/pdf/2505.22805.pdf", "Anomalies by Synthesis"),
        ("LiDARDustX_2505.22631.pdf", "https://arxiv.org/pdf/2505.22631.pdf", "LiDARDustX Dusty Mine Benchmark"),
        ("MIT-Streaming-Flow-Policy_2505.21851.pdf", "https://arxiv.org/pdf/2505.21851.pdf", "Streaming Flow Policy"),
        ("GaussianFormer3D_2505.10685.pdf", "https://arxiv.org/pdf/2505.10685.pdf", "GaussianFormer3D"),
        ("SigLIP2_2502.14786.pdf", "https://arxiv.org/pdf/2502.14786.pdf", "Google SigLIP 2"),
        ("Verti-Bench_2502.11426.pdf", "https://arxiv.org/pdf/2502.11426.pdf", "Verti-Bench RSS 2025"),
        ("GOOSE-Ex_2409.18788.pdf", "https://arxiv.org/pdf/2409.18788.pdf", "GOOSE-Ex Excavator Segmentation"),
        ("PIETRA_2409.03005.pdf", "https://arxiv.org/pdf/2409.03005.pdf", "PIETRA Physics-Informed Evidential"),
        ("Depth-Anything-V2_2406.09414.pdf", "https://arxiv.org/pdf/2406.09414.pdf", "Depth Anything V2"),
        ("ETH-Wild-Visual-Nav_2404.07110.pdf", "https://arxiv.org/pdf/2404.07110.pdf", "ETH Wild Visual Navigation"),
    ],
    "foundations": [
        ("Micro-Lie-Theory_1812.01537.pdf", "https://arxiv.org/pdf/1812.01537.pdf", "Micro Lie Theory for State Estimation"),
        ("Quaternion-ESKF_1711.02508.pdf", "https://arxiv.org/pdf/1711.02508.pdf", "Quaternion Kinematics for ESKF"),
        ("ORB-SLAM3_2007.11898.pdf", "https://arxiv.org/pdf/2007.11898.pdf", "ORB-SLAM3 Multi-Map VIO"),
        ("FAST-LIO2_2107.06829.pdf", "https://arxiv.org/pdf/2107.06829.pdf", "FAST-LIO2 Direct LiDAR-Inertial Odometry"),
        ("PatchworkPP_2207.11919.pdf", "https://arxiv.org/pdf/2207.11919.pdf", "Patchwork++ Ground Segmentation"),
        ("CenterPoint_2006.11275.pdf", "https://arxiv.org/pdf/2006.11275.pdf", "CenterPoint 3D Object Detection"),
        ("BEVFormer_2203.17270.pdf", "https://arxiv.org/pdf/2203.17270.pdf", "BEVFormer Spatiotemporal Camera BEV"),
        ("MapTR_2208.14437.pdf", "https://arxiv.org/pdf/2208.14437.pdf", "MapTR Online Vectorized HD Mapping"),
        ("AB3DMOT_2008.08063.pdf", "https://arxiv.org/pdf/2008.08063.pdf", "AB3DMOT 3D Multi-Object Tracking"),
        ("RRT-Star_1105.1186.pdf", "https://arxiv.org/pdf/1105.1186.pdf", "Sampling-based Optimal Motion Planning RRT*"),
        ("Baidu-Apollo-EM_1807.08048.pdf", "https://arxiv.org/pdf/1807.08048.pdf", "Baidu Apollo EM Motion Planner"),
        ("AD-MLP-OpenLoop_2305.10430.pdf", "https://arxiv.org/pdf/2305.10430.pdf", "Rethinking Open-Loop Evaluation (AD-MLP)"),
        ("ChauffeurNet_1812.03079.pdf", "https://arxiv.org/pdf/1812.03079.pdf", "ChauffeurNet Perturbation Imitation Learning"),
        ("DiffusionDrive_2411.15139.pdf", "https://arxiv.org/pdf/2411.15139.pdf", "DiffusionDrive Truncated Diffusion E2E"),
        ("RAF-VLA_2609.17728.pdf", "https://arxiv.org/pdf/2609.17728.pdf", "RAF-VLA Future Representation Alignment + GRPO"),
        ("Cruise-PostMortem-Koopman_2406.05281.pdf", "https://arxiv.org/pdf/2406.05281.pdf", "Cruise Robotaxi Pedestrian Dragging Analysis (Koopman)"),
    ],
}

# Hugging Face model & dataset metadata cards grouped by domain
HF_REPOS = {
    "street": [
        ("models", "Qwen/Qwen-Drive-1.0-4B"),
        ("models", "AutowareFoundation/auto_e2e"),
        ("models", "nvidia/Alpamayo2-Edge"),
        ("models", "nvidia/Alpamayo2-Super"),
        ("models", "nvidia/Alpamayo-1.5-10B"),
        ("models", "nvidia/Alpamayo-R1-10B"),
        ("models", "Oscar-Huang/AutoMoT"),
        ("models", "Eachannn/VLArena"),
        ("datasets", "nvidia/PhysicalAI-Autonomous-Vehicles"),
        ("datasets", "KIT-MRT/KITScenes-Multimodal"),
        ("datasets", "kit-mrt/kitscenes-longtail"),
        ("datasets", "commaai/commavq"),
        ("datasets", "commaai/commaSteeringControl"),
    ],
    "racing": [
        ("models", "SerValera/RaceVLA_models"),
        ("models", "facebook/dinov3-vits16"),
        ("models", "depth-anything/Depth-Anything-V2-Small-hf"),
        ("models", "nvidia/segformer-b0-finetuned-ade-512-512"),
        ("datasets", "a2rl-vmax/a2rl-vmax"),
        ("datasets", "dasgringuen/assettoCorsaGym"),
    ],
    "offroad": [
        ("models", "NHirose/omnivla-original"),
        ("models", "mateoguaman/vamos"),
        ("models", "XYZ9843/GOOSE-M2F"),
        ("models", "roboticslaburjc-org/cross-dataset-visual-offroad-segmentation"),
        ("models", "CAT-IROS-2026/cat"),
        ("models", "mvdelibas/mars-terrain-seg-s5mars-yolo11s"),
        ("datasets", "Voxel51/STONE"),
        ("datasets", "Skyy93/GOOSELoc"),
        ("datasets", "Voxel51/treescope-vat0723-multimodal"),
        ("datasets", "Voxel51/Construction-Site-Traversability"),
        ("datasets", "apairo-robotics/tartandrive_offroad"),
        ("datasets", "mateoguaman/VAMOS_dataset"),
        ("datasets", "Winter24/3d_pointcloud_rubber_tree"),
        ("datasets", "vla-model/construction-multimodel-dataset"),
    ],
}


def clone_repo(rel_name: str, url: str) -> dict:
    dest = REPOS_DIR / rel_name
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists():
        return {"name": rel_name, "url": url, "status": "already_exists"}
    env = os.environ.copy()
    env["GIT_TERMINAL_PROMPT"] = "0"
    env["GIT_LFS_SKIP_SMUDGE"] = "1"
    try:
        res = subprocess.run(
            ["git", "clone", "--depth", "1", "--single-branch", url, str(dest)],
            env=env, capture_output=True, text=True, timeout=180,
        )
        return {
            "name": rel_name, "url": url,
            "status": "cloned" if res.returncode == 0 else "failed",
            "error": "" if res.returncode == 0 else (res.stderr or res.stdout).strip()[:240],
        }
    except Exception as e:
        return {"name": rel_name, "url": url, "status": "error", "error": str(e)[:240]}


def download_paper(filename: str, url: str, title: str) -> dict:
    PAPERS_DIR.mkdir(parents=True, exist_ok=True)
    dest = PAPERS_DIR / filename
    if dest.exists() and dest.stat().st_size > 10_000:
        return {"filename": filename, "title": title, "url": url, "status": "already_exists"}
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 AD-Research-Archiver/2.0"})
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = resp.read()
        if data[:4] != b"%PDF":
            return {"filename": filename, "title": title, "url": url, "status": "not_pdf"}
        dest.write_bytes(data)
        return {"filename": filename, "title": title, "url": url, "status": "downloaded", "size_mb": round(len(data) / 1048576, 2)}
    except Exception as e:
        return {"filename": filename, "title": title, "url": url, "status": "failed", "error": str(e)[:240]}


def fetch_hf_metadata(kind: str, repo_id: str) -> dict:
    dest_dir = HF_DIR / kind / repo_id.replace("/", "__")
    dest_dir.mkdir(parents=True, exist_ok=True)
    base_url = f"https://huggingface.co/{'datasets/' if kind == 'datasets' else ''}{repo_id}"
    headers = {"User-Agent": "Mozilla/5.0 AD-Research-Archiver/2.0"}
    files = []
    for fname, url in [("hf_api_metadata.json", f"https://huggingface.co/api/{kind}/{repo_id}"), ("README.md", f"{base_url}/raw/main/README.md")]:
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as resp:
                (dest_dir / fname).write_bytes(resp.read())
            files.append(fname)
        except Exception:
            pass
    return {"kind": kind, "repo_id": repo_id, "url": base_url, "status": "fetched" if files else "failed_or_gated", "files": files}


def main() -> None:
    parser = argparse.ArgumentParser(description="Download 2024-2026 Autonomous Driving Research Pack")
    parser.add_argument("--domain", choices=["all", "street", "racing", "offroad", "fullstack", "foundations"], default="all")
    parser.add_argument("--skip-repos", action="store_true")
    parser.add_argument("--skip-papers", action="store_true")
    parser.add_argument("--skip-hf", action="store_true")
    args = parser.parse_args()

    domains = ["street", "racing", "offroad", "fullstack", "foundations"] if args.domain == "all" else [args.domain]
    manifest = {"generated_at": time.strftime("%Y-%m-%d %H:%M:%S"), "domain": args.domain, "repos": [], "papers": [], "huggingface": []}

    if not args.skip_repos:
        tasks = [item for d in domains for item in GITHUB_REPOS.get(d, [])]
        print(f"=== Cloning {len(tasks)} GitHub repos ({args.domain}) ===", flush=True)
        with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
            for r in ex.map(lambda t: clone_repo(*t), tasks):
                manifest["repos"].append(r)
                print(f"  [REPO] {r['name']}: {r['status']} {r.get('error', '')}", flush=True)

    if not args.skip_papers:
        tasks = [item for d in domains for item in ARXIV_PAPERS.get(d, [])]
        print(f"\n=== Downloading {len(tasks)} arXiv PDFs ({args.domain}) ===", flush=True)
        with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
            for r in ex.map(lambda t: download_paper(*t), tasks):
                manifest["papers"].append(r)
                print(f"  [PAPER] {r['filename']}: {r['status']} {r.get('error', '')}", flush=True)

    if not args.skip_hf:
        tasks = [item for d in domains for item in HF_REPOS.get(d, [])]
        print(f"\n=== Fetching {len(tasks)} Hugging Face cards ({args.domain}) ===", flush=True)
        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
            for r in ex.map(lambda t: fetch_hf_metadata(*t), tasks):
                manifest["huggingface"].append(r)
                print(f"  [HF] {r['kind']}/{r['repo_id']}: {r['status']} files={r['files']}", flush=True)

    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"\nDone! Manifest saved to {MANIFEST_PATH}")


if __name__ == "__main__":
    main()
