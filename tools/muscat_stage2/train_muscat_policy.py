#!/usr/bin/env python3
"""Stage 2 Muscat Trainer — Vision-Embedding Policy Fine-Tuning (Desire + SpanVLA NR-RFT).

Trains openpilot's split `driving_policy.onnx` over frozen 512-D `driving_vision.onnx`
embeddings (`features_buffer`: 25 chain frames = 5.0 s @ 5 Hz) + `desire_pulse` (25, 8).

Includes:
  1. All 6 dataset cleaning & stitching fixes in `muscat_targets.py` (no OP poison turns,
     no sign mismatches, 65-125 deg 90-turn bounds, v >= 0.4 m/s apexes, adjacent
     60s boundary stitching for targets AND previous hidden-state history).
  2. Dynamic `output_slices` inspection from `driving_policy.onnx` metadata (single-mode
     and MHP safe).
  3. Training-time Desire lead-time jitter [0.8 s .. 2.6 s] for blink timing robustness.
  4. Route-stratified Train / Val / Held-Out Hotspot Test evaluation with zero route leakage
     plus counterfactual Desire.none sensitivity check and NR-RFT dive avoidance audit.
"""
from __future__ import annotations

import argparse
import base64
import csv
import json
from pathlib import Path
import pickle
import sys
from typing import Any

import numpy as np
import torch

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
  sys.path.insert(0, str(SCRIPT_DIR))

from muscat_targets import (  # noqa: E402
  CLASS_FAST_HUMAN,
  CLASS_HUMAN_STRAIGHT,
  CLASS_HUMAN_TURN_L,
  CLASS_HUMAN_TURN_R,
  CLASS_NR_NEGATIVE,
  CLASS_NR_RECOVERY,
  CLASS_OPENPILOT,
  CLASS_SKIP,
  DESIRE_LEN,
  N_LABEL,
  T_IDXS,
  SegmentTimeline,
  build_desire_and_labels_for_frames,
  extend_boundary_events,
  load_timeline_npz,
  read_segment_timeline,
  stitch_adjacent_timelines,
)

HISTORY = 25
FEATURES = 512
PLAN_N, PLAN_W = 33, 15
Y_IDX, YAW_IDX, YAW_RATE_IDX = 1, 11, 14

# Loss & selection hyperparameters
ANCHOR_BASE = 1.0
ANCHOR_OP_EXTRA = 3.5
TURN_LOSS_WEIGHT = 3.2
PRE_ENTRY_TURN_MULT = 1.5
RECOVERY_LOSS_WEIGHT = 3.5
NR_MARGIN_WEIGHT = 1.2
NR_MARGIN_Y_M = 0.40       # push predicted 1-2s lateral y away from bad pre-override dive
DESIRE_CONTRAST_WEIGHT = 0.8
DESIRE_CONTRAST_Y_M = 0.25  # enforce causal Desire.turn* pull vs Desire.none on pre-entry straight frames
OP_VAL_PENALTY = 15.0      # strictly penalize any degradation on clean OP straight driving


def select_device(force_cpu: bool = False) -> torch.device:
  if not force_cpu and torch.cuda.is_available():
    try:
      _ = torch.zeros(1, device="cuda") + 1.0
      return torch.device("cuda")
    except Exception as e:
      print(f"[Warn] CUDA check failed ({e}); falling back to CPU")
  if not force_cpu and hasattr(torch.backends, "mps") and torch.backends.mps.is_available():
    return torch.device("mps")
  return torch.device("cpu")


def get_policy_output_layout(model_dir: Path) -> dict[str, Any]:
  import onnx
  m = onnx.load(str(model_dir / "driving_policy.onnx"), load_external_data=False)
  meta = {p.key: p.value for p in m.metadata_props}
  slices = pickle.loads(base64.b64decode(meta["output_slices"]))
  plan_sl = slices["plan"]
  plan_start = int(plan_sl.start or 0)
  plan_stop = int(plan_sl.stop)
  plan_len = plan_stop - plan_start
  # Single mode: 2 * 33 * 15 = 990; 5-mode MHP: 5 * (2 * 33 * 15 + 1) = 4955
  mode_stride = 2 * PLAN_N * PLAN_W
  if plan_len == mode_stride:
    n_modes = 1
  elif plan_len % (mode_stride + 1) == 0:
    n_modes = plan_len // (mode_stride + 1)
  else:
    raise ValueError(f"Unsupported plan slice length {plan_len}: {plan_sl}")
  return {
    "plan_start": plan_start,
    "plan_stop": plan_stop,
    "n_modes": n_modes,
    "mode_stride": mode_stride,
    "desire_state": slices.get("desire_state"),
  }


def load_policy_torch(model_dir: Path, finetune_repo: Path) -> torch.nn.Module:
  if str(finetune_repo) not in sys.path:
    sys.path.insert(0, str(finetune_repo))
  import onnx
  import stock_to_torch  # noqa: F401 (registers custom ONNX converters)
  from onnx2torch import convert

  tm = convert(onnx.load(str(model_dir / "driving_policy.onnx")))
  for name, buf in list(tm.initializers.named_buffers()):
    if buf.is_floating_point():
      del tm.initializers._buffers[name]
      tm.initializers.register_parameter(name, torch.nn.Parameter(buf.float()))
  return tm.float()


def forward_policy(model: torch.nn.Module, feats: torch.Tensor, desire: torch.Tensor) -> torch.Tensor:
  """Run converted driving_policy over batched (B, 25, 512) features & (B, 25, 8) desire pulses."""
  def one(d: torch.Tensor, tc: torch.Tensor, f: torch.Tensor) -> torch.Tensor:
    out = model(d[None], tc[None], f[None])
    return (out[0] if isinstance(out, (list, tuple)) else out)[0]

  bsz = feats.shape[0]
  traffic = torch.tensor([[1.0, 0.0]], device=feats.device, dtype=feats.dtype).expand(bsz, 2)
  return torch.func.vmap(one)(desire, traffic, feats)


def extract_lateral_plan(out: torch.Tensor, layout: dict[str, Any] | None = None) -> torch.Tensor:
  """Extract `(B, N_LABEL, 3)` `[y, yaw, yaw_rate]` from single-mode or MHP policy output."""
  p_start = layout["plan_start"] if layout else 0
  n_modes = layout["n_modes"] if layout else 1
  if n_modes == 1:
    plan = out[:, p_start:p_start + PLAN_N * PLAN_W].reshape(-1, PLAN_N, PLAN_W)[:, :N_LABEL]
    return torch.stack([plan[..., Y_IDX], plan[..., YAW_IDX], plan[..., YAW_RATE_IDX]], dim=-1)
  mode_w_stride = layout["mode_stride"] + 1
  raw_mhp = out[:, p_start:layout["plan_stop"]].reshape(-1, n_modes, mode_w_stride)
  logits = raw_mhp[:, :, -n_modes:]
  # Use expected mixture-of-modes weighted by predicted mode probability (sum over M hypotheses)
  probs = torch.softmax(logits[:, :, 0], dim=1)
  plans = raw_mhp[:, :, :PLAN_N * PLAN_W].reshape(-1, n_modes, PLAN_N, PLAN_W)[:, :, :N_LABEL]
  exp_plan = (plans * probs[:, :, None, None]).sum(dim=1)
  return torch.stack([exp_plan[..., Y_IDX], exp_plan[..., YAW_IDX], exp_plan[..., YAW_RATE_IDX]], dim=-1)


def _load_csv_events(dataset_dir: Path) -> tuple[dict[str, list[dict[str, Any]]], dict[str, list[dict[str, Any]]]]:
  turns_by_seg: dict[str, list[dict[str, Any]]] = {}
  tks_by_seg: dict[str, list[dict[str, Any]]] = {}
  t_path = dataset_dir / "turns.csv"
  if t_path.exists():
    with open(t_path, newline="", encoding="utf-8") as f:
      for row in csv.DictReader(f):
        turns_by_seg.setdefault(row["seg_name"], []).append({
          "t_start": float(row["t_start"]),
          "t_end": float(row["t_end"]),
          "direction": row["direction"],
          "is_90deg": row.get("is_90deg", "True"),
          "delta_yaw_deg": float(row["delta_yaw_deg"]),
          "lat_active_ratio": float(row.get("lat_active_ratio", 0.0)),
        })
  tk_path = dataset_dir / "takeovers.csv"
  if tk_path.exists():
    with open(tk_path, newline="", encoding="utf-8") as f:
      for row in csv.DictReader(f):
        tks_by_seg.setdefault(row["seg_name"], []).append({
          "t_override": float(row["t_override"]),
          "t_neg_start": float(row["t_neg_start"]),
          "t_neg_end": float(row["t_neg_end"]),
          "t_rec_start": float(row["t_rec_start"]),
          "t_rec_end": float(row["t_rec_end"]),
          "torque_nm": float(row.get("torque_nm", 0.0)),
        })
  return turns_by_seg, tks_by_seg


def _parse_seg_name(stem: str) -> tuple[str, int] | None:
  parts = stem.split("--")
  if len(parts) < 3:
    return None
  try:
    return f"{parts[0]}--{parts[1]}", int(parts[2])
  except ValueError:
    return None


class MuscatPolicyDataset:
  def __init__(
      self,
      seg_names: list[str],
      replay_dir: Path,
      dataset_dir: Path,
      kin_dir: Path | None = None,
      csv_turns: dict[str, list[dict[str, Any]]] | None = None,
      csv_tks: dict[str, list[dict[str, Any]]] | None = None,
  ) -> None:
    self.seg_names = list(seg_names)
    self.replay_dir = replay_dir
    self.dataset_dir = dataset_dir
    self.kin_dir = kin_dir
    self.csv_turns = csv_turns or {}
    self.csv_tks = csv_tks or {}

    hidden_chunks: list[np.ndarray] = []
    index_list: list[int] = []
    class_list: list[np.ndarray] = []
    target_list: list[np.ndarray] = []
    desire_list: list[np.ndarray] = []
    neg_dir_list: list[np.ndarray] = []
    v_ego_list: list[np.ndarray] = []
    self._seg_specs: list[dict[str, Any]] = []

    seg_root = dataset_dir / "segments"
    # Preload available timelines cleanly for fast boundary stitching
    tl_cache: dict[str, SegmentTimeline] = {}
    replay_cache: dict[str, tuple[np.ndarray, np.ndarray]] = {}

    def get_tl(sn: str) -> SegmentTimeline | None:
      if sn in tl_cache:
        return tl_cache[sn]
      if kin_dir is not None and (kin_dir / f"{sn}.npz").exists():
        tl_cache[sn] = load_timeline_npz(kin_dir / f"{sn}.npz")
        return tl_cache[sn]
      rlog = seg_root / sn / "rlog.zst"
      if rlog.exists():
        tl_cache[sn] = read_segment_timeline(rlog)
        return tl_cache[sn]
      return None

    def get_meta(sn: str) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
      mp = seg_root / sn / "metadata.json"
      if mp.exists():
        m = json.loads(mp.read_text())
        turns = m.get("turns") or self.csv_turns.get(sn, [])
        tks = m.get("takeovers") or self.csv_tks.get(sn, [])
        return turns, tks
      return self.csv_turns.get(sn, []), self.csv_tks.get(sn, [])

    def get_replay(sn: str) -> tuple[np.ndarray, np.ndarray] | None:
      if sn in replay_cache:
        return replay_cache[sn]
      rp = replay_dir / f"{sn}.npz"
      if not rp.exists():
        return None
      r = np.load(rp)
      replay_cache[sn] = (r["hidden"].astype(np.float16), r["t_eof"].astype(np.int64))
      return replay_cache[sn]

    base = 0
    row_offset = 0
    for sn in self.seg_names:
      rep = get_replay(sn)
      tl_curr = get_tl(sn)
      if rep is None or tl_curr is None or len(tl_curr.t_mono_ns) < 20 or len(rep[1]) == 0:
        continue
      hidden, t_eof = rep
      parsed = _parse_seg_name(sn)
      tl_prev = tl_next = None
      prev_turns = next_turns = next_tks = None
      prev_rep = None
      if parsed is not None:
        rt, sidx = parsed
        if sidx > 0:
          prev_name = f"{rt}--{sidx - 1}"
          tl_prev = get_tl(prev_name)
          prev_turns, _ = get_meta(prev_name)
          prev_rep = get_replay(prev_name)
        next_name = f"{rt}--{sidx + 1}"
        tl_next = get_tl(next_name)
        next_turns, next_tks = get_meta(next_name)

      tl_stitched, prev_gap_s, next_gap_s = stitch_adjacent_timelines(tl_curr, tl_prev=tl_prev, tl_next=tl_next)
      turns, tks = get_meta(sn)
      turns_ext, tks_ext = extend_boundary_events(
        turns, tks, float(tl_curr.t[-1]),
        tl_prev=tl_prev, tl_next=tl_next,
        prev_turns=prev_turns, next_turns=next_turns, next_takeovers=next_tks,
        prev_gap_s=prev_gap_s, next_gap_s=next_gap_s,
      )

      frame_t_rel = (t_eof.astype(np.float64) - float(tl_curr.t_mono_ns[0])) * 1e-9
      classes, targets, desire_seq, neg_dir = build_desire_and_labels_for_frames(
        tl_stitched, frame_t_rel, turns_ext, tks_ext, history=HISTORY,
      )

      # Seed prefix hidden states from previous contiguous segment tail if available!
      if prev_rep is not None and prev_gap_s is not None and len(prev_rep[0]) >= (HISTORY - 1):
        prefix_h = prev_rep[0][-(HISTORY - 1):]
      else:
        prefix_h = np.zeros((HISTORY - 1, FEATURES), dtype=np.float16)
      padded_h = np.concatenate([prefix_h, hidden], axis=0)
      hidden_chunks.append(padded_h)

      k_len = len(t_eof)
      index_list.extend(range(base, base + k_len))
      class_list.append(classes)
      target_list.append(targets)
      desire_list.append(desire_seq)
      neg_dir_list.append(neg_dir)
      v_frame = np.interp(np.clip(frame_t_rel, tl_stitched.t[0], tl_stitched.t[-1]), tl_stitched.t, tl_stitched.v_ego)
      v_ego_list.append(v_frame.astype(np.float32))

      self._seg_specs.append({
        "row_start": row_offset,
        "row_end": row_offset + k_len,
        "tl": tl_stitched,
        "frame_t_rel": frame_t_rel,
        "turns": turns_ext,
        "tks": tks_ext,
        "base_targets": targets,
      })
      base += len(padded_h)
      row_offset += k_len

    # Clear temporary raw replay references once concatenated
    replay_cache.clear()
    if hidden_chunks:
      self.hidden = torch.from_numpy(np.concatenate(hidden_chunks, axis=0).astype(np.float32))
      self.index = torch.tensor(index_list, dtype=torch.long)
      self.classes = torch.from_numpy(np.concatenate(class_list, axis=0))
      self.targets = torch.from_numpy(np.concatenate(target_list, axis=0))
      self.desire = torch.from_numpy(np.concatenate(desire_list, axis=0))
      self.neg_dir = torch.from_numpy(np.concatenate(neg_dir_list, axis=0))
      self.v_ego = torch.from_numpy(np.concatenate(v_ego_list, axis=0))
    else:
      self.hidden = torch.zeros((0, FEATURES), dtype=torch.float32)
      self.index = torch.zeros(0, dtype=torch.long)
      self.classes = torch.zeros(0, dtype=torch.long)
      self.targets = torch.zeros((0, N_LABEL, 3), dtype=torch.float32)
      self.desire = torch.zeros((0, HISTORY, DESIRE_LEN), dtype=torch.float32)
      self.neg_dir = torch.zeros(0, dtype=torch.float32)
      self.v_ego = torch.zeros(0, dtype=torch.float32)

    self.supervised_mask = (
      (self.classes == CLASS_HUMAN_STRAIGHT) |
      (self.classes == CLASS_HUMAN_TURN_L) |
      (self.classes == CLASS_HUMAN_TURN_R) |
      (self.classes == CLASS_NR_RECOVERY)
    )

  def jitter_desire_timings(self, rng: np.random.Generator, min_lead_s: float = 0.8, max_lead_s: float = 2.6) -> None:
    """Jitter turn Desire pulse timing inside 25-frame history buffer during training epochs."""
    for spec in self._seg_specs:
      turns = spec["turns"]
      if not turns:
        continue
      leads = rng.uniform(min_lead_s, max_lead_s, size=len(turns)).tolist()
      c, tg, d, nd = build_desire_and_labels_for_frames(
        spec["tl"], spec["frame_t_rel"], turns, spec["tks"], history=HISTORY, desire_lead_overrides=leads,
      )
      rs, re = spec["row_start"], spec["row_end"]
      self.classes[rs:re] = torch.from_numpy(c)
      self.targets[rs:re] = torch.from_numpy(tg)
      self.desire[rs:re] = torch.from_numpy(d)
      self.neg_dir[rs:re] = torch.from_numpy(nd)

  def __len__(self) -> int:
    return len(self.index)

  def summary(self) -> dict[str, int]:
    return {
      "total": len(self),
      "openpilot_anchor": int((self.classes == CLASS_OPENPILOT).sum()),
      "human_straight": int((self.classes == CLASS_HUMAN_STRAIGHT).sum()),
      "turn_left": int((self.classes == CLASS_HUMAN_TURN_L).sum()),
      "turn_right": int((self.classes == CLASS_HUMAN_TURN_R).sum()),
      "nr_recovery": int((self.classes == CLASS_NR_RECOVERY).sum()),
      "nr_negative": int((self.classes == CLASS_NR_NEGATIVE).sum()),
      "fast_human": int((self.classes == CLASS_FAST_HUMAN).sum()),
    }

  def batch(self, rows: torch.Tensor, device: torch.device, zero_desire: bool = False):
    starts = self.index[rows]
    feats = self.hidden[starts[:, None] + torch.arange(HISTORY)[None]]
    desire = torch.zeros_like(self.desire[rows]) if zero_desire else self.desire[rows]
    return (
      feats.to(device),
      desire.to(device),
      self.targets[rows].to(device),
      self.classes[rows].to(device),
      self.neg_dir[rows].to(device),
      self.v_ego[rows].to(device),
    )


def evaluate_policy(
    model: torch.nn.Module,
    data: MuscatPolicyDataset,
    device: torch.device,
    layout: dict[str, Any],
    ref_model: torch.nn.Module | None = None,
    batch_size: int = 256,
) -> dict[str, Any]:
  """Gate 1 offline evaluation across maneuver buckets + NR dive avoidance + counterfactual Desire."""
  model.eval()
  buckets = {
    "openpilot_anchor": (CLASS_OPENPILOT,),
    "human_straight": (CLASS_HUMAN_STRAIGHT,),
    "turns_left": (CLASS_HUMAN_TURN_L,),
    "turns_right": (CLASS_HUMAN_TURN_R,),
    "nr_recovery": (CLASS_NR_RECOVERY,),
  }
  err_sum = {k: torch.zeros(3) for k in buckets}
  y1s_sum = {k: 0.0 for k in buckets}
  y2s_sum = {k: 0.0 for k in buckets}
  curv_sum = {k: 0.0 for k in buckets}
  counts = {k: 0 for k in buckets}

  neg_n = 0
  neg_avoid_hits = 0
  neg_shift_sum = 0.0
  cf_turn_n = 0
  cf_desire_delta_y1s_sum = 0.0
  cf_pre_n = 0
  cf_pre_delta_sum = 0.0

  # Index 4 corresponds to t = 0.156s, index 6 to t = 0.352s (typical lat_action_t ~0.35s)
  k_curv_idx = int(np.argmin(np.abs(T_IDXS[:N_LABEL] - 0.35)))

  with torch.no_grad():
    for start in range(0, len(data), batch_size):
      rows = torch.arange(start, min(start + batch_size, len(data)))
      feats, desire, targets, classes, neg_dir, v_ego = data.batch(rows, device)
      pred = extract_lateral_plan(forward_policy(model, feats, desire), layout)
      diff = (pred - targets).abs()
      v_eff = v_ego.clamp(min=1.0)
      curv_err = ((pred[:, k_curv_idx, 2] - targets[:, k_curv_idx, 2]) / v_eff).abs()

      for bname, cids in buckets.items():
        mask = torch.zeros_like(classes, dtype=torch.bool)
        for cid in cids:
          mask |= (classes == cid)
        if mask.any():
          err_sum[bname] += diff[mask].mean(dim=1).sum(dim=0).cpu()
          y1s_sum[bname] += float(diff[mask, 10, 0].sum().cpu())  # T_IDXS[10] = 0.98 s
          y2s_sum[bname] += float(diff[mask, 14, 0].sum().cpu())  # T_IDXS[14] = 1.91 s
          curv_sum[bname] += float(curv_err[mask].sum().cpu())
          counts[bname] += int(mask.sum())

      # NR-RFT negative dive avoidance check vs stock reference
      if ref_model is not None:
        nmask = (classes == CLASS_NR_NEGATIVE) & (neg_dir.abs() > 0.5)
        if nmask.any():
          ref_p = extract_lateral_plan(forward_policy(ref_model, feats[nmask], desire[nmask]), layout)
          shift = (pred[nmask, 10:15, 0].mean(dim=1) - ref_p[:, 10:15, 0].mean(dim=1)) * (-neg_dir[nmask])
          neg_n += int(nmask.sum())
          neg_avoid_hits += int((shift > 0.02).sum().cpu())
          neg_shift_sum += float(shift.sum().cpu())

      # Counterfactual Desire controllability: isolate pre-entry straight approach (|wz0|<0.04) vs all turn frames
      tmask = (classes == CLASS_HUMAN_TURN_L) | (classes == CLASS_HUMAN_TURN_R)
      if tmask.any():
        signs = torch.where(classes[tmask] == CLASS_HUMAN_TURN_R, 1.0, -1.0)
        z_pred = extract_lateral_plan(forward_policy(model, feats[tmask], torch.zeros_like(desire[tmask])), layout)
        delta_signed = (pred[tmask, 14, 0] - z_pred[:, 14, 0]) * signs
        cf_turn_n += int(tmask.sum())
        cf_desire_delta_y1s_sum += float(delta_signed.sum().cpu())
        pre_sub = targets[tmask, 0, 2].abs() < 0.04
        if pre_sub.any():
          cf_pre_n += int(pre_sub.sum())
          cf_pre_delta_sum += float(delta_signed[pre_sub].sum().cpu())

  report: dict[str, Any] = {}
  for bname in buckets:
    n = max(counts[bname], 1)
    v = (err_sum[bname] / n).numpy()
    report[bname] = {
      "n": counts[bname],
      "y_mae_m": round(float(v[0]), 4),
      "yaw_mae_rad": round(float(v[1]), 4),
      "yaw_rate_mae": round(float(v[2]), 4),
      "y_1s_m": round(y1s_sum[bname] / n, 4),
      "y_2s_m": round(y2s_sum[bname] / n, 4),
      "curv_035s_mae": round(curv_sum[bname] / n, 5),
    }
  report["nr_negative_audit"] = {
    "n": neg_n,
    "dive_avoid_pct": round(100.0 * neg_avoid_hits / max(neg_n, 1), 1),
    "mean_safe_shift_m": round(neg_shift_sum / max(neg_n, 1), 4),
  }
  report["counterfactual_desire"] = {
    "n_turn_frames": cf_turn_n,
    "mean_desire_pull_2s_m": round(cf_desire_delta_y1s_sum / max(cf_turn_n, 1), 4),
    "n_pre_entry": cf_pre_n,
    "pre_entry_desire_pull_2s_m": round(cf_pre_delta_sum / max(cf_pre_n, 1), 4),
  }
  return report


def compute_loss(
    model: torch.nn.Module,
    feats: torch.Tensor,
    desire: torch.Tensor,
    out: torch.Tensor,
    ref: torch.Tensor,
    targets: torch.Tensor,
    classes: torch.Tensor,
    neg_dir: torch.Tensor,
    scale: torch.Tensor,
    layout: dict[str, Any],
) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor, torch.Tensor]:
  """Composite Desire + Causal Contrast + NR-RFT + Strong OP Anchor loss."""
  pred_lat = extract_lateral_plan(out, layout)
  ref_lat = extract_lateral_plan(ref, layout)

  turn_mask = (classes == CLASS_HUMAN_TURN_L) | (classes == CLASS_HUMAN_TURN_R)
  pre_entry_mask = turn_mask & (targets[:, 0, 2].abs() < 0.04)

  fit_w = torch.zeros_like(classes, dtype=torch.float32)
  fit_w = torch.where(classes == CLASS_HUMAN_STRAIGHT, torch.full_like(fit_w, 1.0), fit_w)
  fit_w = torch.where(turn_mask, torch.full_like(fit_w, TURN_LOSS_WEIGHT), fit_w)
  fit_w = torch.where(pre_entry_mask, torch.full_like(fit_w, TURN_LOSS_WEIGHT * PRE_ENTRY_TURN_MULT), fit_w)
  fit_w = torch.where(classes == CLASS_NR_RECOVERY, torch.full_like(fit_w, RECOVERY_LOSS_WEIGHT), fit_w)

  sup_mask = fit_w > 0
  if sup_mask.any():
    per_sample_err = ((pred_lat[sup_mask] - targets[sup_mask]).abs() / scale).mean(dim=(1, 2))
    fit_loss = (per_sample_err * fit_w[sup_mask]).sum() / fit_w[sup_mask].sum()
  else:
    fit_loss = torch.zeros((), device=out.device)

  # Counterfactual Desire causality on pre-entry frames (|wz0| < 0.04): Desire=ON pulls into corner vs Desire=0
  if pre_entry_mask.any():
    signs = torch.where(classes[pre_entry_mask] == CLASS_HUMAN_TURN_R, 1.0, -1.0)
    z_out = forward_policy(model, feats[pre_entry_mask], torch.zeros_like(desire[pre_entry_mask]))
    z_lat = extract_lateral_plan(z_out, layout)
    pull_2s = (pred_lat[pre_entry_mask, 14, 0] - z_lat[:, 14, 0]) * signs
    # Push Desire=ON vs Desire=0 separation AND keep Desire=0 closer to stock non-turning lane keep
    ref_z_y2 = ref_lat[pre_entry_mask, 14, 0]
    desire_loss = (
      torch.relu(DESIRE_CONTRAST_Y_M - pull_2s).mean()
      + 0.35 * (z_lat[:, 14, 0] - ref_z_y2 * 0.5).abs().mean()
    ) * DESIRE_CONTRAST_WEIGHT
  else:
    desire_loss = torch.zeros((), device=out.device)

  # SpanVLA NR-RFT pre-override curb-dive avoidance margin
  neg_mask = (classes == CLASS_NR_NEGATIVE) & (neg_dir.abs() > 0.5)
  if neg_mask.any():
    pred_y_mid = pred_lat[neg_mask, 10:15, 0].mean(dim=1)
    ref_y_mid = ref_lat[neg_mask, 10:15, 0].mean(dim=1)
    signed_shift = (pred_y_mid - ref_y_mid) * (-neg_dir[neg_mask])
    nr_loss = torch.relu(NR_MARGIN_Y_M - signed_shift).mean() * NR_MARGIN_WEIGHT
  else:
    nr_loss = torch.zeros((), device=out.device)

  # Keep Desire output + non-plan heads + stock straight driving tightly anchored
  anchor_w = torch.where(classes == CLASS_NR_NEGATIVE, torch.zeros_like(fit_w), torch.full_like(fit_w, ANCHOR_BASE))
  anchor_w = torch.where((classes == CLASS_OPENPILOT) | (classes == CLASS_FAST_HUMAN),
                         torch.full_like(fit_w, ANCHOR_BASE + ANCHOR_OP_EXTRA), anchor_w)
  anchor_loss = ((out - ref).abs().mean(dim=1) * anchor_w).mean()
  return fit_loss, desire_loss, nr_loss, anchor_loss


def resolve_route_splits(
    replay_segs: list[str],
    splits_json: Path | None,
    val_share: float,
    test_share: float,
    seed: int,
) -> tuple[list[str], list[str], list[str]]:
  by_route: dict[str, list[str]] = {}
  for sn in replay_segs:
    parsed = _parse_seg_name(sn)
    if parsed is not None:
      by_route.setdefault(parsed[0], []).append(sn)
  routes = sorted(by_route.keys())
  val_routes: set[str] = set()
  test_routes: set[str] = set()

  if splits_json is not None and splits_json.exists():
    sp = json.loads(splits_json.read_text())
    val_routes = set(sp.get("val_routes", [])) & set(routes)
    test_routes = set(sp.get("hard_hotspot_test_routes", [])) & set(routes)

  # Fill any unassigned val/test capacity deterministically from remaining routes
  rng = np.random.default_rng(seed)
  remaining = [r for r in routes if r not in val_routes and r not in test_routes]
  rng.shuffle(remaining)
  target_test = max(1, int(round(len(routes) * test_share))) if len(routes) >= 4 else 0
  target_val = max(1, int(round(len(routes) * val_share))) if len(routes) >= 2 else 0
  while len(test_routes) < target_test and remaining:
    test_routes.add(remaining.pop(0))
  while len(val_routes) < target_val and remaining:
    val_routes.add(remaining.pop(0))
  train_routes = [r for r in routes if r not in val_routes and r not in test_routes]

  train_segs = [sn for r in train_routes for sn in sorted(by_route[r])]
  val_segs = [sn for r in sorted(val_routes) for sn in sorted(by_route[r])]
  test_segs = [sn for r in sorted(test_routes) for sn in sorted(by_route[r])]
  return train_segs, val_segs, test_segs


def main() -> int:
  parser = argparse.ArgumentParser(description="Stage 2 Muscat Vision-Embedding Policy Trainer")
  parser.add_argument("--model-dir", type=Path, required=True)
  parser.add_argument("--dataset-dir", type=Path, required=True)
  parser.add_argument("--replay-dir", type=Path, required=True)
  parser.add_argument("--kin-dir", type=Path, default=None)
  parser.add_argument("--splits-json", type=Path, default=None)
  parser.add_argument("--finetune-repo", type=Path, required=True)
  parser.add_argument("--out-dir", type=Path, required=True)
  parser.add_argument("--val-share", type=float, default=0.15)
  parser.add_argument("--test-share", type=float, default=0.15)
  parser.add_argument("--epochs", type=int, default=16)
  parser.add_argument("--batch-size", type=int, default=256)
  parser.add_argument("--lr", type=float, default=1e-4)
  parser.add_argument("--seed", type=int, default=42)
  parser.add_argument("--cpu", action="store_true")
  args = parser.parse_args()

  args.out_dir.mkdir(parents=True, exist_ok=True)
  torch.manual_seed(args.seed)
  rng = np.random.default_rng(args.seed)
  device = select_device(force_cpu=args.cpu)
  layout = get_policy_output_layout(args.model_dir)
  print(f"[Stage 2] Device={device} | Policy layout={layout}", flush=True)

  replay_segs = sorted(p.stem.split("_c")[0] for p in args.replay_dir.glob("*.npz"))
  if not replay_segs:
    raise SystemExit(f"No replay .npz files found in {args.replay_dir}")

  train_segs, val_segs, test_segs = resolve_route_splits(
    replay_segs, args.splits_json, args.val_share, args.test_share, args.seed,
  )
  csv_turns, csv_tks = _load_csv_events(args.dataset_dir)
  kin_dir = args.kin_dir or (args.replay_dir.parent / "kinematics")

  train_ds = MuscatPolicyDataset(train_segs, args.replay_dir, args.dataset_dir, kin_dir, csv_turns, csv_tks)
  val_ds = MuscatPolicyDataset(val_segs, args.replay_dir, args.dataset_dir, kin_dir, csv_turns, csv_tks) if val_segs else train_ds
  test_ds = MuscatPolicyDataset(test_segs, args.replay_dir, args.dataset_dir, kin_dir, csv_turns, csv_tks) if test_segs else val_ds

  print(f"[Stage 2] Splits: train={len(train_segs)} segs, val={len(val_segs)} segs, held_out_test={len(test_segs)} segs")
  print("[Stage 2] Train samples:", json.dumps(train_ds.summary()))
  print("[Stage 2] Val samples:  ", json.dumps(val_ds.summary()))
  print("[Stage 2] Test samples: ", json.dumps(test_ds.summary()), flush=True)

  if not train_ds.supervised_mask.any():
    raise SystemExit("No supervised human/turn/recovery samples found in train split!")

  scale = train_ds.targets[train_ds.supervised_mask].abs().mean(dim=(0, 1)).clamp(min=1e-3)
  print("[Stage 2] Target scale [y_m, yaw_rad, yaw_rate]:", np.round(scale.numpy(), 4), flush=True)

  original = load_policy_torch(args.model_dir, args.finetune_repo).to(device).eval().requires_grad_(False)
  model = load_policy_torch(args.model_dir, args.finetune_repo).to(device)

  base_val = evaluate_policy(original, val_ds, device, layout, ref_model=original, batch_size=args.batch_size)
  base_test = evaluate_policy(original, test_ds, device, layout, ref_model=original, batch_size=args.batch_size)
  print("[Stage 2] Baseline (stock) val:", json.dumps(base_val))
  print("[Stage 2] Baseline (stock) held-out test:", json.dumps(base_test), flush=True)
  base_op_err = base_val["openpilot_anchor"]["y_mae_m"]

  opt = torch.optim.AdamW(model.parameters(), lr=args.lr, weight_decay=0.0)
  sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, T_max=max(args.epochs, 1), eta_min=args.lr * 0.1)
  sc = scale.to(device)
  best_score: float | None = None
  best_epoch = -1
  history_log: list[dict[str, Any]] = []

  for epoch in range(args.epochs):
    # Randomize Desire pulse lead time each training epoch to prevent timing overfitting
    if epoch > 0:
      train_ds.jitter_desire_timings(rng, min_lead_s=0.8, max_lead_s=2.6)
    model.train()
    perm = torch.randperm(len(train_ds))
    tot_fit = tot_nr = tot_anc = 0.0
    for start in range(0, len(train_ds), args.batch_size):
      rows = perm[start:start + args.batch_size]
      feats, desire, targets, classes, neg_dir, _ = train_ds.batch(rows, device)
      out = forward_policy(model, feats, desire)
      with torch.no_grad():
        ref = forward_policy(original, feats, desire)
      fit_loss, des_loss, nr_loss, anc_loss = compute_loss(model, feats, desire, out, ref, targets, classes, neg_dir, sc, layout)
      loss = fit_loss + des_loss + nr_loss + anc_loss
      opt.zero_grad()
      loss.backward()
      torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
      opt.step()
      n_b = len(rows)
      tot_fit += float(fit_loss.detach()) * n_b
      tot_nr += float(nr_loss.detach()) * n_b
      tot_anc += float(anc_loss.detach()) * n_b
    sched.step()

    ev = evaluate_policy(model, val_ds, device, layout, ref_model=original, batch_size=args.batch_size)
    turn_score = 0.5 * (ev["turns_left"]["y_mae_m"] + ev["turns_right"]["y_mae_m"])
    rec_score = ev["nr_recovery"]["y_mae_m"]
    hum_score = ev["human_straight"]["y_mae_m"]
    op_drift = max(0.0, ev["openpilot_anchor"]["y_mae_m"] - base_op_err)
    nr_pen = 0.4 * max(0.0, 0.60 - ev["nr_negative_audit"]["dive_avoid_pct"] / 100.0)
    score = 2.0 * turn_score + 1.5 * rec_score + 1.0 * hum_score + OP_VAL_PENALTY * op_drift + nr_pen

    rec = {
      "epoch": epoch,
      "lr": round(float(sched.get_last_lr()[0]), 7),
      "train_fit": round(tot_fit / max(len(train_ds), 1), 4),
      "train_nr": round(tot_nr / max(len(train_ds), 1), 4),
      "train_anchor": round(tot_anc / max(len(train_ds), 1), 4),
      "val": ev,
      "score": round(score, 4),
    }
    history_log.append(rec)
    print(
      f"Epoch {epoch:02d} | fit={rec['train_fit']:.3f} nr={rec['train_nr']:.3f} anc={rec['train_anchor']:.3f} | "
      f"val L={ev['turns_left']['y_mae_m']:.3f}m R={ev['turns_right']['y_mae_m']:.3f}m "
      f"rec={ev['nr_recovery']['y_mae_m']:.3f}m OP={ev['openpilot_anchor']['y_mae_m']:.3f}m "
      f"dDes_pre={ev['counterfactual_desire']['pre_entry_desire_pull_2s_m']:+.3f}m "
      f"nr_avoid={ev['nr_negative_audit']['dive_avoid_pct']:.1f}% | score={score:.3f}",
      flush=True,
    )
    if best_score is None or score < best_score:
      best_score = score
      best_epoch = epoch
      torch.save(model.state_dict(), args.out_dir / "policy_finetuned.pt")

  # Evaluate the selected best checkpoint on held-out hotspot test routes
  model.load_state_dict(torch.load(args.out_dir / "policy_finetuned.pt", map_location=device, weights_only=True))
  best_test = evaluate_policy(model, test_ds, device, layout, ref_model=original, batch_size=args.batch_size)

  report = {
    "best_epoch": best_epoch,
    "best_score": best_score,
    "split_counts": {"train_segs": len(train_segs), "val_segs": len(val_segs), "test_segs": len(test_segs)},
    "train_summary": train_ds.summary(),
    "val_summary": val_ds.summary(),
    "test_summary": test_ds.summary(),
    "baseline_val": base_val,
    "best_val": history_log[best_epoch]["val"] if best_epoch >= 0 else {},
    "baseline_test": base_test,
    "best_test": best_test,
    "history": history_log,
  }
  (args.out_dir / "gate1_report.json").write_text(json.dumps(report, indent=2))
  print(f"[Stage 2] Done! Best epoch={best_epoch}, val score={best_score:.4f}")
  print("[Stage 2] Best held-out test metrics:", json.dumps(best_test, indent=2))
  return 0


if __name__ == "__main__":
  raise SystemExit(main())
