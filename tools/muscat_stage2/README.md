# Muscat Stage 2 Vision-Embedding `driving_policy.onnx` Fine-Tuning

Fine-tunes North Nevada V2 (`83b81b83cdf76a577946a1567f4644e1a018443c`) `driving_policy.onnx` on **frozen `driving_vision.onnx` camera embeddings + `Desire` intent + negative-recovery (NR-RFT)** across real Muscat `comma four` `rlog.zst` / `ecamera.hevc` / `fcamera.hevc` recordings (`44` zero-leakage routes, `183` ready segments: `115` train / `25` val / `43` held-out `hard_hotspot_test_routes`).

> [!IMPORTANT]
> Per repository rules, **no `.onnx`, `.pt`, or `.npz` model binaries** are committed here. Trained ONNX artifacts (`driving_vision.onnx`, `driving_policy_muscat_v1.onnx`) live in Google Drive (`stage2_work/exports/` and `stage2_release/`) and are verified via [SHA256SUMS.txt](./SHA256SUMS.txt).

---

## 1. Pipeline Architecture & 6 Dataset Fixes (`muscat_targets.py`)

1. **Openpilot Poison Quarantine (`CLASS_OPENPILOT`):** Frames where `latActive=True` and human override is false are separated from human turns and anchored to `stock modelV2` (`62` OP-poison turns quarantined from human turn supervision).
2. **Sign-Mismatch Rejection & 90° Filter:** Rejects turns whose integrated `locationd` `dYaw` disagrees with labeled direction (`3` rejected) or falls outside Muscat 90° intersections (`19` shallow, `13` U-turns, `69` non-90° rejected; `198` clean ready turns `114R / 84L` retained).
3. **Slow-Apex Kinematics Preservation:** Retains low-speed intersection apexes down to `<3.6 km/h` (`25` slow apexes kept) using calibrated `SE(2)` trajectory integration without dividing by near-zero speed.
4. **Route-Grouped Zero-Leakage Splits ([route_splits_stage2.json](./route_splits_stage2.json)):** `30` train / `7` val / `7` hard hotspot test routes (`115 / 25 / 43` segments) — zero route overlap across splits.
5. **Continuous 100 Hz Kinematics Stitching Across Adjacent Segments:** Stitches `14` adjacent neighbor segments seamlessly so `3.2s` horizons across segment boundaries contain zero kinks (`148` ready takeovers including `61` unblinkered recoveries kept).
6. **Asymmetric SpanVLA Negative-Recovery (NR-RFT):** Separates `1–3 s` pre-override drift (`nr_negative`) from `2–4 s` human correction (`nr_recovery`) to suppress curb dives without hurting straight cruise.

---

## 2. Verification Results (Held-Out `hard_hotspot_test_routes`: 43 segs, 12,900 frames)

### Gate 1 + Gate 2 FP16 ONNXRuntime Audit ([gate1_gate2_onnx_audit.json](./gate1_gate2_onnx_audit.json))

**Overall `all_passed`: `true` (8 / 8 mandatory checks)**

| Check | Status |
|---|---|
| `non_finite_zero` | `true` |
| `op_anchor_no_regression_le_2cm` | `true` |
| `right_turns_beat_stock` | `true` |
| `left_turns_beat_stock` | `true` |
| `nr_recovery_beats_stock` | `true` |
| `nr_dive_avoidance_gt_50pct` | `true` |
| `counterfactual_desire_positive` | `true` |
| `gate2_lat_accel_bounded` | `true` |

#### Stock North Nevada V2 vs. Stage 2 Tuned (`driving_policy_muscat_v1.onnx`)

| Evaluation Bucket | Frames | Stock `y_mae` (m) | Tuned `y_mae` (m) | Stock `y@2s` (m) | Tuned `y@2s` (m) | Additional Verified Metrics |
|---|---:|---:|---:|---:|---:|---|
| **Right 90° Turns** | 820 | 0.3964 | **0.1825** | 0.6453 | **0.3180** | Active sign acc `100.0%`, `p95_lat_accel=1.532 m/s²`, `p95_lat_jerk=1.274 m/s³` |
| **Left 90° Turns** | 803 | 0.3592 | **0.1641** | 0.6048 | **0.2975** | Active sign acc `100.0%`, `p95_lat_accel=1.855 m/s²`, `p95_lat_jerk=1.345 m/s³` |
| **NR-RFT Recovery** | 785 | 0.3448 | **0.1939** | 0.5676 | **0.3272** | `nr_negative` (`n=713`): `dive_avoid_pct=60.0%`, `mean_safe_shift_m=0.139 m` |
| **Human Straight** | 2,226 | 0.1146 | **0.0941** | 0.1973 | **0.1778** | Cleaner straight lane centering |
| **OP Straight Anchor** | 4,304 | 0.0529 | 0.0574 | 0.0855 | 0.1138 | `+4.5 mm` (`y_mae` delta, within `<= 2.0 cm` gate) |
| **Counterfactual Desire (`2s`)** | — | — | — | `pre=0.0642` / `mean=0.0002` | **`pre=0.4276` / `mean=0.13`** | Tuned responds strongly to `Desire` pulse before turn entry |

### Vision-Embedding Causal Sensitivity Ablation ([vision_causal_ablation.json](./vision_causal_ablation.json))

| Condition (`n = 1,623` held-out turn frames, identical Desire pulse) | All-Turn `y_mae` (m) | All-Turn `y@2s` (m) | Yaw MAE (rad) |
|---|---:|---:|---:|
| **`real_vision_feats`** | **0.1734** | **0.3078** | **0.0256** |
| **`shuffled_straight_feats`** | 0.8037 | 1.3550 | 0.1752 |
| **`zero_vision_feats`** | 0.6954 | 1.2058 | 0.1616 |

- `ablation_passed`: `true` (`mean_abs_dy_2s_real_vs_straight_m = 1.3475 m`, `mean_abs_dy_real_vs_zero_m = 0.6933 m`).
- Inference latency (`driving_policy_muscat_v1.onnx`): **`0.685 ms/step`** (CPU ORT), **`0.623 ms/step`** (CUDA ORT); `onnx.checker` **PASS**.

### Multimodal Training Teacher Audits (Camera Overlay + Metric BEV)
- **Teacher Gate #1 (Pre-Train 6 Scenes):** **PASS** (`calibration_verified: true`) — verified clean right/left 90° turns, slow-apex rescue (`v=7.3 km/h`), stitched takeover, sign-mismatch quarantine, and OP-poison quarantine.
- **Teacher Gate #2 (Post-Train 12 Held-Out Scenes, [teacher_camera_audit.md](./teacher_camera_audit.md) / [teacher_camera_audit.json](./teacher_camera_audit.json)):** **PASS** (`10 PASS, 2 WARN, 0 FAIL`, `calibration_verified: true`). Eliminates Stock inside-curb/oncoming cuts (`01`, `03`, `05`, `07`, `08`), resists active NR-RFT edge dive (`10`), and holds `51.1 km/h` highway center (`12`); flags slow `<10 km/h` left T-junction under-steer (`06`) and low-speed creep (`11`) + pre-entry camera rendering for Gate 3/4 mitigation.

---

## 3. Model Artifacts (`SHA256SUMS.txt`)

- `driving_vision.onnx` (`46,271,942` bytes): `cf6376aa9a090f0da26c280ef69eabf9bbdd51d1faac9ed392919c3db69be916`
- `driving_policy_muscat_v1.onnx`: `4b5957f9bcebd6d9bd98fa063277730613527a6e04df786fa63fd8211cfaedb6`

---

## 4. Comma Four Deployment Workflow (`deploy_comma4_stage2.sh`)

> [!CAUTION]
> Always keep `opendbc/safety/` (Red Panda ISO 11270 / ISO 15622) and IR driver monitoring 100% untouched. Advance strictly **Gate 3 Shadow Mode -> Gate 4 Empty-Lot Drill -> Public Road**.

```bash
# 1. Verify SHA-256, upload ONNXs to comma four, and compile DEV=QCOM tinygrad .pkl
./deploy_comma4_stage2.sh compile

# 2. Gate 3 Shadow Mode (>=100 km urban & highway with MADS BlinkerPauseLateral=1)
./deploy_comma4_stage2.sh shadow

# 3. Gate 4 Empty-Lot Drill (closed lot only, lateral MADS only, hands on wheel)
./deploy_comma4_stage2.sh active-lot

# Instant rollback to stock custom-c4
./deploy_comma4_stage2.sh rollback
```

Also see [AGENT_INSTRUCTIONS.md](./AGENT_INSTRUCTIONS.md) and [Muscat_Stage2_Turn_Finetune.ipynb](./Muscat_Stage2_Turn_Finetune.ipynb) for the full A100 Colab pipeline and reproducibility scripts.
