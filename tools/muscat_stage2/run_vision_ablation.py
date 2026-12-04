#!/usr/bin/env python3
"""Vision-Embedding Causal Sensitivity Ablation & Latency Check for Stage 2 Policy.

Proves the fine-tuned `driving_policy_muscat_v1.onnx` actively reads cross-street
curb/road geometry from frozen `driving_vision.onnx` 512-D embeddings rather than
blindly executing a fixed arc on Desire pulse alone.

Tests 3 identical-Desire visual inputs on held-out `hard_hotspot_test_routes` turns:
  1. `real_vision_feats`       : real driving_vision.onnx embeddings from that intersection
  2. `shuffled_straight_feats` : embeddings from straight OP highway/arterial segments (no cross street!)
  3. `zero_vision_feats`       : all zeros
"""
from __future__ import annotations

import argparse
import base64
import json
from pathlib import Path
import pickle
import sys
import time
from typing import Any

import numpy as np
import onnx
import onnxruntime as ort

STAGE2_CODE = Path("/content/drive/MyDrive/my muscat comma4 training dataset/stage2_colab")
if str(STAGE2_CODE) not in sys.path:
  sys.path.insert(0, str(STAGE2_CODE))

from muscat_targets import (  # noqa: E402
  CLASS_HUMAN_TURN_L,
  CLASS_HUMAN_TURN_R,
  CLASS_OPENPILOT,
  N_LABEL,
)
from train_muscat_policy import (  # noqa: E402
  PLAN_N,
  PLAN_W,
  Y_IDX,
  YAW_IDX,
  YAW_RATE_IDX,
  MuscatPolicyDataset,
  _load_csv_events,
  resolve_route_splits,
)


def run_ort_fast(sess: ort.InferenceSession, feats: np.ndarray, desire: np.ndarray) -> np.ndarray:
  in_t = {i.name: i.type for i in sess.get_inputs()}
  fd = np.float16 if in_t["features_buffer"] == "tensor(float16)" else np.float32
  dd = np.float16 if in_t["desire_pulse"] == "tensor(float16)" else np.float32
  td = np.float16 if in_t["traffic_convention"] == "tensor(float16)" else np.float32
  tc = np.array([[1.0, 0.0]], dtype=td)
  outs = []
  for i in range(len(feats)):
    out = sess.run(None, {
      "desire_pulse": desire[i:i + 1].astype(dd),
      "traffic_convention": tc,
      "features_buffer": feats[i:i + 1].astype(fd),
    })[0][0].astype(np.float32)
    outs.append(out)
  return np.stack(outs, axis=0)


def extract_lat(raw: np.ndarray, plan_slice: slice) -> np.ndarray:
  ps = int(plan_slice.start or 0)
  plan = raw[:, ps:ps + PLAN_N * PLAN_W].reshape(-1, PLAN_N, PLAN_W)[:, :N_LABEL]
  return np.stack([plan[..., Y_IDX], plan[..., YAW_IDX], plan[..., YAW_RATE_IDX]], axis=-1)


def main() -> int:
  parser = argparse.ArgumentParser()
  parser.add_argument("--tuned-onnx", type=Path, required=True)
  parser.add_argument("--stock-onnx", type=Path, required=True)
  parser.add_argument("--dataset-dir", type=Path, required=True)
  parser.add_argument("--replay-dir", type=Path, required=True)
  parser.add_argument("--kin-dir", type=Path, required=True)
  parser.add_argument("--splits-json", type=Path, required=True)
  parser.add_argument("--out-json", type=Path, required=True)
  args = parser.parse_args()

  import torch
  onnx_model = onnx.load(str(args.tuned_onnx))
  onnx.checker.check_model(onnx_model)
  meta = {p.key: p.value for p in onnx_model.metadata_props}
  slices = pickle.loads(base64.b64decode(meta["output_slices"]))

  replay_segs = sorted(p.stem.split("_c")[0] for p in args.replay_dir.glob("*.npz"))
  _, _, test_segs = resolve_route_splits(replay_segs, args.splits_json, 0.15, 0.15, 42)
  csv_turns, csv_tks = _load_csv_events(args.dataset_dir)
  test_ds = MuscatPolicyDataset(test_segs, args.replay_dir, args.dataset_dir, args.kin_dir, csv_turns, csv_tks)

  rows = torch.arange(len(test_ds))
  feats_t, desire_t, targets_t, classes_t, _, _ = test_ds.batch(rows, torch.device("cpu"))
  feats = feats_t.numpy()
  desire = desire_t.numpy()
  targets = targets_t.numpy()
  classes = classes_t.numpy()

  turn_mask = (classes == CLASS_HUMAN_TURN_L) | (classes == CLASS_HUMAN_TURN_R)
  op_mask = classes == CLASS_OPENPILOT
  assert turn_mask.any() and op_mask.any(), "Missing turn or OP samples in held-out test set!"

  turn_feats = feats[turn_mask]
  turn_desire = desire[turn_mask]
  turn_targets = targets[turn_mask]
  turn_classes = classes[turn_mask]

  rng = np.random.default_rng(42)
  op_indices = np.where(op_mask)[0]
  shuf_idx = rng.choice(op_indices, size=len(turn_feats), replace=True)
  straight_feats = feats[shuf_idx]
  zero_feats = np.zeros_like(turn_feats)

  sess = ort.InferenceSession(str(args.tuned_onnx), providers=["CPUExecutionProvider"])

  raw_real = run_ort_fast(sess, turn_feats, turn_desire)
  raw_straight = run_ort_fast(sess, straight_feats, turn_desire)
  raw_zero = run_ort_fast(sess, zero_feats, turn_desire)

  lat_real = extract_lat(raw_real, slices["plan"])
  lat_straight = extract_lat(raw_straight, slices["plan"])
  lat_zero = extract_lat(raw_zero, slices["plan"])

  def metrics(pred_lat: np.ndarray) -> dict[str, float]:
    diff = np.abs(pred_lat - turn_targets)
    l_m = turn_classes == CLASS_HUMAN_TURN_L
    r_m = turn_classes == CLASS_HUMAN_TURN_R
    return {
      "n": int(len(pred_lat)),
      "all_turns_y_mae_m": round(float(diff[:, :, 0].mean()), 4),
      "all_turns_y_2s_m": round(float(diff[:, 14, 0].mean()), 4),
      "right_y_mae_m": round(float(diff[r_m, :, 0].mean()), 4) if r_m.any() else 0.0,
      "left_y_mae_m": round(float(diff[l_m, :, 0].mean()), 4) if l_m.any() else 0.0,
      "yaw_mae_rad": round(float(diff[:, :, 1].mean()), 4),
    }

  div_straight = float(np.abs(lat_real[:, :, 0] - lat_straight[:, :, 0]).mean())
  div_straight_2s = float(np.abs(lat_real[:, 14, 0] - lat_straight[:, 14, 0]).mean())
  div_zero = float(np.abs(lat_real[:, :, 0] - lat_zero[:, :, 0]).mean())

  # Single-step ORT latency benchmark (CPU & CUDA if available)
  in_t = {i.name: i.type for i in sess.get_inputs()}
  feed1 = {
    "desire_pulse": turn_desire[:1].astype(np.float16 if in_t["desire_pulse"] == "tensor(float16)" else np.float32),
    "traffic_convention": np.array([[1.0, 0.0]], dtype=np.float16 if in_t["traffic_convention"] == "tensor(float16)" else np.float32),
    "features_buffer": turn_feats[:1].astype(np.float16 if in_t["features_buffer"] == "tensor(float16)" else np.float32),
  }
  for _ in range(20):
    sess.run(None, feed1)
  t0 = time.perf_counter()
  for _ in range(200):
    sess.run(None, feed1)
  cpu_ms = ((time.perf_counter() - t0) / 200.0) * 1000.0

  cuda_ms = None
  if "CUDAExecutionProvider" in ort.get_available_providers():
    csess = ort.InferenceSession(str(args.tuned_onnx), providers=["CUDAExecutionProvider", "CPUExecutionProvider"])
    for _ in range(20):
      csess.run(None, feed1)
    t0 = time.perf_counter()
    for _ in range(200):
      csess.run(None, feed1)
    cuda_ms = ((time.perf_counter() - t0) / 200.0) * 1000.0

  m_real = metrics(lat_real)
  m_straight = metrics(lat_straight)
  m_zero = metrics(lat_zero)

  ablation_passed = (
    m_real["all_turns_y_mae_m"] < m_straight["all_turns_y_mae_m"]
    and m_real["all_turns_y_mae_m"] < m_zero["all_turns_y_mae_m"]
    and div_straight_2s >= 0.25
  )

  out: dict[str, Any] = {
    "onnx_checker": "PASS",
    "n_held_out_turn_frames": int(turn_mask.sum()),
    "conditions": {
      "real_vision_feats": m_real,
      "shuffled_straight_feats": m_straight,
      "zero_vision_feats": m_zero,
    },
    "causal_divergence": {
      "mean_abs_dy_real_vs_straight_m": round(div_straight, 4),
      "mean_abs_dy_2s_real_vs_straight_m": round(div_straight_2s, 4),
      "mean_abs_dy_real_vs_zero_m": round(div_zero, 4),
    },
    "latency_ms_per_step": {
      "cpu_ort": round(cpu_ms, 3),
      "cuda_ort": round(cuda_ms, 3) if cuda_ms is not None else None,
    },
    "ablation_passed": ablation_passed,
  }
  args.out_json.parent.mkdir(parents=True, exist_ok=True)
  args.out_json.write_text(json.dumps(out, indent=2))
  print(json.dumps(out, indent=2))
  return 0 if ablation_passed else 1


if __name__ == "__main__":
  raise SystemExit(main())
