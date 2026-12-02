#!/usr/bin/env python3
"""
Download all autonomous driving research papers, GitHub repositories (shallow),
and Hugging Face model/dataset metadata cards (GIT_LFS_SKIP_SMUDGE=1) for the
Comma Four + Jetson Orin NX 16GB Knowledge Base.
"""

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
MANIFEST_PATH = ROOT / "scripts" / "download_manifest.json"

# Existing repos in workspace root to symlink instead of duplicating
EXISTING_ROOT_REPOS = {
    "openpilot_ecosystem/sunnypilot": ROOT / "sunnypilot",
    "frontier_models/auto_e2e": ROOT / "auto_e2e",
    "frontier_models/Qwen-Drive-1.0": ROOT / "Qwen-Drive-1.0",
}

GITHUB_REPOS = {
    "openpilot_ecosystem": [
        ("zoompilot-jetlink", "https://github.com/zoompilot/jetlink.git"),
        ("zoompilot-jetlink-model-index", "https://github.com/zoompilot/jetlink-model-index.git"),
        ("openpilot-local-finetune", "https://github.com/klebeer/openpilot-local-finetune.git"),
        ("opendbc", "https://github.com/commaai/opendbc.git"),
        ("FrogPilot", "https://github.com/422415/FrogPilot.git"),
        ("StarPilot", "https://github.com/StarPilotHQ/StarPilot.git"),
    ],
    "frontier_models": [
        ("SparseWAM", "https://github.com/AutoLab-SAI-SJTU/SparseWAM.git"),
        ("recogdrive", "https://github.com/xiaomi-research/recogdrive.git"),
        ("Hydra-MDP", "https://github.com/NVlabs/Hydra-MDP.git"),
        ("alpamayo1.5", "https://github.com/NVlabs/alpamayo1.5.git"),
        ("alpasim", "https://github.com/NVlabs/alpasim.git"),
        ("SpanVLA", "https://github.com/motional/SpanVLA.git"),
    ],
    "universities": [
        ("TUM-Frenetix", "https://github.com/TUM-AVS/Frenetix.git"),
        ("TUM-Frenetix-Motion-Planner", "https://github.com/TUM-AVS/Frenetix-Motion-Planner.git"),
        ("TUM-Frenetix-RL", "https://github.com/TUM-AVS/Frenetix-RL.git"),
        ("TUM-commonroad-io", "https://github.com/CommonRoad/commonroad-io.git"),
        ("TUM-commonroad-raceline-planner", "https://github.com/CommonRoad/commonroad-raceline-planner.git"),
        ("TUM-EthicalTrajectoryPlanning", "https://github.com/TUMFTM/EthicalTrajectoryPlanning.git"),
        ("TUM-SPARK-camera-det", "https://github.com/TUMFTM/SPARK-camera-det.git"),
        ("TUM-FM-AD-Survey", "https://github.com/TUM-AVS/FM-AD-Survey.git"),
        ("POLIMI-ActThinkAbstain", "https://github.com/AIRLab-POLIMI/ActThinkAbstain.git"),
        ("POLIMI-BTGenBot-2", "https://github.com/AIRLab-POLIMI/BTGenBot-2.git"),
        ("POLIMI-multimodal-BT", "https://github.com/AIRLab-POLIMI/multimodal-BT.git"),
        ("POLIMI-ROAMFREE", "https://github.com/AIRLab-POLIMI/ROAMFREE.git"),
        ("KIT-MRT-KITScenes-Multimodal", "https://github.com/KIT-MRT/KITScenes-Multimodal.git"),
        ("OpenDriveLab-E2E-AD", "https://github.com/OpenDriveLab/End-to-end-Autonomous-Driving.git"),
    ],
    "industry": [
        ("waymo-open-dataset", "https://github.com/waymo-research/waymo-open-dataset.git"),
        ("nuplan-devkit", "https://github.com/motional/nuplan-devkit.git"),
        ("Apollo-Vision-Net", "https://github.com/ApolloAuto/Apollo-Vision-Net.git"),
        ("Apollo-Vision-Net-Deployment", "https://github.com/ApolloAuto/Apollo-Vision-Net-Deployment.git"),
        ("wayve-LingoQA", "https://github.com/wayveai/LingoQA.git"),
        ("wayve-wayve_scenes", "https://github.com/wayveai/wayve_scenes.git"),
        ("argoverse-av2-api", "https://github.com/argoverse/av2-api.git"),
    ],
}

# Verified arXiv paper PDFs to download
ARXIV_PAPERS = [
    ("Qwen-Drive-1.0_2609.00111.pdf", "https://arxiv.org/pdf/2609.00111.pdf", "Qwen-Drive-1.0: An Initial Step towards a Vision-Language Foundation Model for Autonomous Driving"),
    ("SparseWAM_2611.00044.pdf", "https://arxiv.org/pdf/2611.00044.pdf", "SparseWAM: Driving World-Action Models are Worth 16 Register Tokens"),
    ("BADAS-3.0_2611.26294.pdf", "https://arxiv.org/pdf/2611.26294.pdf", "BADAS-3.0: Single-Camera Real-Time Video Encoder & Planning"),
    ("SpanVLA_2604.19710.pdf", "https://arxiv.org/pdf/2604.19710.pdf", "SpanVLA: Efficient Action Bridging and Learning from Negative-Recovery Samples for VLA"),
    ("Alpamayo-R1_2511.00088.pdf", "https://arxiv.org/pdf/2511.00088.pdf", "Alpamayo-R1: Bridging Reasoning and Action Prediction for Generalizable AD in the Long Tail"),
    ("ReCogDrive_2506.08052.pdf", "https://arxiv.org/pdf/2506.08052.pdf", "ReCogDrive: A Reinforced Cognitive Framework for End-to-End Autonomous Driving"),
    ("Hydra-MDP_2406.06978.pdf", "https://arxiv.org/pdf/2406.06978.pdf", "Hydra-MDP: End-to-end Multimodal Planning with Multi-target Hydra-Distillation"),
    ("Hydra-MDP-PP_2503.12820.pdf", "https://arxiv.org/pdf/2503.12820.pdf", "Hydra-MDP++: Advancing End-to-End Driving via Expert-Guided Hydra-Distillation"),
    ("TUM-Frenetix_2402.01443.pdf", "https://arxiv.org/pdf/2402.01443.pdf", "FRENETIX: A High-Performance and Modular Motion Planning Framework for Autonomous Driving"),
    ("TUM-FM-AD-Survey_2506.11526.pdf", "https://arxiv.org/pdf/2506.11526.pdf", "Foundation Models in Autonomous Driving: A Survey on Scenario Generation and Analysis"),
    ("POLIMI-ActThinkAbstain_2603.05147.pdf", "https://arxiv.org/pdf/2603.05147.pdf", "Act, Think or Abstain: Complexity-Aware Adaptive Inference for VLA Models"),
    ("POLIMI-BTGenBot-2_2602.01870.pdf", "https://arxiv.org/pdf/2602.01870.pdf", "BTGenBot-2: Efficient Behavior Tree Generation with Small Language Models"),
    ("KITScenes-Multimodal_2606.02956.pdf", "https://arxiv.org/pdf/2606.02956.pdf", "The Road Ahead in Autonomous Driving: The KITScenes Multimodal Dataset"),
    ("KITScenes-LongTail_2603.23607.pdf", "https://arxiv.org/pdf/2603.23607.pdf", "KITScenes LongTail Dataset"),
    ("Waymo-EMMA_2410.23262.pdf", "https://arxiv.org/pdf/2410.23262.pdf", "EMMA: End-to-End Multimodal Model for Autonomous Driving"),
    ("Wayve-GAIA-2_2503.20523.pdf", "https://arxiv.org/pdf/2503.20523.pdf", "GAIA-2: A Controllable Multi-View Generative World Model for Autonomous Driving"),
    ("Wayve-LingoQA_2312.14115.pdf", "https://arxiv.org/pdf/2312.14115.pdf", "LingoQA: Visual Question Answering for Autonomous Driving"),
    ("LiAuto-MindVLA-U1_2605.12624.pdf", "https://arxiv.org/pdf/2605.12624.pdf", "MindVLA-U1: VLA Beats VA with Unified Streaming Architecture for Autonomous Driving"),
    ("Mobileye-RSS_1708.06374.pdf", "https://arxiv.org/pdf/1708.06374.pdf", "On a Formal Model of Safe and Scalable Self-driving Cars (RSS)"),
    ("OpenDriveLab-UniAD_2212.10156.pdf", "https://arxiv.org/pdf/2212.10156.pdf", "Planning-oriented Autonomous Driving (UniAD)"),
    ("OpenDriveLab-E2E-Survey_2306.16927.pdf", "https://arxiv.org/pdf/2306.16927.pdf", "End-to-End Autonomous Driving: Challenges and Frontiers (IEEE T-PAMI)"),
    ("NAVSIM_2406.15349.pdf", "https://arxiv.org/pdf/2406.15349.pdf", "NAVSIM: Data-Driven Non-Reactive Autonomous Vehicle Simulation and Benchmarking"),
]

# Hugging Face model & dataset cards (metadata only via GIT_LFS_SKIP_SMUDGE=1 or raw README)
HF_REPOS = [
    ("models", "Qwen/Qwen-Drive-1.0-4B"),
    ("models", "AutowareFoundation/auto_e2e"),
    ("models", "nvidia/Alpamayo2-Edge"),
    ("models", "nvidia/Alpamayo-1.5-10B"),
    ("datasets", "nvidia/PhysicalAI-Autonomous-Vehicles"),
    ("datasets", "kit-mrt/kitscenes-longtail"),
    ("datasets", "commaai/commavq"),
    ("datasets", "commaai/commaSteeringControl"),
]


def dir_size_mb(path: Path) -> float:
    total = 0
    for p in path.rglob("*"):
        if p.is_file() and not p.is_symlink():
            try:
                total += p.stat().st_size
            except OSError:
                pass
    return round(total / (1024 * 1024), 2)


def clone_repo(category: str, name: str, url: str) -> dict:
    dest = REPOS_DIR / category / name
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists():
        return {
            "category": category,
            "name": name,
            "url": url,
            "path": str(dest),
            "status": "already_exists",
            "size_mb": dir_size_mb(dest),
        }
    env = os.environ.copy()
    env["GIT_TERMINAL_PROMPT"] = "0"
    env["GIT_LFS_SKIP_SMUDGE"] = "1"
    cmd = ["git", "clone", "--depth", "1", "--single-branch", url, str(dest)]
    try:
        res = subprocess.run(cmd, env=env, capture_output=True, text=True, timeout=180)
        if res.returncode == 0:
            return {
                "category": category,
                "name": name,
                "url": url,
                "path": str(dest),
                "status": "cloned",
                "size_mb": dir_size_mb(dest),
            }
        else:
            return {
                "category": category,
                "name": name,
                "url": url,
                "path": str(dest),
                "status": "failed",
                "error": (res.stderr or res.stdout).strip()[:300],
            }
    except Exception as e:
        return {
            "category": category,
            "name": name,
            "url": url,
            "path": str(dest),
            "status": "error",
            "error": str(e)[:300],
        }


def download_paper(filename: str, url: str, title: str) -> dict:
    PAPERS_DIR.mkdir(parents=True, exist_ok=True)
    dest = PAPERS_DIR / filename
    if dest.exists() and dest.stat().st_size > 10_000:
        return {
            "filename": filename,
            "title": title,
            "url": url,
            "path": str(dest),
            "status": "already_exists",
            "size_mb": round(dest.stat().st_size / (1024 * 1024), 2),
        }
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AD-Research-Archiver/1.0"},
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = resp.read()
        if data[:4] != b"%PDF":
            return {
                "filename": filename,
                "title": title,
                "url": url,
                "path": str(dest),
                "status": "not_pdf",
                "error": f"Response did not start with %PDF (got {len(data)} bytes)",
            }
        dest.write_bytes(data)
        return {
            "filename": filename,
            "title": title,
            "url": url,
            "path": str(dest),
            "status": "downloaded",
            "size_mb": round(len(data) / (1024 * 1024), 2),
        }
    except Exception as e:
        return {
            "filename": filename,
            "title": title,
            "url": url,
            "path": str(dest),
            "status": "failed",
            "error": str(e)[:300],
        }


def fetch_hf_metadata(kind: str, repo_id: str) -> dict:
    safe_name = repo_id.replace("/", "__")
    dest_dir = HF_DIR / kind / safe_name
    dest_dir.mkdir(parents=True, exist_ok=True)
    base_url = f"https://huggingface.co/{'datasets/' if kind == 'datasets' else ''}{repo_id}"
    api_url = f"https://huggingface.co/api/{kind}/{repo_id}"
    readme_url = f"{base_url}/raw/main/README.md"
    result = {
        "kind": kind,
        "repo_id": repo_id,
        "url": base_url,
        "path": str(dest_dir),
        "files": [],
    }
    headers = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AD-Research-Archiver/1.0"}
    # Fetch HF API JSON metadata
    try:
        req = urllib.request.Request(api_url, headers=headers)
        with urllib.request.urlopen(req, timeout=30) as resp:
            meta = resp.read()
        (dest_dir / "hf_api_metadata.json").write_bytes(meta)
        result["files"].append("hf_api_metadata.json")
        meta_obj = json.loads(meta.decode("utf-8", errors="ignore"))
        result["gated"] = meta_obj.get("gated", False)
        result["likes"] = meta_obj.get("likes", None)
        result["downloads"] = meta_obj.get("downloads", None)
    except Exception as e:
        result["api_error"] = str(e)[:200]

    # Fetch README.md
    try:
        req = urllib.request.Request(readme_url, headers=headers)
        with urllib.request.urlopen(req, timeout=30) as resp:
            readme = resp.read()
        (dest_dir / "README.md").write_bytes(readme)
        result["files"].append("README.md")
    except Exception as e:
        result["readme_error"] = str(e)[:200]

    result["status"] = "fetched" if result["files"] else "failed_or_gated"
    return result


def main():
    REPOS_DIR.mkdir(parents=True, exist_ok=True)
    PAPERS_DIR.mkdir(parents=True, exist_ok=True)
    HF_DIR.mkdir(parents=True, exist_ok=True)

    # Create symlinks for existing root repos
    symlinks_info = []
    for rel_path, target in EXISTING_ROOT_REPOS.items():
        link_path = REPOS_DIR / rel_path
        link_path.parent.mkdir(parents=True, exist_ok=True)
        if not link_path.exists() and target.exists():
            link_path.symlink_to(target)
        symlinks_info.append({
            "link": str(link_path),
            "target": str(target),
            "exists": target.exists(),
        })

    print("=== 1/3 Cloning GitHub repositories (shallow --depth 1) ===", flush=True)
    repo_tasks = []
    for cat, items in GITHUB_REPOS.items():
        for name, url in items:
            repo_tasks.append((cat, name, url))

    repo_results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        futs = [ex.submit(clone_repo, cat, name, url) for cat, name, url in repo_tasks]
        for f in concurrent.futures.as_completed(futs):
            r = f.result()
            repo_results.append(r)
            print(f"  [REPO] {r['category']}/{r['name']}: {r['status']} ({r.get('size_mb', 0)} MB) {r.get('error', '')}", flush=True)

    print("\n=== 2/3 Downloading arXiv research papers ===", flush=True)
    paper_results = []
    # Polite concurrency for arXiv (3 workers)
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
        futs = [ex.submit(download_paper, fn, url, title) for fn, url, title in ARXIV_PAPERS]
        for f in concurrent.futures.as_completed(futs):
            r = f.result()
            paper_results.append(r)
            print(f"  [PAPER] {r['filename']}: {r['status']} ({r.get('size_mb', 0)} MB) {r.get('error', '')}", flush=True)

    print("\n=== 3/3 Fetching Hugging Face model & dataset metadata cards ===", flush=True)
    hf_results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        futs = [ex.submit(fetch_hf_metadata, kind, rid) for kind, rid in HF_REPOS]
        for f in concurrent.futures.as_completed(futs):
            r = f.result()
            hf_results.append(r)
            print(f"  [HF] {r['kind']}/{r['repo_id']}: {r['status']} files={r['files']} gated={r.get('gated')}", flush=True)

    manifest = {
        "generated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "existing_root_symlinks": symlinks_info,
        "repos": sorted(repo_results, key=lambda x: (x["category"], x["name"])),
        "papers": sorted(paper_results, key=lambda x: x["filename"]),
        "huggingface": sorted(hf_results, key=lambda x: (x["kind"], x["repo_id"])),
    }
    MANIFEST_PATH.parent.mkdir(parents=True, exist_ok=True)
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2))
    print(f"\nManifest written to {MANIFEST_PATH}", flush=True)


if __name__ == "__main__":
    main()
