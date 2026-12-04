import json
from pathlib import Path
import sys
import unittest

import numpy as np

SCRIPT_DIR = Path(__file__).resolve().parent
for p in (
  SCRIPT_DIR,
  Path("/content/sunnypilot"),
  Path("/content/sunnypilot/opendbc_repo"),
  Path("/home/yousif/antigravity ws/f2/sunnypilot"),
  Path("/home/yousif/antigravity ws/f2/sunnypilot/opendbc_repo"),
):
  if p.exists() and str(p) not in sys.path:
    sys.path.insert(0, str(p))

from muscat_targets import (  # noqa: E402
  CLASS_HUMAN_STRAIGHT,
  CLASS_HUMAN_TURN_L,
  CLASS_HUMAN_TURN_R,
  CLASS_NR_NEGATIVE,
  CLASS_NR_RECOVERY,
  CLASS_OPENPILOT,
  CLASS_SKIP,
  DESIRE_TURN_LEFT,
  DESIRE_TURN_RIGHT,
  N_LABEL,
  SegmentTimeline,
  build_desire_and_labels_for_frames,
  extend_boundary_events,
  integrate_se2_target,
  is_clean_human_90deg_turn,
  read_segment_timeline,
  stitch_adjacent_timelines,
)


class TestMuscatTargets(unittest.TestCase):
  def test_se2_target_sign_conventions_right_and_left(self):
    t = np.linspace(0.0, 10.0, 1001)
    v = np.full_like(t, 3.0)  # 3 m/s
    # Constant right turn: yaw_rate = +0.3 rad/s -> +y, +yaw, +yaw_rate
    tgt_r = integrate_se2_target(t, v, np.full_like(t, +0.3), t0=1.0)
    self.assertEqual(tgt_r.shape, (N_LABEL, 3))
    self.assertAlmostEqual(tgt_r[0, 0], 0.0, places=5)
    self.assertAlmostEqual(tgt_r[0, 1], 0.0, places=5)
    self.assertGreater(tgt_r[10, 0], 0.35)   # ~1s ahead, positive right y
    self.assertAlmostEqual(tgt_r[10, 1], 0.3 * 0.9765625, delta=0.01)
    self.assertAlmostEqual(tgt_r[10, 2], 0.3, delta=0.005)

    # Constant left turn: yaw_rate = -0.3 rad/s -> exact mirror (-y, -yaw, -yaw_rate)
    tgt_l = integrate_se2_target(t, v, np.full_like(t, -0.3), t0=1.0)
    np.testing.assert_allclose(tgt_l, -tgt_r, atol=1e-5)

  def test_desire_pulse_and_nr_rft_window_tagging(self):
    t = np.linspace(0.0, 25.0, 2501)
    v = np.full_like(t, 4.0)
    # Slow down to 1.8 m/s during 90 deg right turn (t=5..10s) to test low-speed Muscat turn inclusion!
    v[(t >= 4.0) & (t <= 10.0)] = 1.8
    wz = np.zeros_like(t)
    wz[(t >= 5.0) & (t <= 10.0)] = 0.31
    lat = np.ones_like(t, dtype=bool)
    lat[(t >= 4.0) & (t <= 10.5)] = False       # human steered right turn
    lat[(t >= 15.0) & (t <= 19.0)] = False      # human NR-RFT recovery after t=15 override

    tl = SegmentTimeline(t=t, t_mono_ns=(t * 1e9).astype(np.int64), v_ego=v, yaw_rate=wz,
                         lat_active=lat, steer_deg=np.zeros_like(t), curv_cmd=np.zeros_like(t))
    frame_t = np.arange(0.0, 24.0, 0.2)  # 5 Hz chain frames

    turns = [{"t_start": 5.0, "t_end": 10.0, "direction": "right", "is_90deg": True}]
    takeovers = [{"t_override": 15.0, "t_neg_start": 12.5, "t_neg_end": 15.0,
                  "t_rec_start": 15.0, "t_rec_end": 18.5, "torque_nm": 4.2}]

    classes, targets, desire_seq, neg_dir = build_desire_and_labels_for_frames(tl, frame_t, turns, takeovers)

    # 1. Rising-edge Desire.turnRight pulse injected 1.5s before t_start=5.0 -> at t=3.5s (frame idx 17/18)
    turn_r_frames = np.where(classes == CLASS_HUMAN_TURN_R)[0]
    self.assertGreater(len(turn_r_frames), 10)
    # During the turn, the 25-frame desire history window must contain the rising-edge turnRight pulse!
    mid_turn = turn_r_frames[len(turn_r_frames) // 2]
    self.assertAlmostEqual(float(desire_seq[mid_turn, :, DESIRE_TURN_RIGHT].sum()), 1.0)
    self.assertAlmostEqual(float(desire_seq[mid_turn, :, DESIRE_TURN_LEFT].sum()), 0.0)

    # 2. NR-RFT negative window (12.5..15.0) has positive avoid_dir (+1 -> OP dived right, push left)
    neg_frames = np.where(classes == CLASS_NR_NEGATIVE)[0]
    self.assertGreater(len(neg_frames), 5)
    self.assertTrue(np.all(neg_dir[neg_frames] == 1.0))

    # 3. NR-RFT recovery window (15.0..18.5) tagged CLASS_NR_RECOVERY
    rec_frames = np.where(classes == CLASS_NR_RECOVERY)[0]
    self.assertGreater(len(rec_frames), 5)

    # 4. Clean OP straight driving (t=0.2..1.0) tagged CLASS_OPENPILOT
    self.assertEqual(classes[1], CLASS_OPENPILOT)

  def test_real_muscat_segment_0000024b_seg7_smoke(self):
    candidates = [
      Path("/home/yousif/antigravity ws/f2/muscat_dataset/segments/0000024b--4268dc57e6--7"),
      Path("/content/drive/MyDrive/my muscat comma4 training dataset/segments/0000024b--4268dc57e6--7"),
    ]
    seg_dir = next((p for p in candidates if (p / "rlog.zst").exists()), None)
    if seg_dir is None:
      self.skipTest("Real segment rlog not present locally or in mounted Drive")
    rlog = seg_dir / "rlog.zst"
    meta = json.loads((seg_dir / "metadata.json").read_text())
    tl = read_segment_timeline(rlog)
    self.assertGreater(len(tl.t), 5000)
    frame_t = np.arange(0.0, float(tl.t[-1]) - 0.1, 0.2)
    classes, targets, desire_seq, neg_dir = build_desire_and_labels_for_frames(
      tl, frame_t, meta.get("turns", []), meta.get("takeovers", []),
    )
    # Real seg 7 has a right turn around +40..51s -> positive y & yaw targets!
    r_idx = np.where(classes == CLASS_HUMAN_TURN_R)[0]
    self.assertGreater(len(r_idx), 5)
    self.assertGreater(float(targets[r_idx, 10, 0].max()), 0.3)
    self.assertGreater(float(targets[r_idx, 10, 1].max()), 0.15)

  def test_patch_rules_reject_poison_sign_mismatch_uturn_shallow_and_keep_slow_apex(self):
    # Fixes #1, #2, #3: reject OP poison turns, sign mismatches, U-turns, shallow curves
    self.assertFalse(is_clean_human_90deg_turn({"direction": "right", "is_90deg": True, "delta_yaw_deg": 88.0, "lat_active_ratio": 0.60}))
    self.assertFalse(is_clean_human_90deg_turn({"direction": "right", "is_90deg": True, "delta_yaw_deg": -88.0, "lat_active_ratio": 0.0}))
    self.assertFalse(is_clean_human_90deg_turn({"direction": "left", "is_90deg": True, "delta_yaw_deg": -175.0, "lat_active_ratio": 0.0}))
    self.assertFalse(is_clean_human_90deg_turn({"direction": "right", "is_90deg": True, "delta_yaw_deg": 40.0, "lat_active_ratio": 0.0}))
    self.assertTrue(is_clean_human_90deg_turn({"direction": "left", "is_90deg": "True", "delta_yaw_deg": -84.0, "lat_active_ratio": 0.05}))

    # Frame-level poison guard & Fix #4 slow apex (0.6 m/s) inclusion
    t = np.linspace(0.0, 20.0, 2001)
    v = np.full_like(t, 4.0)
    v[(t >= 12.0) & (t <= 15.0)] = 0.6   # slow Muscat apex (< 1.0 m/s, >= 0.4 m/s)
    wz = np.zeros_like(t)
    wz[(t >= 11.0) & (t <= 15.5)] = -0.30  # clean left turn
    lat = np.zeros_like(t, dtype=bool)
    lat[(t >= 2.0) & (t <= 7.0)] = True    # OP steered turn window (poison!)

    tl = SegmentTimeline(t=t, t_mono_ns=(t * 1e9).astype(np.int64), v_ego=v, yaw_rate=wz,
                         lat_active=lat, steer_deg=np.zeros_like(t), curv_cmd=np.zeros_like(t))
    frame_t = np.arange(0.0, 19.0, 0.2)
    turns = [
      # Poison OP turn (frame lat_active=True even if metadata omitted lat_active_ratio)
      {"t_start": 3.0, "t_end": 7.0, "direction": "right", "is_90deg": True, "delta_yaw_deg": 82.0},
      # Sign mismatch turn
      {"t_start": 8.0, "t_end": 9.5, "direction": "right", "is_90deg": True, "delta_yaw_deg": -80.0, "lat_active_ratio": 0.0},
      # Valid slow Muscat left turn
      {"t_start": 11.0, "t_end": 15.5, "direction": "left", "is_90deg": True, "delta_yaw_deg": -85.0, "lat_active_ratio": 0.0},
    ]
    classes, _, desire_seq, _ = build_desire_and_labels_for_frames(tl, frame_t, turns, [])
    self.assertEqual(int((classes == CLASS_HUMAN_TURN_R).sum()), 0)
    self.assertEqual(float(desire_seq[:, :, DESIRE_TURN_RIGHT].sum()), 0.0)
    l_idx = np.where(classes == CLASS_HUMAN_TURN_L)[0]
    self.assertTrue(np.any((frame_t[l_idx] >= 12.5) & (frame_t[l_idx] <= 14.5)))

    # Counterfactual zero_desire check keeps class labels but zeroes desire tensor
    c_zd, _, d_zd, _ = build_desire_and_labels_for_frames(tl, frame_t, turns, [], zero_desire=True)
    self.assertEqual(float(d_zd.sum()), 0.0)
    np.testing.assert_array_equal(c_zd, classes)

  def test_boundary_stitched_adjacent_segments(self):
    # Fix #5: recover targets within last 3.2s of seg_idx when seg_idx+1 is stitched
    t_curr = np.linspace(0.0, 59.9, 600)
    t_next = np.linspace(0.0, 10.0, 101)
    t0_curr_ns = 100_000_000_000
    t0_next_ns = t0_curr_ns + int(60.0 * 1e9)
    tl_curr = SegmentTimeline(
      t=t_curr, t_mono_ns=t0_curr_ns + (t_curr * 1e9).astype(np.int64),
      v_ego=np.full_like(t_curr, 5.0), yaw_rate=np.full_like(t_curr, 0.25),
      lat_active=np.zeros_like(t_curr, dtype=bool), steer_deg=np.zeros_like(t_curr), curv_cmd=np.zeros_like(t_curr),
    )
    tl_next = SegmentTimeline(
      t=t_next, t_mono_ns=t0_next_ns + (t_next * 1e9).astype(np.int64),
      v_ego=np.full_like(t_next, 5.0), yaw_rate=np.full_like(t_next, 0.25),
      lat_active=np.zeros_like(t_next, dtype=bool), steer_deg=np.zeros_like(t_next), curv_cmd=np.zeros_like(t_next),
    )
    tl_stitched, prev_gap, next_gap = stitch_adjacent_timelines(tl_curr, tl_next=tl_next)
    self.assertIsNone(prev_gap)
    self.assertAlmostEqual(next_gap, 0.1, delta=0.02)

    turns_ext, tks_ext = extend_boundary_events(
      turns=[{"t_start": 55.5, "t_end": 59.9, "direction": "right", "is_90deg": True, "delta_yaw_deg": 86.0, "lat_active_ratio": 0.0}],
      takeovers=[{"t_override": 58.2, "t_neg_start": 55.7, "t_neg_end": 58.2, "t_rec_start": 58.2, "t_rec_end": 59.9, "torque_nm": 2.5}],
      curr_duration_s=float(tl_curr.t[-1]), tl_next=tl_next, next_gap_s=next_gap,
    )
    self.assertGreater(tks_ext[0]["t_rec_end"], 61.0)
    frame_t = np.arange(55.0, 59.8, 0.2)
    classes, targets, _, _ = build_desire_and_labels_for_frames(tl_stitched, frame_t, turns_ext, tks_ext)
    # Frames at t=58.4..59.6 s (within last 3.2s of tl_curr!) should be CLASS_NR_RECOVERY instead of CLASS_SKIP!
    self.assertEqual(int(classes[-1]), CLASS_NR_RECOVERY)
    self.assertGreater(float(targets[-1, 10, 0]), 0.15)


if __name__ == "__main__":
  unittest.main()
