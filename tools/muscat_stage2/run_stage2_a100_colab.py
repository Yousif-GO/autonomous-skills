#!/usr/bin/env python3
"""Complete Zero-Build Google Colab A100 Orchestrator for Stage 2 Muscat Policy Fine-Tuning.

End-to-end resumable pipeline:
  1. Verifies A100/GPU & clones `Yousif-GO/sunnypilot` (with `opendbc_repo` submodule)
     + `klebeer/openpilot-local-finetune`, installing zero-Cython Colab shims.
  2. Runs `test_muscat_targets.py` unit tests validating all 6 dataset fixes.
  3. Fetches SHA-256 verified North Nevada V2 split model (`driving_vision.onnx` +
     `driving_policy.onnx`).
  4. Extracts frozen `driving_vision.onnx` 512-D embeddings + 100 Hz kinematics for
     all ready full-video Drive segments (local `/tmp` staging -> A100 CUDA ORT
     -> atomic Drive cache + immediate temp cleanup) plus neighbor `rlog.zst`
     kinematics for 60s boundary stitching.
  5. Trains `driving_policy.onnx` on A100 GPU with Desire timing jitter, NR-RFT,
     boundary-stitched hidden history & kinematics, and strong OP straight anchor.
  6. Exports `driving_policy_muscat_v1.onnx` via `export_policy.py`.
  7. Runs standalone `onnxruntime` Gate 1 + Gate 2 audit on held-out hotspot test routes.
"""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import csv
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
  sys.path.insert(0, str(SCRIPT_DIR))


def run_cmd(cmd: list[str], env: dict[str, str] | None = None, check: bool = True, cwd: str | Path | None = None) -> subprocess.CompletedProcess:
  return subprocess.run(cmd, env=env, cwd=str(cwd) if cwd else None, text=True, capture_output=False, check=check)


def detect_dataset_dir(explicit: Path | None) -> Path:
  if explicit is not None:
    if not explicit.exists():
      raise SystemExit(f"Dataset dir not found: {explicit}")
    return explicit.resolve()
  candidates = [
    Path("/content/drive/MyDrive/my muscat comma4 training dataset"),
    Path("/content/drive/MyDrive/muscat_dataset"),
    SCRIPT_DIR.parent.parent / "muscat_dataset",
  ]
  for c in candidates:
    if c.exists():
      return c.resolve()
  raise SystemExit(f"Could not auto-detect Muscat dataset dir in {candidates}. Pass --dataset-dir.")


def ensure_repos(sunnypilot_dir: Path, finetune_repo: Path) -> None:
  if not sunnypilot_dir.exists():
    print(f"[1/7] Cloning Yousif-GO/sunnypilot (custom-c4) -> {sunnypilot_dir}", flush=True)
    run_cmd(["git", "clone", "--depth", "1", "-b", "custom-c4", "https://github.com/Yousif-GO/sunnypilot.git", str(sunnypilot_dir)])
  if not (sunnypilot_dir / "opendbc_repo" / "opendbc").exists():
    print("[1/7] Initializing opendbc_repo submodule...", flush=True)
    run_cmd(["git", "-C", str(sunnypilot_dir), "submodule", "update", "--init", "--depth", "1", "opendbc_repo"])
  if not finetune_repo.exists():
    print(f"[1/7] Cloning klebeer/openpilot-local-finetune -> {finetune_repo}", flush=True)
    run_cmd(["git", "clone", "--depth", "1", "https://github.com/klebeer/openpilot-local-finetune.git", str(finetune_repo)])


def collect_segments_for_extraction(dataset_dir: Path) -> tuple[list[str], list[str]]:
  """Find all full-video segments on disk + adjacent rlog-only neighbors for boundary stitching."""
  seg_root = dataset_dir / "segments"
  ready_video: list[str] = []
  seen: set[str] = set()

  seg_csv = dataset_dir / "segments.csv"
  if seg_csv.exists():
    with open(seg_csv, newline="", encoding="utf-8") as f:
      for row in csv.DictReader(f):
        sn = row["seg_name"]
        d = seg_root / sn
        if sn not in seen and (d / "fcamera.hevc").exists() and (d / "ecamera.hevc").exists() and (d / "rlog.zst").exists():
          seen.add(sn)
          ready_video.append(sn)

  if seg_root.exists():
    for d in sorted(seg_root.iterdir()):
      sn = d.name
      if d.is_dir() and sn not in seen and (d / "fcamera.hevc").exists() and (d / "ecamera.hevc").exists() and (d / "rlog.zst").exists():
        seen.add(sn)
        ready_video.append(sn)

  # Find adjacent neighbors that have rlog.zst (even if missing full video) for Fix #5 stitching
  kin_only: list[str] = []
  for sn in ready_video:
    parts = sn.split("--")
    if len(parts) < 3:
      continue
    try:
      rt, idx = f"{parts[0]}--{parts[1]}", int(parts[2])
    except ValueError:
      continue
    for nb_idx in (idx - 1, idx + 1):
      if nb_idx < 0:
        continue
      nb = f"{rt}--{nb_idx}"
      if nb not in seen and nb not in kin_only and (seg_root / nb / "rlog.zst").exists():
        kin_only.append(nb)

  return sorted(ready_video), sorted(kin_only)


def extract_one_segment(
    sn: str,
    seg_src: Path,
    model_dir: Path,
    replays_dir: Path,
    kin_dir: Path,
    sunnypilot_dir: Path,
    finetune_repo: Path,
    env: dict[str, str],
    use_cuda: bool,
) -> tuple[str, float, str]:
  out_rep = replays_dir / f"{sn}.npz"
  out_kin = kin_dir / f"{sn}.npz"
  if out_rep.exists() and out_kin.exists():
    return sn, 0.0, "cached"

  t0 = time.monotonic()
  tmp_dir = Path(tempfile.mkdtemp(prefix=f"st2_{sn}_"))
  try:
    # Copy from Drive FUSE to local SSD /tmp for fast sequential decode + zero FUSE stalls
    for fn in ("fcamera.hevc", "ecamera.hevc", "rlog.zst"):
      shutil.copy2(seg_src / fn, tmp_dir / fn)

    if not out_kin.exists():
      from muscat_targets import read_segment_timeline, save_timeline_npz
      tl = read_segment_timeline(tmp_dir / "rlog.zst")
      tmp_kin = out_kin.with_suffix(".tmp.npz")
      save_timeline_npz(tmp_kin, tl)
      os.replace(tmp_kin, out_kin)

    if not out_rep.exists():
      tmp_rep = tmp_dir / f"{sn}.tmp.npz"
      code = (
        "import sys; sys.path.insert(0, %r); "
        "from colab_shims import patch_replay_split_for_colab; "
        "rs = patch_replay_split_for_colab(%r, %r, use_cuda=%s); "
        "rs.main(%r, %r, %r, 0, chain=True, chains=(0,))"
      ) % (
        str(SCRIPT_DIR), str(sunnypilot_dir), str(finetune_repo),
        "True" if use_cuda else "False", str(tmp_dir), str(model_dir), str(tmp_rep),
      )
      res = subprocess.run([sys.executable, "-c", code], env=env, capture_output=True, text=True, check=True)
      drive_tmp_rep = out_rep.with_suffix(".tmp.npz")
      shutil.copy2(tmp_rep, drive_tmp_rep)
      os.replace(drive_tmp_rep, out_rep)
      last = res.stdout.strip().splitlines()[-1] if res.stdout.strip() else "ok"
    else:
      last = "kinematics refreshed"
    return sn, time.monotonic() - t0, last
  finally:
    shutil.rmtree(tmp_dir, ignore_errors=True)


def main() -> int:
  parser = argparse.ArgumentParser(description="End-to-End Stage 2 A100 Colab Training & Gate Verification")
  parser.add_argument("--dataset-dir", type=Path, default=None)
  parser.add_argument("--work-dir", type=Path, default=None)
  parser.add_argument("--sunnypilot-dir", type=Path, default=Path("/content/sunnypilot"))
  parser.add_argument("--finetune-repo", type=Path, default=Path("/content/openpilot-local-finetune"))
  parser.add_argument("--base-ref", default="83b81b83cdf76a577946a1567f4644e1a018443c")
  parser.add_argument("--epochs", type=int, default=20)
  parser.add_argument("--batch-size", type=int, default=512)
  parser.add_argument("--lr", type=float, default=1e-4)
  parser.add_argument("--workers", type=int, default=2)
  parser.add_argument("--ort-threads", type=int, default=4)
  parser.add_argument("--max-segments", type=int, default=0)
  parser.add_argument("--cpu-extract", action="store_true")
  parser.add_argument("--skip-extract", action="store_true")
  parser.add_argument("--skip-train", action="store_true")
  args = parser.parse_args()

  import torch
  gpu_name = torch.cuda.get_device_name(0) if torch.cuda.is_available() else "CPU"
  print(f"=== Muscat Stage 2 A100 Pipeline | PyTorch {torch.__version__} | Device: {gpu_name} ===", flush=True)

  dataset_dir = detect_dataset_dir(args.dataset_dir)
  work_dir = (args.work_dir or (dataset_dir / "stage2_work")).resolve()
  model_dir = work_dir / "base_model"
  replays_dir = work_dir / "replays"
  kin_dir = work_dir / "kinematics"
  run_dir = work_dir / "runs" / "muscat_v1"
  export_dir = work_dir / "exports"
  for d in (model_dir, replays_dir, kin_dir, run_dir, export_dir):
    d.mkdir(parents=True, exist_ok=True)

  ensure_repos(args.sunnypilot_dir, args.finetune_repo)

  from colab_shims import install_colab_openpilot_shims
  sp_dir = install_colab_openpilot_shims(args.sunnypilot_dir)

  env = os.environ.copy()
  env["PYTHONPATH"] = f"{sp_dir}:{sp_dir / 'opendbc_repo'}:{args.finetune_repo}:{SCRIPT_DIR}:" + env.get("PYTHONPATH", "")
  env["ORT_THREADS"] = str(args.ort_threads)

  # Stage 2: Dataset unit tests (validates all 6 patch fixes before GPU spend)
  print("\n[2/7] Running Stage 2 dataset fix unit tests (test_muscat_targets.py)...", flush=True)
  run_cmd([sys.executable, "-m", "unittest", "-v", "test_muscat_targets"], env=env, cwd=SCRIPT_DIR)

  # Stage 3: Base split ONNX fetch
  print(f"\n[3/7] Checking split base model ({args.base_ref[:12]})...", flush=True)
  if not ((model_dir / "driving_vision.onnx").exists() and (model_dir / "driving_policy.onnx").exists()):
    run_cmd([sys.executable, str(args.finetune_repo / "fetch_model.py"), args.base_ref, str(model_dir)], env=env)
  else:
    print("  Base ONNX files already cached in:", model_dir, flush=True)

  # Stage 4: Extract frozen driving_vision.onnx features + 100 Hz kinematics
  if not args.skip_extract:
    video_segs, kin_only = collect_segments_for_extraction(dataset_dir)
    if args.max_segments > 0:
      video_segs = video_segs[:args.max_segments]
    todo = [s for s in video_segs if not ((replays_dir / f"{s}.npz").exists() and (kin_dir / f"{s}.npz").exists())]
    print(f"\n[4/7] Vision replay cache: ready={len(video_segs) - len(todo)} / {len(video_segs)} | remaining={len(todo)} | neighbor_kin={len(kin_only)}", flush=True)

    # Extract neighbor rlog-only kinematics first (fast, enables 60s boundary stitching)
    from muscat_targets import read_segment_timeline, save_timeline_npz
    for nb in kin_only:
      out_k = kin_dir / f"{nb}.npz"
      if not out_k.exists():
        tl = read_segment_timeline(dataset_dir / "segments" / nb / "rlog.zst")
        tmp_k = out_k.with_suffix(".tmp.npz")
        save_timeline_npz(tmp_k, tl)
        os.replace(tmp_k, out_k)

    if todo:
      t0 = time.monotonic()
      done = 0
      failed: list[tuple[str, str]] = []
      use_cuda = (not args.cpu_extract) and torch.cuda.is_available()
      with ThreadPoolExecutor(max_workers=max(1, args.workers)) as pool:
        futs = {
          pool.submit(
            extract_one_segment, sn, dataset_dir / "segments" / sn, model_dir,
            replays_dir, kin_dir, sp_dir, args.finetune_repo, env, use_cuda,
          ): sn
          for sn in todo
        }
        for fut in as_completed(futs):
          sn = futs[fut]
          done += 1
          try:
            _, dt_s, msg = fut.result()
            print(f"  [{done:3d}/{len(todo)}] {sn} ({dt_s:.1f}s) | {msg}", flush=True)
          except Exception as e:
            failed.append((sn, str(e)))
            print(f"  [{done:3d}/{len(todo)}] FAILED {sn}: {e}", flush=True)
      print(f"[4/7] Extraction pass finished in {time.monotonic() - t0:.1f}s | failed={len(failed)}", flush=True)
      if failed:
        print("  First failure detail:", failed[0], flush=True)
        if len(failed) > 15:
          raise SystemExit(f"Aborting: too many extraction failures ({len(failed)})")

  # Stage 5: Train driving_policy.onnx on A100 GPU
  splits_json = SCRIPT_DIR / "route_splits_stage2.json"
  if not args.skip_train:
    print(f"\n[5/7] Training Stage 2 policy (epochs={args.epochs}, batch={args.batch_size}, lr={args.lr})...", flush=True)
    cmd = [
      sys.executable, str(SCRIPT_DIR / "train_muscat_policy.py"),
      "--model-dir", str(model_dir),
      "--dataset-dir", str(dataset_dir),
      "--replay-dir", str(replays_dir),
      "--kin-dir", str(kin_dir),
      "--splits-json", str(splits_json),
      "--finetune-repo", str(args.finetune_repo),
      "--out-dir", str(run_dir),
      "--epochs", str(args.epochs),
      "--batch-size", str(args.batch_size),
      "--lr", str(args.lr),
    ]
    run_cmd(cmd, env=env)

  # Stage 6: Export tuned ONNX & check PyTorch <-> ORT parity
  out_onnx = export_dir / "driving_policy_muscat_v1.onnx"
  print(f"\n[6/7] Exporting verified FP16 ONNX -> {out_onnx}", flush=True)
  run_cmd([
    sys.executable, str(args.finetune_repo / "export_policy.py"),
    str(model_dir), str(run_dir / "policy_finetuned.pt"), str(out_onnx),
  ], env=env)

  # Stage 7: Held-Out Gate 1 & Gate 2 ONNXRuntime Audit
  audit_json = export_dir / "gate1_gate2_onnx_audit.json"
  print(f"\n[7/7] Running ONNXRuntime Gate 1 + Gate 2 Audit on held-out hotspot test routes...", flush=True)
  res = subprocess.run([
    sys.executable, str(SCRIPT_DIR / "verify_stage2_gates.py"),
    "--stock-onnx", str(model_dir / "driving_policy.onnx"),
    "--tuned-onnx", str(out_onnx),
    "--dataset-dir", str(dataset_dir),
    "--replay-dir", str(replays_dir),
    "--kin-dir", str(kin_dir),
    "--splits-json", str(splits_json),
    "--out-json", str(audit_json),
  ], env=env, text=True)

  print(f"\n=== DONE ===\nExported ONNX: {out_onnx}\nGate Audit JSON: {audit_json}\nGate Audit Exit Code: {res.returncode}")
  return res.returncode


if __name__ == "__main__":
  raise SystemExit(main())
