#!/usr/bin/env python3
"""Camera-projection & BEV verification renderer for Stage 2 Muscat policy.

Projects 3D road edges, lane lines, SE(2) human ground truth, Stock driving_policy.onnx,
Tuned driving_policy_muscat_v1.onnx (with Desire), and Counterfactual Desire=none onto BOTH:
  - `ecamera.hevc` (120 deg wide camera -> sees cross-street mouth & inner curb)
  - `fcamera.hevc` (narrow forward camera)
plus a calibrated metric Bird's-Eye View (BEV) panel.
"""
from __future__ import annotations

import argparse
import base64
import csv
import json
import math
from pathlib import Path
import pickle
import subprocess
import sys
from typing import Any

import cv2
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import onnx
import onnxruntime as ort

STAGE2_LOCAL = Path("/content/stage2_local")
DRIVE_ROOT = Path("/content/drive/MyDrive/my muscat comma4 training dataset")
STAGE2_CODE = DRIVE_ROOT / "stage2_colab"
SUNNYPILOT_DIR = Path("/content/sunnypilot")

for p in (str(STAGE2_CODE), str(SUNNYPILOT_DIR), str(SUNNYPILOT_DIR / "opendbc_repo")):
  if p not in sys.path:
    sys.path.insert(0, p)

from colab_shims import install_colab_openpilot_shims, iter_rlog_events  # noqa: E402
install_colab_openpilot_shims(SUNNYPILOT_DIR)

from openpilot.common.transformations.camera import DEVICE_CAMERAS, view_frame_from_device_frame  # noqa: E402
from openpilot.common.transformations.orientation import rot_from_euler  # noqa: E402
from muscat_targets import (  # noqa: E402
  CLASS_HUMAN_STRAIGHT,
  CLASS_HUMAN_TURN_L,
  CLASS_HUMAN_TURN_R,
  CLASS_NR_NEGATIVE,
  CLASS_NR_RECOVERY,
  CLASS_OPENPILOT,
  DESIRE_LEN,
  DESIRE_TURN_LEFT,
  DESIRE_TURN_RIGHT,
  N_LABEL,
  T_IDXS,
  build_desire_and_labels_for_frames,
  extend_boundary_events,
  is_clean_human_90deg_turn,
  load_timeline_npz,
  read_segment_timeline,
  stitch_adjacent_timelines,
)

HISTORY = 25
FEATURES = 512
PLAN_N, PLAN_W = 33, 15


def integrate_se2_xy(t_grid: np.ndarray, v_grid: np.ndarray, yaw_rate_grid: np.ndarray,
                     t0: float, query_dt: np.ndarray = T_IDXS[:N_LABEL]) -> np.ndarray:
  """Integrate (x_m, y_m, yaw_rad, yaw_rate) from t0 in vehicle frame (+X fwd, +Y right)."""
  t_end = t0 + float(query_dt[-1])
  n_steps = max(2, int(math.ceil((t_end - t0) / 0.02)) + 1)
  ts = np.linspace(t0, t_end, n_steps, dtype=np.float64)
  vs = np.interp(ts, t_grid, v_grid)
  wz = np.interp(ts, t_grid, yaw_rate_grid)
  dt_arr = np.diff(ts)
  dpsi = 0.5 * (wz[:-1] + wz[1:]) * dt_arr
  psi = np.concatenate([[0.0], np.cumsum(dpsi)])
  vx = vs * np.cos(psi)
  vy = vs * np.sin(psi)
  x = np.concatenate([[0.0], np.cumsum(0.5 * (vx[:-1] + vx[1:]) * dt_arr)])
  y = np.concatenate([[0.0], np.cumsum(0.5 * (vy[:-1] + vy[1:]) * dt_arr)])
  tq = t0 + query_dt
  return np.stack([
    np.interp(tq, ts, x),
    np.interp(tq, ts, y),
    np.interp(tq, ts, psi),
    np.interp(tq, ts, wz),
  ], axis=1).astype(np.float32)


def decode_hevc_frame(hevc_path: Path, seq_idx: int, w: int = 1928, h: int = 1208) -> np.ndarray | None:
  """Decode exact frame seq_idx from raw .hevc stream using ffmpeg without keyframe drift."""
  cmd = [
    "ffmpeg", "-nostdin", "-loglevel", "error",
    "-i", str(hevc_path),
    "-f", "rawvideo", "-pix_fmt", "bgr24", "-",
  ]
  frame_bytes = w * h * 3
  proc = subprocess.Popen(cmd, stdout=subprocess.PIPE)
  buf = None
  try:
    for idx in range(seq_idx + 1):
      chunk = proc.stdout.read(frame_bytes)
      if len(chunk) < frame_bytes:
        return None
      if idx == seq_idx:
        buf = chunk
        break
  finally:
    proc.kill()
    proc.wait()
  if buf is None:
    return None
  bgr = np.frombuffer(buf, dtype=np.uint8).reshape(h, w, 3)
  return cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)


def read_frame_camera_metadata(rlog_path: Path, target_frame_id: int) -> dict[str, Any]:
  """Read camera geometry, sequence indices, and extrinsics around target_frame_id."""
  narrow_sid = {}
  wide_sid = {}
  calib_events = []
  device = "tizi"
  sensor = "ox03c10"
  cam_off = 0.0

  for m in iter_rlog_events(rlog_path, SUNNYPILOT_DIR):
    w = m.which()
    if w == "deviceState":
      device = str(m.deviceState.deviceType)
    elif w == "narrowRoadCameraState":
      sensor = str(m.narrowRoadCameraState.sensor)
    elif w == "initData":
      entries = {e.key: e.value for e in m.initData.params.entries}
      if "CameraOffset" in entries and entries["CameraOffset"]:
        try:
          cam_off = float(entries["CameraOffset"])
        except Exception:
          pass
    elif w == "narrowRoadEncodeIdx":
      e = m.narrowRoadEncodeIdx
      narrow_sid[int(e.frameId)] = (int(e.segmentId), int(e.timestampEof))
    elif w == "wideRoadEncodeIdx":
      e = m.wideRoadEncodeIdx
      wide_sid[int(e.frameId)] = int(e.segmentId)
    elif w == "extrinsicsCalibration":
      ec = m.extrinsicsCalibration
      calib_events.append((
        int(m.logMonoTime),
        np.array(ec.rpyCalib, dtype=np.float64),
        float(ec.height[0]) if len(ec.height) else 1.22,
        np.array(ec.wideFromDeviceEuler, dtype=np.float64) if len(getattr(ec, "wideFromDeviceEuler", [])) == 3 else np.zeros(3),
      ))

  sid_n, t_eof = narrow_sid.get(target_frame_id, (0, 0))
  sid_w = wide_sid.get(target_frame_id, sid_n)

  rpy = np.zeros(3, dtype=np.float64)
  height = 1.22
  wde = np.zeros(3, dtype=np.float64)
  for t_ns, r, h, w_e in calib_events:
    if t_eof == 0 or t_ns <= t_eof:
      rpy, height, wde = r, h, w_e
    else:
      break

  return {
    "device": device,
    "sensor": sensor,
    "narrow_seq": sid_n,
    "wide_seq": sid_w,
    "rpy": rpy,
    "height": height,
    "wide_from_device": wde,
    "camera_offset": cam_off,
  }


def project_ground_pts(pts_xy: np.ndarray, K: np.ndarray, view_from_calib: np.ndarray,
                       height: float, w: int, h: int) -> np.ndarray:
  """Project (N, 2) ego-frame ground points (x_fwd, y_right) onto camera pixels."""
  if len(pts_xy) == 0:
    return np.empty((0, 2), dtype=np.float32)
  pts = np.asarray(pts_xy, dtype=np.float64)
  pts = pts[pts[:, 0] >= 1.2]
  if len(pts) < 2:
    return np.empty((0, 2), dtype=np.float32)
  pts_3d = np.column_stack([pts[:, 0], pts[:, 1], np.full(len(pts), height, dtype=np.float64)])
  proj = (K @ view_from_calib) @ pts_3d.T
  valid = proj[2] > 0.5
  if valid.sum() < 2:
    return np.empty((0, 2), dtype=np.float32)
  uv = (proj[:2, valid] / proj[2, valid]).T
  in_b = (uv[:, 0] >= -200) & (uv[:, 0] <= w + 200) & (uv[:, 1] >= -100) & (uv[:, 1] <= h + 100)
  return uv[in_b].astype(np.float32)


def draw_polyline(ax, uv: np.ndarray, color: str, label: str | None = None,
                  lw: float = 2.6, ls: str = "-", alpha: float = 0.95, zorder: int = 5):
  if len(uv) < 2:
    return
  ax.plot(uv[:, 0], uv[:, 1], color=color, linewidth=lw, linestyle=ls, alpha=alpha, label=label, zorder=zorder)


def build_stitched_context(seg_name: str, dataset_dir: Path, replay_dir: Path, kin_dir: Path,
                           csv_turns: dict, csv_tks: dict) -> dict[str, Any]:
  seg_root = dataset_dir / "segments"
  rep = np.load(replay_dir / f"{seg_name}.npz")
  hidden = rep["hidden"].astype(np.float16)
  t_eof = rep["t_eof"].astype(np.int64)
  frame_ids = rep["frame_ids"].astype(np.int64)
  road_edges = rep["road_edges"].astype(np.float32)
  lane_lines = rep["lane_lines"].astype(np.float32)
  lane_probs = rep["lane_line_probs"].astype(np.float32)
  replay_plan = rep["plan"].astype(np.float32)

  def get_tl(sn: str):
    kp = kin_dir / f"{sn}.npz"
    if kp.exists():
      return load_timeline_npz(kp)
    rp = seg_root / sn / "rlog.zst"
    return read_segment_timeline(rp) if rp.exists() else None

  def get_meta(sn: str):
    mp = seg_root / sn / "metadata.json"
    if mp.exists():
      m = json.loads(mp.read_text())
      return m.get("turns") or csv_turns.get(sn, []), m.get("takeovers") or csv_tks.get(sn, [])
    return csv_turns.get(sn, []), csv_tks.get(sn, [])

  tl_curr = get_tl(seg_name)
  parts = seg_name.split("--")
  rt, sidx = f"{parts[0]}--{parts[1]}", int(parts[2])
  tl_prev = get_tl(f"{rt}--{sidx - 1}") if sidx > 0 else None
  tl_next = get_tl(f"{rt}--{sidx + 1}")
  prev_turns, _ = get_meta(f"{rt}--{sidx - 1}") if sidx > 0 else ([], [])
  next_turns, next_tks = get_meta(f"{rt}--{sidx + 1}")
  turns, tks = get_meta(seg_name)

  tl_stitched, prev_gap, next_gap = stitch_adjacent_timelines(tl_curr, tl_prev=tl_prev, tl_next=tl_next)
  turns_ext, tks_ext = extend_boundary_events(
    turns, tks, float(tl_curr.t[-1]), tl_prev=tl_prev, tl_next=tl_next,
    prev_turns=prev_turns, next_turns=next_turns, next_takeovers=next_tks,
    prev_gap_s=prev_gap, next_gap_s=next_gap,
  )
  frame_t_rel = (t_eof.astype(np.float64) - float(tl_curr.t_mono_ns[0])) * 1e-9
  classes, targets, desire_seq, neg_dir = build_desire_and_labels_for_frames(
    tl_stitched, frame_t_rel, turns_ext, tks_ext, history=HISTORY,
  )

  prev_rep_path = replay_dir / f"{rt}--{sidx - 1}.npz"
  if sidx > 0 and prev_gap is not None and prev_rep_path.exists():
    pr = np.load(prev_rep_path)["hidden"].astype(np.float16)
    prefix_h = pr[-(HISTORY - 1):] if len(pr) >= (HISTORY - 1) else np.zeros((HISTORY - 1, FEATURES), dtype=np.float16)
  else:
    prefix_h = np.zeros((HISTORY - 1, FEATURES), dtype=np.float16)
  padded_h = np.concatenate([prefix_h, hidden], axis=0)

  return {
    "seg_name": seg_name,
    "tl": tl_stitched,
    "frame_t_rel": frame_t_rel,
    "frame_ids": frame_ids,
    "padded_h": padded_h,
    "desire_seq": desire_seq,
    "classes": classes,
    "targets": targets,
    "neg_dir": neg_dir,
    "road_edges": road_edges,
    "lane_lines": lane_lines,
    "lane_probs": lane_probs,
    "replay_plan": replay_plan,
    "turns_raw": turns,
    "takeovers_raw": tks,
  }


def run_policy_single(sess: ort.InferenceSession, slices: dict, feats_25: np.ndarray, desire_25: np.ndarray) -> np.ndarray:
  in_t = {i.name: i.type for i in sess.get_inputs()}
  fd = np.float16 if in_t["features_buffer"] == "tensor(float16)" else np.float32
  dd = np.float16 if in_t["desire_pulse"] == "tensor(float16)" else np.float32
  td = np.float16 if in_t["traffic_convention"] == "tensor(float16)" else np.float32
  raw = sess.run(None, {
    "desire_pulse": desire_25[None].astype(dd),
    "traffic_convention": np.array([[1.0, 0.0]], dtype=td),
    "features_buffer": feats_25[None].astype(fd),
  })[0][0].astype(np.float32)
  ps = int(slices["plan"].start or 0)
  return raw[ps:ps + PLAN_N * PLAN_W].reshape(PLAN_N, PLAN_W)


def render_scene_sheet(
    title_tag: str,
    ctx: dict[str, Any],
    k_idx: int,
    out_png: Path,
    dataset_dir: Path,
    stock_sess: ort.InferenceSession | None = None,
    stock_slices: dict | None = None,
    tuned_sess: ort.InferenceSession | None = None,
    tuned_slices: dict | None = None,
    desire_override: int | None = None,
    note_line: str = "",
) -> dict[str, Any]:
  seg_name = ctx["seg_name"]
  seg_dir = dataset_dir / "segments" / seg_name
  fid = int(ctx["frame_ids"][k_idx])
  t_f = float(ctx["frame_t_rel"][k_idx])
  tl = ctx["tl"]
  v_now = float(np.interp(t_f, tl.t, tl.v_ego))
  lat_now = bool(tl.lat_active[min(int(np.searchsorted(tl.t, t_f)), len(tl.t) - 1)])

  cam_meta = read_frame_camera_metadata(seg_dir / "rlog.zst", fid)
  cams = DEVICE_CAMERAS.get((cam_meta["device"], cam_meta["sensor"]), DEVICE_CAMERAS[("tizi", "ox03c10")])
  cw, ch = cams.narrow_road.width, cams.narrow_road.height
  wide_rgb = decode_hevc_frame(seg_dir / "ecamera.hevc", cam_meta["wide_seq"], cw, ch)
  narrow_rgb = decode_hevc_frame(seg_dir / "fcamera.hevc", cam_meta["narrow_seq"], cw, ch)
  if wide_rgb is None or narrow_rgb is None:
    raise RuntimeError(f"Failed decoding frame fid={fid} for {seg_name}")

  dev_from_cal = rot_from_euler(cam_meta["rpy"])
  view_narrow = view_frame_from_device_frame @ dev_from_cal
  view_wide = view_frame_from_device_frame @ rot_from_euler(cam_meta["wide_from_device"]) @ dev_from_cal
  K_n = cams.narrow_road.intrinsics
  K_w = cams.wide_road.intrinsics
  height = cam_meta["height"]

  gt_xy = integrate_se2_xy(tl.t, tl.v_ego, tl.yaw_rate, t_f)[:, :2]
  x_idxs = np.array([0.009765625 * (i ** 2) * 19.2 for i in range(33)], dtype=np.float32)  # ModelConstants.X_IDXS = 192 * (i/32)^2
  re_l = np.column_stack([x_idxs[:20], ctx["road_edges"][k_idx, 0, :20]])
  re_r = np.column_stack([x_idxs[:20], ctx["road_edges"][k_idx, 1, :20]])
  ll_l = np.column_stack([x_idxs[:20], ctx["lane_lines"][k_idx, 1, :20]])
  ll_r = np.column_stack([x_idxs[:20], ctx["lane_lines"][k_idx, 2, :20]])

  feats_25 = ctx["padded_h"][k_idx:k_idx + HISTORY].astype(np.float32)
  desire_25 = ctx["desire_seq"][k_idx].copy()
  if desire_override is not None:
    desire_25 = np.zeros((HISTORY, DESIRE_LEN), dtype=np.float32)
    if desire_override > 0:
      desire_25[max(0, HISTORY - 8), desire_override] = 1.0

  des_label = "none"
  if desire_25[:, DESIRE_TURN_RIGHT].sum() > 0:
    des_label = "turnRight"
  elif desire_25[:, DESIRE_TURN_LEFT].sum() > 0:
    des_label = "turnLeft"

  stock_xy = tuned_xy = cf_xy = None
  if stock_sess is not None:
    sp = run_policy_single(stock_sess, stock_slices, feats_25, desire_25)
    stock_xy = sp[:N_LABEL, :2]
  if tuned_sess is not None:
    tp = run_policy_single(tuned_sess, tuned_slices, feats_25, desire_25)
    tuned_xy = tp[:N_LABEL, :2]
    cp = run_policy_single(tuned_sess, tuned_slices, feats_25, np.zeros_like(desire_25))
    cf_xy = cp[:N_LABEL, :2]

  fig = plt.figure(figsize=(18.5, 6.8), dpi=130, facecolor="#0b111b")
  gs = fig.add_gridspec(1, 3, width_ratios=[1.25, 1.25, 0.95], wspace=0.08, top=0.84, bottom=0.07, left=0.02, right=0.98)

  panels = [
    (fig.add_subplot(gs[0, 0]), wide_rgb, K_w, view_wide, f"Wide Camera ecamera (120 deg) | seq={cam_meta['wide_seq']}"),
    (fig.add_subplot(gs[0, 1]), narrow_rgb, K_n, view_narrow, f"Narrow Camera fcamera | seq={cam_meta['narrow_seq']}"),
  ]

  for ax, img, K, V, subtitle in panels:
    ax.imshow(img)
    draw_polyline(ax, project_ground_pts(re_l, K, V, height, cw, ch), "#ef4444", "Road Edges (Vision)", lw=2.0, alpha=0.85, zorder=3)
    draw_polyline(ax, project_ground_pts(re_r, K, V, height, cw, ch), "#ef4444", None, lw=2.0, alpha=0.85, zorder=3)
    if ctx["lane_probs"][k_idx, 1] > 0.50:
      draw_polyline(ax, project_ground_pts(ll_l, K, V, height, cw, ch), "#facc15", "Lane Lines", lw=1.4, ls="--", alpha=0.75, zorder=3)
    if ctx["lane_probs"][k_idx, 2] > 0.50:
      draw_polyline(ax, project_ground_pts(ll_r, K, V, height, cw, ch), "#facc15", None, lw=1.4, ls="--", alpha=0.75, zorder=3)
    gt_uv = project_ground_pts(gt_xy, K, V, height, cw, ch)
    draw_polyline(ax, gt_uv, "#052e16", None, lw=5.4, alpha=0.85, zorder=4)
    draw_polyline(ax, gt_uv, "#22c55e", "Human GT (SE2)", lw=3.6, alpha=0.98, zorder=5)
    if stock_xy is not None:
      draw_polyline(ax, project_ground_pts(stock_xy, K, V, height, cw, ch), "#f97316", "Stock Policy", lw=2.8, ls="--", alpha=0.95, zorder=6)
    if cf_xy is not None:
      draw_polyline(ax, project_ground_pts(cf_xy, K, V, height, cw, ch), "#e879f9", "Tuned (Desire=none)", lw=2.4, ls=":", alpha=0.95, zorder=6)
    if tuned_xy is not None:
      tun_uv = project_ground_pts(tuned_xy, K, V, height, cw, ch)
      draw_polyline(ax, tun_uv, "#083344", None, lw=5.2, alpha=0.85, zorder=6)
      draw_polyline(ax, tun_uv, "#22d3ee", "Stage 2 Tuned (Desire)", lw=3.4, alpha=0.98, zorder=7)
    ax.set_xlim(0, cw)
    ax.set_ylim(ch, 0)
    ax.axis("off")
    ax.set_title(subtitle, color="#e2e8f0", fontsize=10.5, pad=6)

  ax_bev = fig.add_subplot(gs[0, 2], facecolor="#0f172a")
  ax_bev.plot(re_l[:14, 1], re_l[:14, 0], color="#ef4444", lw=2.0, alpha=0.85, label="Road Edge (Vision)")
  ax_bev.plot(re_r[:14, 1], re_r[:14, 0], color="#ef4444", lw=2.0, alpha=0.85)
  ax_bev.plot(gt_xy[:, 1], gt_xy[:, 0], color="#22c55e", lw=3.5, label=f"Human GT y2s={gt_xy[14,1]:+.2f}m")
  if stock_xy is not None:
    ax_bev.plot(stock_xy[:, 1], stock_xy[:, 0], color="#f97316", lw=2.5, ls="--", label=f"Stock y2s={stock_xy[14,1]:+.2f}m")
  if cf_xy is not None:
    ax_bev.plot(cf_xy[:, 1], cf_xy[:, 0], color="#e879f9", lw=2.2, ls=":", label=f"NoDesire y2s={cf_xy[14,1]:+.2f}m")
  if tuned_xy is not None:
    ax_bev.plot(tuned_xy[:, 1], tuned_xy[:, 0], color="#22d3ee", lw=3.0, label=f"Tuned y2s={tuned_xy[14,1]:+.2f}m")
  ax_bev.scatter([0], [0], color="#ffffff", s=45, zorder=8)
  ax_bev.axvline(0, color="#334155", lw=0.8)
  ax_bev.set_xlim(-12, 12)
  ax_bev.set_ylim(-1, 28)
  ax_bev.set_aspect("equal", adjustable="box")
  ax_bev.grid(True, color="#1e293b", alpha=0.8)
  ax_bev.set_xlabel("+Y Right (m) / -Y Left (m)", color="#cbd5e1", fontsize=9)
  ax_bev.set_ylabel("+X Forward (m)", color="#cbd5e1", fontsize=9)
  ax_bev.tick_params(colors="#94a3b8", labelsize=8)
  ax_bev.set_title("Metric BEV (0..3.16s)", color="#e2e8f0", fontsize=10.5, pad=6)
  ax_bev.legend(loc="upper right", fontsize=7.8, facecolor="#0b111b", edgecolor="#334155", labelcolor="#f8fafc")

  hdr = f"{title_tag}  |  {seg_name}  t={t_f:.2f}s (fid={fid})  v={v_now*3.6:.1f} km/h  Desire={des_label}  latActive={lat_now}"
  if note_line:
    hdr += f"\n{note_line}"
  fig.suptitle(hdr, color="#f8fafc", fontsize=11.5, fontweight="bold", y=0.96)

  out_png.parent.mkdir(parents=True, exist_ok=True)
  fig.savefig(out_png, facecolor=fig.get_facecolor())
  plt.close(fig)

  return {
    "title": title_tag,
    "seg_name": seg_name,
    "t_s": round(t_f, 2),
    "v_kph": round(v_now * 3.6, 1),
    "desire": des_label,
    "lat_active": lat_now,
    "gt_y2s": round(float(gt_xy[14, 1]), 3),
    "stock_y2s": round(float(stock_xy[14, 1]), 3) if stock_xy is not None else None,
    "tuned_y2s": round(float(tuned_xy[14, 1]), 3) if tuned_xy is not None else None,
    "no_desire_y2s": round(float(cf_xy[14, 1]), 3) if cf_xy is not None else None,
    "png": str(out_png),
  }


def main() -> int:
  parser = argparse.ArgumentParser()
  parser.add_argument("--mode", choices=["pretrain", "posttrain"], required=True)
  parser.add_argument("--dataset-dir", type=Path, default=DRIVE_ROOT)
  parser.add_argument("--replay-dir", type=Path, default=DRIVE_ROOT / "stage2_work/replays")
  parser.add_argument("--kin-dir", type=Path, default=DRIVE_ROOT / "stage2_work/kinematics")
  parser.add_argument("--stock-onnx", type=Path, default=DRIVE_ROOT / "stage2_work/base_model/driving_policy.onnx")
  parser.add_argument("--tuned-onnx", type=Path, default=DRIVE_ROOT / "stage2_work/exports/driving_policy_muscat_v1.onnx")
  parser.add_argument("--out-dir", type=Path, default=None)
  args = parser.parse_args()

  from train_muscat_policy import _load_csv_events
  csv_turns, csv_tks = _load_csv_events(args.dataset_dir)
  out_dir = args.out_dir or (STAGE2_LOCAL / "camera_checks" / args.mode)
  out_dir.mkdir(parents=True, exist_ok=True)

  def load_sess(p: Path):
    meta = {pr.key: pr.value for pr in onnx.load(str(p), load_external_data=False).metadata_props}
    sl = pickle.loads(base64.b64decode(meta["output_slices"]))
    return ort.InferenceSession(str(p), providers=["CPUExecutionProvider"]), sl

  stock_sess, stock_sl = load_sess(args.stock_onnx)
  tuned_sess, tuned_sl = load_sess(args.tuned_onnx) if args.mode == "posttrain" else (None, None)

  manifest = []
  if args.mode == "pretrain":
    specs = [
      ("01_CLEAN_RIGHT_90", "0000020f--9c59a04e9a--8", 12.2, None, "Clean 90-deg Right Turn (kept)"),
      ("02_CLEAN_LEFT_90", "00000216--30a1cbf7d9--1", 2.6, None, "Clean 90-deg Left Turn (kept)"),
      ("03_RESCUED_SLOW_APEX", "00000218--f6b5c1316c--4", 54.0, None, "Fix #4: Slow Muscat Left Apex (vmin=3.4 km/h >= 1.44 km/h, kept)"),
      ("04_STITCHED_NR_RFT_TAKEOVER", "0000023b--b264e871a8--2", 57.5, None, "Fix #5: Boundary-Stitched NR-RFT Takeover (pre-override dive -> human recovery)"),
      ("05_QUARANTINED_SIGN_MISMATCH", "00000220--ab4519cedb--8", 4.5, DESIRE_TURN_LEFT, "Fix #2 QUARANTINED: turns.csv said LEFT, real dyaw=+80.3 deg RIGHT!"),
      ("06_QUARANTINED_OP_POISON", "00000218--f6b5c1316c--2", 38.0, DESIRE_TURN_LEFT, "Fix #1 QUARANTINED: OP-steered poison turn (lat_active_ratio=0.514 > 0.15)"),
    ]
    for tag, sn, t_target, d_ov, note in specs:
      ctx = build_stitched_context(sn, args.dataset_dir, args.replay_dir, args.kin_dir, csv_turns, csv_tks)
      k = int(np.argmin(np.abs(ctx["frame_t_rel"] - t_target)))
      manifest.append(render_scene_sheet(tag, ctx, k, out_dir / f"{tag}.png", args.dataset_dir, stock_sess, stock_sl, None, None, d_ov, note))
  else:
    specs = [
      ("01_TEST_RIGHT_H_218", "00000218--f6b5c1316c--2", 1.8, None, "Held-Out Test Right 90-deg Turn"),
      ("02_TEST_RIGHT_H_220", "00000220--ab4519cedb--1", 52.0, None, "Held-Out Test Right 90-deg Turn"),
      ("03_TEST_RIGHT_H_243", "00000243--76bb3e2171--7", 23.0, None, "Held-Out Test Right 90-deg Turn"),
      ("04_TEST_RIGHT_H_262", "00000262--8007c35b82--2", 22.4, None, "Held-Out Test Right 90-deg Turn"),
      ("05_TEST_LEFT_H_218", "00000218--f6b5c1316c--1", 44.2, None, "Held-Out Test Left 90-deg Turn"),
      ("06_TEST_LEFT_H_220", "00000220--ab4519cedb--3", 7.4, None, "Held-Out Test Left 90-deg Turn"),
      ("07_TEST_LEFT_H_243", "00000243--76bb3e2171--7", 4.8, None, "Held-Out Test Left 90-deg Turn"),
      ("08_TEST_LEFT_H_262", "00000262--8007c35b82--7", 15.8, None, "Held-Out Test Left 90-deg Turn"),
      ("09_TEST_NR_DIVE_R_H7", "00000218--f6b5c1316c--2", 8.0, None, "Held-Out NR-RFT Curb Dive (Hotspot H7, pre-override t_ov=9.0s)"),
      ("10_TEST_NR_DIVE_L_H6", "00000218--f6b5c1316c--1", 21.8, None, "Held-Out NR-RFT Curb Over-Turn (Hotspot H6, pre-override t_ov=22.8s)"),
      ("11_TEST_OP_STRAIGHT_1", "00000243--76bb3e2171--11", 35.0, None, "Held-Out Clean OP Straight Anchor (Desire=none)"),
      ("12_TEST_OP_STRAIGHT_2", "00000268--e1083b4531--11", 8.0, None, "Held-Out Clean OP Straight Anchor (Desire=none)"),
    ]
    for tag, sn, t_target, d_ov, note in specs:
      ctx = build_stitched_context(sn, args.dataset_dir, args.replay_dir, args.kin_dir, csv_turns, csv_tks)
      k = int(np.argmin(np.abs(ctx["frame_t_rel"] - t_target)))
      manifest.append(render_scene_sheet(tag, ctx, k, out_dir / f"{tag}.png", args.dataset_dir, stock_sess, stock_sl, tuned_sess, tuned_sl, d_ov, note))

  (out_dir / "manifest.json").write_text(json.dumps(manifest, indent=2))
  print(f"Rendered {len(manifest)} camera verification sheets -> {out_dir}")
  return 0


if __name__ == "__main__":
  raise SystemExit(main())
