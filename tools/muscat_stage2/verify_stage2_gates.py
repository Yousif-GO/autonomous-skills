#!/usr/bin/env python3
"""Standalone Gate 1 + Gate 2 ONNXRuntime verification on held-out hotspot test routes.

Compares Stock `driving_policy.onnx` vs exported `driving_policy_muscat_v1.onnx` directly
via `onnxruntime` (FP16 inputs/outputs matching on-device execution) using identical
data splits (`hard_hotspot_test_routes`, zero route leakage).
"""
from __future__ import annotations

import argparse
import base64
import json
from pathlib import Path
import pickle
import sys
from typing import Any

import numpy as np
import onnx
import onnxruntime as ort

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
  sys.path.insert(0, str(SCRIPT_DIR))

from muscat_targets import (  # noqa: E402
  CLASS_HUMAN_STRAIGHT,
  CLASS_HUMAN_TURN_L,
  CLASS_HUMAN_TURN_R,
  CLASS_NR_NEGATIVE,
  CLASS_NR_RECOVERY,
  CLASS_OPENPILOT,
  N_LABEL,
  T_IDXS,
)


_MIN_CURV_SPEED = 1.0
_MIN_STABLE_DELAY = 0.3


def curv_from_psis(psi_target: float, psi_rate: float, vego: float, action_t: float) -> float:
  vego = float(np.clip(vego, _MIN_CURV_SPEED, np.inf))
  curv_from_psi = psi_target / (vego * action_t)
  return float(2.0 * curv_from_psi - psi_rate / vego)


def get_curvature_from_plan(yaws: np.ndarray, yaw_rates: np.ndarray, t_idxs: np.ndarray, vego: float, action_t: float) -> float:
  """Pure-NumPy plan-to-curvature extraction matching openpilot drive_helpers.get_curvature_from_plan."""
  if action_t < _MIN_STABLE_DELAY:
    psi_target = (action_t / _MIN_STABLE_DELAY) * float(np.interp(_MIN_STABLE_DELAY, t_idxs, yaws))
  else:
    psi_target = float(np.interp(action_t, t_idxs, yaws))
  psi_rate = float(yaw_rates[0])
  return curv_from_psis(psi_target, psi_rate, vego, action_t)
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


def run_onnx_batched(
    onnx_path: Path,
    feats: np.ndarray,
    desire: np.ndarray,
    batch_limit: int | None = None,
) -> tuple[np.ndarray, dict[str, slice]]:
  meta = {p.key: p.value for p in onnx.load(str(onnx_path), load_external_data=False).metadata_props}
  slices = pickle.loads(base64.b64decode(meta["output_slices"]))
  sess = ort.InferenceSession(str(onnx_path), providers=["CPUExecutionProvider"])
  in_names = {i.name: i.type for i in sess.get_inputs()}
  f_dtype = np.float16 if in_names["features_buffer"] == "tensor(float16)" else np.float32
  d_dtype = np.float16 if in_names["desire_pulse"] == "tensor(float16)" else np.float32
  tc_dtype = np.float16 if in_names["traffic_convention"] == "tensor(float16)" else np.float32
  tc = np.array([[1.0, 0.0]], dtype=tc_dtype)

  n = len(feats) if batch_limit is None else min(len(feats), batch_limit)
  outs = []
  for i in range(n):
    out = sess.run(None, {
      "desire_pulse": desire[i:i + 1].astype(d_dtype),
      "traffic_convention": tc,
      "features_buffer": feats[i:i + 1].astype(f_dtype),
    })[0][0].astype(np.float32)
    outs.append(out)
  return np.stack(outs, axis=0), slices


def extract_plan_mu(raw_out: np.ndarray, plan_slice: slice) -> np.ndarray:
  p_start = int(plan_slice.start or 0)
  p_stop = int(plan_slice.stop)
  plan_len = p_stop - p_start
  stride = 2 * PLAN_N * PLAN_W
  if plan_len == stride:
    return raw_out[:, p_start:p_start + PLAN_N * PLAN_W].reshape(-1, PLAN_N, PLAN_W)
  # MHP layout fallback: pick weighted average of hypotheses
  n_modes = plan_len // (stride + 1)
  raw_mhp = raw_out[:, p_start:p_stop].reshape(-1, n_modes, stride + 1)
  logits = raw_mhp[:, :, -n_modes]
  e = np.exp(logits - logits.max(axis=1, keepdims=True))
  probs = e / e.sum(axis=1, keepdims=True)
  plans = raw_mhp[:, :, :PLAN_N * PLAN_W].reshape(-1, n_modes, PLAN_N, PLAN_W)
  return np.einsum("bm,bmij->bij", probs, plans)


def evaluate_onnx_gate1_gate2(
    onnx_path: Path,
    ds: MuscatPolicyDataset,
    stock_raw_ref: np.ndarray | None = None,
    stock_plan_ref: np.ndarray | None = None,
) -> dict[str, Any]:
  import torch
  rows = torch.arange(len(ds))
  feats_t, desire_t, targets_t, classes_t, neg_dir_t, v_ego_t = ds.batch(rows, torch.device("cpu"))
  feats = feats_t.numpy()
  desire = desire_t.numpy()
  targets = targets_t.numpy()
  classes = classes_t.numpy()
  neg_dir = neg_dir_t.numpy()
  v_ego = v_ego_t.numpy()

  raw_out, slices = run_onnx_batched(onnx_path, feats, desire)
  non_finite = int((~np.isfinite(raw_out)).sum())
  plan = extract_plan_mu(raw_out, slices["plan"])
  pred_lat = np.stack([plan[:, :N_LABEL, Y_IDX], plan[:, :N_LABEL, YAW_IDX], plan[:, :N_LABEL, YAW_RATE_IDX]], axis=-1)

  # Gate 1 bucket metrics
  buckets = {
    "openpilot_anchor": CLASS_OPENPILOT,
    "human_straight": CLASS_HUMAN_STRAIGHT,
    "turns_left": CLASS_HUMAN_TURN_L,
    "turns_right": CLASS_HUMAN_TURN_R,
    "nr_recovery": CLASS_NR_RECOVERY,
  }
  k_curv_idx = int(np.argmin(np.abs(T_IDXS[:N_LABEL] - 0.35)))
  v_eff = np.maximum(v_ego, 1.0)
  gate1: dict[str, Any] = {}
  for name, cid in buckets.items():
    m = classes == cid
    n = int(m.sum())
    if n == 0:
      gate1[name] = {"n": 0}
      continue
    diff = np.abs(pred_lat[m] - targets[m])
    curv_err = np.abs((pred_lat[m, k_curv_idx, 2] - targets[m, k_curv_idx, 2]) / v_eff[m])
    gate1[name] = {
      "n": n,
      "y_mae_m": round(float(diff[:, :, 0].mean()), 4),
      "yaw_mae_rad": round(float(diff[:, :, 1].mean()), 4),
      "yaw_rate_mae": round(float(diff[:, :, 2].mean()), 4),
      "y_1s_m": round(float(diff[:, 10, 0].mean()), 4),
      "y_2s_m": round(float(diff[:, 14, 0].mean()), 4),
      "curv_035s_mae": round(float(curv_err.mean()), 5),
    }

  # NR-RFT negative dive avoidance against stock baseline
  nmask = (classes == CLASS_NR_NEGATIVE) & (np.abs(neg_dir) > 0.5)
  if stock_plan_ref is not None and nmask.any():
    pred_y_mid = pred_lat[nmask, 10:15, 0].mean(axis=1)
    ref_y_mid = stock_plan_ref[nmask, 10:15, Y_IDX].mean(axis=1)
    shift = (pred_y_mid - ref_y_mid) * (-neg_dir[nmask])
    gate1["nr_negative"] = {
      "n": int(nmask.sum()),
      "dive_avoid_pct": round(float(100.0 * np.mean(shift > 0.02)), 1),
      "mean_safe_shift_m": round(float(np.mean(shift)), 4),
    }
  else:
    gate1["nr_negative"] = {"n": int(nmask.sum())}

  # Counterfactual Desire check on turn frames + isolated pre-entry straight approach (|wz0| < 0.04)
  tmask = (classes == CLASS_HUMAN_TURN_L) | (classes == CLASS_HUMAN_TURN_R)
  if tmask.any():
    cf_raw, _ = run_onnx_batched(onnx_path, feats[tmask], np.zeros_like(desire[tmask]))
    cf_plan = extract_plan_mu(cf_raw, slices["plan"])
    signs = np.where(classes[tmask] == CLASS_HUMAN_TURN_R, 1.0, -1.0)
    delta_2s = (plan[tmask, 14, Y_IDX] - cf_plan[:, 14, Y_IDX]) * signs
    pre_sub = np.abs(targets[tmask, 0, 2]) < 0.04
    pre_delta = delta_2s[pre_sub] if pre_sub.any() else delta_2s
    phantom_turn_curv = np.abs(cf_plan[pre_sub, k_curv_idx, YAW_RATE_IDX] / v_eff[tmask][pre_sub]) if pre_sub.any() else np.abs(cf_plan[:, k_curv_idx, YAW_RATE_IDX] / v_eff[tmask])
    gate1["counterfactual_desire"] = {
      "n": int(tmask.sum()),
      "n_pre_entry": int(pre_sub.sum()),
      "pre_entry_desire_pull_2s_m": round(float(np.mean(pre_delta)), 4),
      "mean_desire_pull_2s_m": round(float(np.mean(delta_2s)), 4),
      "no_desire_pre_p95_curv": round(float(np.percentile(phantom_turn_curv, 95)), 5),
    }

  # Gate 2: closed-loop plan->curvature kinematic audit using modeld_v2's exact formula
  split_t = np.asarray(T_IDXS, dtype=np.float64)
  lat_action_t = 0.35
  gate2: dict[str, Any] = {"non_finite_outputs": non_finite}
  for dir_name, cid, expect_sign in (("right_turns", CLASS_HUMAN_TURN_R, 1.0), ("left_turns", CLASS_HUMAN_TURN_L, -1.0)):
    idx = np.where(classes == cid)[0]
    if len(idx) == 0:
      gate2[dir_name] = {"n": 0}
      continue
    ks = []
    gt_ks = []
    lat_accels = []
    for i in idx:
      v = max(float(v_ego[i]), 1.0)
      k_pred = float(get_curvature_from_plan(plan[i, :, YAW_IDX], plan[i, :, YAW_RATE_IDX], split_t, v, lat_action_t))
      k_gt = float(targets[i, k_curv_idx, 2] / v)
      ks.append(k_pred)
      gt_ks.append(k_gt)
      lat_accels.append(abs(k_pred) * v * v)
    ks_arr = np.asarray(ks)
    gt_arr = np.asarray(gt_ks)
    # Only check turn sign accuracy once human turn curvature exceeds 0.015 1/m (corner underway)
    active = (expect_sign * gt_arr) > 0.015
    sign_acc = float(100.0 * np.mean((expect_sign * ks_arr[active]) > 0.0)) if active.any() else 0.0
    dt_chain = 0.2
    jerk_proxy = np.abs(np.diff(ks_arr) * np.maximum(v_ego[idx[1:]], 1.0) ** 2) / dt_chain if len(ks_arr) > 1 else np.array([0.0])
    gate2[dir_name] = {
      "n": len(idx),
      "n_active_corner": int(active.sum()),
      "curv_mae": round(float(np.mean(np.abs(ks_arr - gt_arr))), 5),
      "active_sign_accuracy_pct": round(sign_acc, 1),
      "p95_lat_accel_ms2": round(float(np.percentile(lat_accels, 95)), 3),
      "max_lat_accel_ms2": round(float(np.max(lat_accels)), 3),
      "p95_lat_jerk_ms3": round(float(np.percentile(jerk_proxy, 95)), 3),
    }

  # Straight anchor phantom check (Desire.none, OP straight driving)
  op_idx = np.where(classes == CLASS_OPENPILOT)[0]
  if len(op_idx) > 0:
    op_ks = np.array([
      float(get_curvature_from_plan(plan[i, :, YAW_IDX], plan[i, :, YAW_RATE_IDX], split_t, max(float(v_ego[i]), 1.0), lat_action_t))
      for i in op_idx
    ])
    op_ref_ks = np.array([
      float(get_curvature_from_plan(stock_plan_ref[i, :, YAW_IDX], stock_plan_ref[i, :, YAW_RATE_IDX], split_t, max(float(v_ego[i]), 1.0), lat_action_t))
      for i in op_idx
    ]) if stock_plan_ref is not None else op_ks
    gate2["openpilot_straight_curv"] = {
      "n": len(op_idx),
      "mean_abs_delta_from_stock_curv": round(float(np.mean(np.abs(op_ks - op_ref_ks))), 6),
      "max_abs_delta_from_stock_curv": round(float(np.max(np.abs(op_ks - op_ref_ks))), 6),
    }

  return {"raw_out": raw_out, "plan": plan, "gate1": gate1, "gate2": gate2}


def main() -> int:
  parser = argparse.ArgumentParser(description="Verify Gate 1 & Gate 2 directly via ONNXRuntime on held-out Muscat routes")
  parser.add_argument("--stock-onnx", type=Path, required=True)
  parser.add_argument("--tuned-onnx", type=Path, required=True)
  parser.add_argument("--dataset-dir", type=Path, required=True)
  parser.add_argument("--replay-dir", type=Path, required=True)
  parser.add_argument("--kin-dir", type=Path, required=True)
  parser.add_argument("--splits-json", type=Path, required=True)
  parser.add_argument("--out-json", type=Path, required=True)
  args = parser.parse_args()

  replay_segs = sorted(p.stem.split("_c")[0] for p in args.replay_dir.glob("*.npz"))
  _, _, test_segs = resolve_route_splits(replay_segs, args.splits_json, 0.15, 0.15, 42)
  csv_turns, csv_tks = _load_csv_events(args.dataset_dir)
  test_ds = MuscatPolicyDataset(test_segs, args.replay_dir, args.dataset_dir, args.kin_dir, csv_turns, csv_tks)
  print(f"[Gate Audit] Held-out test segs={len(test_segs)} | summary={test_ds.summary()}", flush=True)

  stock_res = evaluate_onnx_gate1_gate2(args.stock_onnx, test_ds)
  tuned_res = evaluate_onnx_gate1_gate2(
    args.tuned_onnx, test_ds, stock_raw_ref=stock_res["raw_out"], stock_plan_ref=stock_res["plan"],
  )

  s1, t1 = stock_res["gate1"], tuned_res["gate1"]
  s2, t2 = stock_res["gate2"], tuned_res["gate2"]

  checks = {
    "non_finite_zero": t2["non_finite_outputs"] == 0,
    "op_anchor_no_regression_le_2cm": (
      t1["openpilot_anchor"].get("y_mae_m", 999.0) <= s1["openpilot_anchor"].get("y_mae_m", 0.0) + 0.02
    ) if s1["openpilot_anchor"]["n"] > 0 else True,
    "right_turns_beat_stock": (
      t1["turns_right"].get("y_mae_m", 999.0) < s1["turns_right"].get("y_mae_m", 0.0)
    ) if s1["turns_right"]["n"] > 0 else False,
    "left_turns_beat_stock": (
      t1["turns_left"].get("y_mae_m", 999.0) < s1["turns_left"].get("y_mae_m", 0.0)
    ) if s1["turns_left"]["n"] > 0 else False,
    "nr_recovery_beats_stock": (
      t1["nr_recovery"].get("y_mae_m", 999.0) < s1["nr_recovery"].get("y_mae_m", 0.0)
    ) if s1["nr_recovery"]["n"] > 0 else False,
    "nr_dive_avoidance_gt_50pct": t1["nr_negative"].get("dive_avoid_pct", 0.0) > 50.0,
    "counterfactual_desire_positive": t1.get("counterfactual_desire", {}).get("pre_entry_desire_pull_2s_m", 0.0) > 0.12,
    "gate2_lat_accel_bounded": (
      t2.get("right_turns", {}).get("p95_lat_accel_ms2", 0.0) <= 3.6
      and t2.get("left_turns", {}).get("p95_lat_accel_ms2", 0.0) <= 3.6
      and t2.get("right_turns", {}).get("active_sign_accuracy_pct", 0.0) >= 75.0
      and t2.get("left_turns", {}).get("active_sign_accuracy_pct", 0.0) >= 75.0
    ),
  }
  all_passed = all(checks.values())

  report = {
    "test_segs": test_segs,
    "test_summary": test_ds.summary(),
    "stock": {"gate1": s1, "gate2": s2},
    "tuned": {"gate1": t1, "gate2": t2},
    "checks": checks,
    "all_passed": all_passed,
  }
  args.out_json.parent.mkdir(parents=True, exist_ok=True)
  args.out_json.write_text(json.dumps(report, indent=2))
  print("[Gate Audit] CHECKS:", json.dumps(checks, indent=2))
  print(f"[Gate Audit] OVERALL PASS = {all_passed} -> saved {args.out_json}")
  return 0 if all_passed else 1


if __name__ == "__main__":
  raise SystemExit(main())
