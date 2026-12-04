"""Stage 2 Muscat ground-truth target, Desire pulse, and NR-RFT label builder.

Builds exact calibrated `(y, yaw, yaw_rate)` trajectories at openpilot's
`ModelConstants.T_IDXS[:N_LABEL]` (0..3.16 s) directly from `rlog.zst` using
calibrated 100 Hz IMU yaw rate (`carControl.angularVelocity[2]`) + `carState.vEgo`
(verified within 0.2-2.9 deg of GPS over 90 deg Muscat turns), with zero
dependency on external C++ localizer builds in Google Colab.

Sign convention (verified directly against `modelV2` on 2023 Tesla Model Y):
  - Forward: +X, Right: +Y, Down: +Z
  - Right turn: +yaw, +yaw_rate, +y, steeringAngleDeg < 0, Desire.turnRight = 2
  - Left turn:  -yaw, -yaw_rate, -y, steeringAngleDeg > 0, Desire.turnLeft  = 1
"""
from __future__ import annotations

from dataclasses import dataclass
import math
from pathlib import Path
import sys
from typing import Any

import numpy as np


def _smooth_gaussian_1d(arr: np.ndarray, sigma: float = 3.0) -> np.ndarray:
  radius = max(1, int(math.ceil(3.0 * sigma)))
  if len(arr) <= 2 * radius:
    return arr
  x = np.arange(-radius, radius + 1, dtype=np.float64)
  k = np.exp(-0.5 * (x / sigma) ** 2)
  k /= k.sum()
  padded = np.pad(arr, radius, mode="edge")
  return np.convolve(padded, k, mode="valid")

# Exact openpilot ModelConstants.T_IDXS (33 quadratic time steps 0..10s)
T_IDXS = np.array([0.009765625 * (i ** 2) for i in range(33)], dtype=np.float64)
LABEL_S = 3.2
N_LABEL = int(np.searchsorted(T_IDXS, LABEL_S))  # 19 points: 0.000 .. 3.164 s

DESIRE_NONE = 0
DESIRE_TURN_LEFT = 1
DESIRE_TURN_RIGHT = 2
DESIRE_LEN = 8

# Sample class IDs for Stage 2 loss weighting
CLASS_SKIP = 0
CLASS_OPENPILOT = 1       # Clean openpilot-steered straight driving -> strong anchor
CLASS_HUMAN_STRAIGHT = 2  # Manual steering <= 70 km/h outside turns/takeovers -> 1.0x L1 fit
CLASS_HUMAN_TURN_L = 3    # Manual 90 deg left turn -> 3.0x L1 fit + Desire.turnLeft
CLASS_HUMAN_TURN_R = 4    # Manual 90 deg right turn -> 3.0x L1 fit + Desire.turnRight
CLASS_NR_RECOVERY = 5     # Post-override manual recovery -> 3.5x L1 fit (NR-RFT positive)
CLASS_NR_NEGATIVE = 6     # Pre-override bad OP trajectory -> 0 anchor + repulsive margin
CLASS_FAST_HUMAN = 7      # Manual > 70 km/h (overtakes) -> anchor to original policy

WHO_WINDOW_S = 2.5
MIN_STRAIGHT_SPEED_MS = 3.0   # 10.8 km/h for normal straight supervision
MIN_TURN_SPEED_MS = 0.4       # 1.44 km/h so slow Muscat 90 deg corner apexes are kept!
MAX_LABEL_KPH = 70.0
DESIRE_LEAD_S = 1.5           # Rising-edge desire pulse injected 1.5 s before turn entry
MIN_90_YAW_DEG = 65.0
MAX_90_YAW_DEG = 125.0
MAX_TURN_LAT_ACTIVE_RATIO = 0.15


def _parse_bool_flag(val: Any, default: bool = True) -> bool:
  if val is None:
    return default
  if isinstance(val, str):
    return val.strip().lower() in ("true", "1", "yes")
  return bool(val)


def is_clean_human_90deg_turn(tr: dict[str, Any]) -> bool:
  """Validate a 90 deg human turn against the Stage 2 dataset patch rules."""
  if not _parse_bool_flag(tr.get("is_90deg", True), default=True):
    return False
  direction = str(tr.get("direction", "")).strip().lower()
  if direction not in ("left", "right"):
    return False
  raw_dyaw = tr.get("delta_yaw_deg")
  if raw_dyaw not in (None, ""):
    dyaw = float(raw_dyaw)
    if not math.isfinite(dyaw) or not (MIN_90_YAW_DEG <= abs(dyaw) <= MAX_90_YAW_DEG):
      return False
    if (direction == "right" and dyaw < 0.0) or (direction == "left" and dyaw > 0.0):
      return False
  raw_lat = tr.get("lat_active_ratio")
  if raw_lat not in (None, ""):
    lat_ratio = float(raw_lat)
    if not math.isfinite(lat_ratio) or lat_ratio > MAX_TURN_LAT_ACTIVE_RATIO:
      return False
  return True


@dataclass
class SegmentTimeline:
  t: np.ndarray            # (T,) seconds from first carState
  t_mono_ns: np.ndarray    # (T,) logMonoTime in nanoseconds
  v_ego: np.ndarray        # (T,) m/s
  yaw_rate: np.ndarray     # (T,) rad/s (+ = right, - = left)
  lat_active: np.ndarray   # (T,) bool
  steer_deg: np.ndarray    # (T,) deg (- = right, + = left)
  curv_cmd: np.ndarray     # (T,) 1/m logged actuators.curvature


def integrate_se2_target(t_grid: np.ndarray, v_grid: np.ndarray, yaw_rate_grid: np.ndarray,
                         t0: float, query_dt: np.ndarray = T_IDXS[:N_LABEL]) -> np.ndarray:
  """Integrate calibrated SE(2) vehicle motion forward from t0 at query_dt offsets.

  Returns `(len(query_dt), 3)` float32 array of `[y_m, yaw_rad, yaw_rate_rad_s]`
  in the vehicle frame at `t0` (+Y right, +yaw right, +yaw_rate right).
  """
  t_end = t0 + float(query_dt[-1])
  # Fine uniform 50 Hz integration grid over [t0, t_end]
  n_steps = max(2, int(math.ceil((t_end - t0) / 0.02)) + 1)
  ts = np.linspace(t0, t_end, n_steps, dtype=np.float64)
  vs = np.interp(ts, t_grid, v_grid)
  wz = np.interp(ts, t_grid, yaw_rate_grid)

  dt_arr = np.diff(ts)
  # Trapezoidal heading integration: psi(0) = 0
  dpsi = 0.5 * (wz[:-1] + wz[1:]) * dt_arr
  psi = np.concatenate([[0.0], np.cumsum(dpsi)])

  # Trapezoidal lateral position integration in t0 frame: dy/dt = v * sin(psi)
  vy = vs * np.sin(psi)
  dy = 0.5 * (vy[:-1] + vy[1:]) * dt_arr
  y = np.concatenate([[0.0], np.cumsum(dy)])

  tq = t0 + query_dt
  y_q = np.interp(tq, ts, y)
  psi_q = np.interp(tq, ts, psi)
  wz_q = np.interp(tq, ts, wz)
  return np.stack([y_q, psi_q, wz_q], axis=1).astype(np.float32)


def read_segment_timeline(rlog_path: str | Path) -> SegmentTimeline:
  """Extract synchronized 100 Hz kinematic timeline from an rlog.zst."""
  try:
    from openpilot.tools.lib.logreader import LogReader
    events = LogReader(str(rlog_path))
  except (ImportError, ModuleNotFoundError):
    if str(Path(__file__).resolve().parent) not in sys.path:
      sys.path.insert(0, str(Path(__file__).resolve().parent))
    from colab_shims import iter_rlog_events
    events = iter_rlog_events(rlog_path)

  ts: list[float] = []
  t_ns: list[int] = []
  vs: list[float] = []
  wzs: list[float] = []
  lats: list[bool] = []
  steers: list[float] = []
  curvs: list[float] = []

  t0: float | None = None
  cur_lat = False
  cur_avz = 0.0
  cur_curv = 0.0
  cur_cmd_curv = 0.0
  has_cc_av = False

  for m in events:
    w = m.which()
    if w == "carControl":
      cc = m.carControl
      cur_lat = bool(cc.latActive)
      cur_curv = float(cc.currentCurvature)
      cur_cmd_curv = float(cc.actuators.curvature)
      av = list(cc.angularVelocity)
      if len(av) == 3 and math.isfinite(av[2]):
        cur_avz = float(av[2])
        has_cc_av = True
    elif w == "deviceMotion" and not has_cc_av:
      z = float(m.deviceMotion.angularVelocityDevice.z)
      if math.isfinite(z):
        cur_avz = z
    elif w == "carState":
      cs = m.carState
      t_sec = m.logMonoTime * 1e-9
      if t0 is None:
        t0 = t_sec
      v = max(0.0, float(cs.vEgo))
      wz = cur_avz if has_cc_av else (v * cur_curv)
      ts.append(t_sec - t0)
      t_ns.append(int(m.logMonoTime))
      vs.append(v)
      wzs.append(wz)
      lats.append(cur_lat)
      steers.append(float(cs.steeringAngleDeg))
      curvs.append(cur_cmd_curv)

  if not ts:
    empty = np.zeros(0, dtype=np.float64)
    return SegmentTimeline(empty, np.zeros(0, dtype=np.int64), empty, empty, np.zeros(0, dtype=bool), empty, empty)

  wz_arr = np.asarray(wzs, dtype=np.float64)
  # Gentle smoothing (sigma=3 ticks = 30ms @ 100 Hz) removes high-freq IMU vibration without lagging 90 deg turns
  if len(wz_arr) >= 11:
    wz_arr = _smooth_gaussian_1d(wz_arr, sigma=3.0)

  return SegmentTimeline(
    t=np.asarray(ts, dtype=np.float64),
    t_mono_ns=np.asarray(t_ns, dtype=np.int64),
    v_ego=np.asarray(vs, dtype=np.float64),
    yaw_rate=wz_arr,
    lat_active=np.asarray(lats, dtype=bool),
    steer_deg=np.asarray(steers, dtype=np.float64),
    curv_cmd=np.asarray(curvs, dtype=np.float64),
  )


def save_timeline_npz(path: str | Path, tl: SegmentTimeline) -> None:
  """Save extracted SegmentTimeline compactly so training doesn't re-decode rlog.zst."""
  np.savez_compressed(
    str(path),
    t=tl.t.astype(np.float64),
    t_mono_ns=tl.t_mono_ns.astype(np.int64),
    v_ego=tl.v_ego.astype(np.float32),
    yaw_rate=tl.yaw_rate.astype(np.float32),
    lat_active=tl.lat_active.astype(np.bool_),
    steer_deg=tl.steer_deg.astype(np.float32),
    curv_cmd=tl.curv_cmd.astype(np.float32),
  )


def load_timeline_npz(path: str | Path) -> SegmentTimeline:
  d = np.load(str(path))
  return SegmentTimeline(
    t=d["t"].astype(np.float64),
    t_mono_ns=d["t_mono_ns"].astype(np.int64),
    v_ego=d["v_ego"].astype(np.float64),
    yaw_rate=d["yaw_rate"].astype(np.float64),
    lat_active=d["lat_active"].astype(bool),
    steer_deg=d["steer_deg"].astype(np.float64),
    curv_cmd=d["curv_cmd"].astype(np.float64),
  )


def stitch_adjacent_timelines(
    tl_curr: SegmentTimeline,
    tl_prev: SegmentTimeline | None = None,
    tl_next: SegmentTimeline | None = None,
    max_gap_s: float = 1.5,
) -> tuple[SegmentTimeline, float | None, float | None]:
  """Stitch contiguous (seg_idx-1, seg_idx, seg_idx+1) timelines into tl_curr's clock.

  Returns `(stitched_timeline, prev_gap_s, next_gap_s)` where `t == 0.0` stays anchored at
  `tl_curr.t_mono_ns[0]` and gaps are None if not contiguous/missing.
  """
  if len(tl_curr.t_mono_ns) == 0:
    return tl_curr, None, None
  t0_ns = int(tl_curr.t_mono_ns[0])
  parts: list[SegmentTimeline] = []
  prev_gap_s: float | None = None
  next_gap_s: float | None = None

  if tl_prev is not None and len(tl_prev.t_mono_ns) > 0:
    gap = (t0_ns - int(tl_prev.t_mono_ns[-1])) * 1e-9
    if 0.0 <= gap <= max_gap_s:
      parts.append(tl_prev)
      prev_gap_s = gap

  parts.append(tl_curr)

  if tl_next is not None and len(tl_next.t_mono_ns) > 0:
    gap = (int(tl_next.t_mono_ns[0]) - int(tl_curr.t_mono_ns[-1])) * 1e-9
    if 0.0 <= gap <= max_gap_s:
      parts.append(tl_next)
      next_gap_s = gap

  if len(parts) == 1:
    return tl_curr, None, None

  t_mono = np.concatenate([p.t_mono_ns for p in parts])
  t_rel = (t_mono.astype(np.float64) - float(t0_ns)) * 1e-9
  return SegmentTimeline(
    t=t_rel,
    t_mono_ns=t_mono,
    v_ego=np.concatenate([p.v_ego for p in parts]),
    yaw_rate=np.concatenate([p.yaw_rate for p in parts]),
    lat_active=np.concatenate([p.lat_active for p in parts]),
    steer_deg=np.concatenate([p.steer_deg for p in parts]),
    curv_cmd=np.concatenate([p.curv_cmd for p in parts]),
  ), prev_gap_s, next_gap_s


def extend_boundary_events(
    turns: list[dict[str, Any]],
    takeovers: list[dict[str, Any]],
    curr_duration_s: float,
    tl_prev: SegmentTimeline | None = None,
    tl_next: SegmentTimeline | None = None,
    prev_turns: list[dict[str, Any]] | None = None,
    next_turns: list[dict[str, Any]] | None = None,
    next_takeovers: list[dict[str, Any]] | None = None,
    prev_gap_s: float | None = None,
    next_gap_s: float | None = None,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
  """Recover boundary-truncated turns & NR-RFT recovery windows across adjacent 60s segments."""
  out_turns = [dict(t) for t in turns]
  out_takeovers = [dict(tk) for tk in takeovers]

  if tl_prev is not None and prev_gap_s is not None and len(tl_prev.t) > 0 and prev_turns:
    shift_prev = -(float(tl_prev.t[-1]) + prev_gap_s)
    for tr in prev_turns:
      nt = dict(tr)
      nt["t_start"] = float(tr["t_start"]) + shift_prev
      nt["t_end"] = float(tr["t_end"]) + shift_prev
      if nt["t_end"] >= -DESIRE_LEAD_S:
        out_turns.append(nt)

  if tl_next is not None and next_gap_s is not None and len(tl_next.t) > 0:
    shift_next = curr_duration_s + next_gap_s
    for tk in out_takeovers:
      # Fix #5: extend takeovers clipped near 60s end when seg_idx+1 is stitched
      if float(tk["t_rec_end"]) >= curr_duration_s - 0.8:
        t_ovr = float(tk.get("t_override", tk["t_rec_start"]))
        tk["t_rec_end"] = max(float(tk["t_rec_end"]), t_ovr + 3.5)
    if next_takeovers:
      for tk in next_takeovers:
        if float(tk["t_neg_start"]) <= LABEL_S:
          ntk = dict(tk)
          for k in ("t_override", "t_neg_start", "t_neg_end", "t_rec_start", "t_rec_end"):
            if k in ntk:
              ntk[k] = float(ntk[k]) + shift_next
          out_takeovers.append(ntk)
    if next_turns:
      for tr in next_turns:
        if float(tr["t_start"]) <= DESIRE_LEAD_S + 0.5:
          nt = dict(tr)
          nt["t_start"] = float(tr["t_start"]) + shift_next
          nt["t_end"] = float(tr["t_end"]) + shift_next
          out_turns.append(nt)

  return out_turns, out_takeovers


def build_desire_and_labels_for_frames(
    tl: SegmentTimeline,
    frame_t_rel: np.ndarray,
    turns: list[dict[str, Any]],
    takeovers: list[dict[str, Any]],
    history: int = 25,
    *,
    desire_lead_overrides: list[float] | None = None,
    zero_desire: bool = False,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
  """Build per-frame `(classes, targets, desire_pulses, neg_signs)` for a segment's chain frames.

  Args:
    tl: SegmentTimeline extracted from rlog.zst (or stitched across adjacent segments).
    frame_t_rel: (K,) frame timestamps in seconds relative to current segment start.
    turns: list of turn dicts from metadata.json / turns.csv (`t_start`, `t_end`, `direction`, `is_90deg`, `delta_yaw_deg`, `lat_active_ratio`).
    takeovers: list of takeover dicts from metadata.json / takeovers.csv (`t_neg_start`, `t_neg_end`, `t_rec_start`, `t_rec_end`, `torque_nm`).
    history: policy temporal history length (25 chain frames = 5.0 s at 5 Hz).
    desire_lead_overrides: optional per-turn lead time (s) for training-time Desire timing jitter.
    zero_desire: if True, keep `desire_seq` zeros while still labeling classes & targets (counterfactual Desire eval).

  Returns:
    classes: (K,) int64 in {CLASS_SKIP..CLASS_FAST_HUMAN}
    targets: (K, N_LABEL, 3) float32 `[y, yaw, yaw_rate]`
    desire_seq: (K, history, DESIRE_LEN) float32 desire_pulse input buffer
    neg_avoid_dir: (K,) float32 (+1 if negative frame erred right -> push left, -1 if erred left -> push right, 0 otherwise)
  """
  k_len = len(frame_t_rel)
  classes = np.full(k_len, CLASS_SKIP, dtype=np.int64)
  targets = np.zeros((k_len, N_LABEL, 3), dtype=np.float32)
  desire_frame = np.zeros((history - 1 + k_len, DESIRE_LEN), dtype=np.float32)
  neg_avoid_dir = np.zeros(k_len, dtype=np.float32)

  if k_len == 0 or len(tl.t) < 20:
    desire_seq = np.zeros((k_len, history, DESIRE_LEN), dtype=np.float32)
    return classes, targets, desire_seq, neg_avoid_dir

  t_max = float(tl.t[-1])

  # Pre-filter turns once using all 6 clean dataset validation rules + timeline lat_active guard
  valid_turns: list[tuple[dict[str, Any], float]] = []
  for ti, tr in enumerate(turns):
    if not is_clean_human_90deg_turn(tr):
      continue
    ti0 = max(0, min(int(np.searchsorted(tl.t, float(tr["t_start"]))), len(tl.t) - 1))
    ti1 = max(ti0 + 1, min(int(np.searchsorted(tl.t, float(tr["t_end"]))), len(tl.t)))
    if float(np.mean(tl.lat_active[ti0:ti1])) > MAX_TURN_LAT_ACTIVE_RATIO:
      continue
    lead_s = float(desire_lead_overrides[ti]) if (desire_lead_overrides is not None and ti < len(desire_lead_overrides)) else DESIRE_LEAD_S
    valid_turns.append((tr, lead_s))

  # 1. Inject rising-edge Desire pulses before every verified clean 90 deg human turn
  if not zero_desire:
    dt_chain = float(np.median(np.diff(frame_t_rel))) if k_len > 1 else 0.2
    dt_chain = max(0.05, min(0.5, dt_chain))
    for tr, lead_s in valid_turns:
      d_idx = DESIRE_TURN_RIGHT if str(tr["direction"]).strip().lower() == "right" else DESIRE_TURN_LEFT
      pulse_t = float(tr["t_start"]) - lead_s
      if pulse_t >= float(frame_t_rel[0]) - 0.5 * dt_chain:
        f_idx = int(np.argmin(np.abs(frame_t_rel - pulse_t)))
        if abs(float(frame_t_rel[f_idx]) - pulse_t) <= 0.6:
          desire_frame[(history - 1) + f_idx, d_idx] = 1.0
      elif pulse_t >= float(frame_t_rel[0]) - (history - 1) * dt_chain:
        # Turn began shortly after segment start -> place pulse in the (history - 1) pre-segment prefix!
        pre_steps = int(round((float(frame_t_rel[0]) - pulse_t) / dt_chain))
        p_idx = (history - 1) - max(1, min(history - 1, pre_steps))
        desire_frame[p_idx, d_idx] = 1.0

  desire_seq = np.stack([desire_frame[i:i + history] for i in range(k_len)], axis=0)

  # 2. Classify each frame & compute SE(2) ground-truth target
  for i, t_now in enumerate(frame_t_rel):
    t_f = float(t_now)
    if t_f < float(tl.t[0]) or t_f + LABEL_S > t_max:
      continue

    idx0 = int(np.searchsorted(tl.t, t_f))
    idx1 = int(np.searchsorted(tl.t, t_f + WHO_WINDOW_S))
    idx0 = min(idx0, len(tl.t) - 1)
    idx1 = max(idx0 + 1, min(idx1, len(tl.t)))

    v_now = float(tl.v_ego[idx0])
    lat_now = bool(tl.lat_active[idx0])
    lat_win = tl.lat_active[idx0:idx1]
    all_op = bool(np.all(lat_win))
    all_human = bool(not np.any(lat_win))
    op_win_ratio = float(np.mean(lat_win))

    # Check NR-RFT takeover windows first (highest priority!)
    in_recovery = False
    in_negative = False
    avoid_sign = 0.0
    for tk in takeovers:
      if float(tk["t_rec_start"]) <= t_f <= float(tk["t_rec_end"]):
        in_recovery = True
        break
      if float(tk["t_neg_start"]) <= t_f < float(tk["t_neg_end"]):
        in_negative = True
        # Driver pulled left (+torque) -> OP was diving right (+1) -> push left (-1)
        # Driver pulled right (-torque) -> OP was drifting left (-1) -> push right (+1)
        torq = float(tk.get("torque_nm", 0.0))
        avoid_sign = 1.0 if torq > 0 else (-1.0 if torq < 0 else 0.0)
        break

    # Check clean 90 deg human turn windows (includes pre-entry approach so model learns turn initiation)
    in_turn_dir = None
    for tr, lead_s in valid_turns:
      if (float(tr["t_start"]) - lead_s) <= t_f <= float(tr["t_end"]):
        in_turn_dir = str(tr["direction"]).strip().lower()
        break

    if in_recovery and (not lat_now) and v_now >= MIN_TURN_SPEED_MS:
      classes[i] = CLASS_NR_RECOVERY
      targets[i] = integrate_se2_target(tl.t, tl.v_ego, tl.yaw_rate, t_f)
    elif in_negative and v_now >= MIN_TURN_SPEED_MS:
      classes[i] = CLASS_NR_NEGATIVE
      targets[i] = integrate_se2_target(tl.t, tl.v_ego, tl.yaw_rate, t_f)
      neg_avoid_dir[i] = avoid_sign
    elif in_turn_dir is not None and (not lat_now) and op_win_ratio <= MAX_TURN_LAT_ACTIVE_RATIO and v_now >= MIN_TURN_SPEED_MS:
      classes[i] = CLASS_HUMAN_TURN_R if in_turn_dir == "right" else CLASS_HUMAN_TURN_L
      targets[i] = integrate_se2_target(tl.t, tl.v_ego, tl.yaw_rate, t_f)
    elif all_op and v_now >= MIN_STRAIGHT_SPEED_MS:
      classes[i] = CLASS_OPENPILOT
      targets[i] = integrate_se2_target(tl.t, tl.v_ego, tl.yaw_rate, t_f)
    elif all_human and v_now >= MIN_STRAIGHT_SPEED_MS:
      if v_now * 3.6 > MAX_LABEL_KPH:
        classes[i] = CLASS_FAST_HUMAN
      else:
        classes[i] = CLASS_HUMAN_STRAIGHT
      targets[i] = integrate_se2_target(tl.t, tl.v_ego, tl.yaw_rate, t_f)

  return classes, targets, desire_seq, neg_avoid_dir
