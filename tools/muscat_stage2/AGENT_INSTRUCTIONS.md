# Muscat Stage 2 Vision-Embedding Policy Fine-Tuning — Agent Handoff Instructions

Read this document completely before executing any commands. It contains everything needed to run, monitor, tune (if any gate fails), verify, and finalize the Stage 2 `driving_policy.onnx` fine-tuning pipeline on **Google Colab A100**.

---

## 1. Objective & Architecture Summary

- **Goal:** Fine-tune North Nevada V2 split policy (`driving_policy.onnx`, ref `83b81b83cdf76a577946a1567f4644e1a018443c`) while **keeping `driving_vision.onnx` frozen**, teaching the policy to execute tight Muscat 90° residential corners conditioned on rising-edge `Desire` intent (`turnLeft` / `turnRight`) and **SpanVLA NR-RFT** takeover avoidance — without regressing straight openpilot highway/urban lane-keeping.
- **Why Stage 2 works where GPS/OSM failed:** `driving_vision.onnx` 512-D embeddings already encode the cross-street curb and lane edges; fine-tuning `driving_policy.onnx` on real human Muscat turns + takeover recoveries aligns camera perception + `Desire` intent directly to the corner geometry.
- **6 Dataset Cleaning & Stitching Fixes (already implemented in `muscat_targets.py`):**
  1. Drops 64 openpilot-engaged poison turns and 42 sign-mismatched turns (`is_clean_human_90deg_turn`, `MAX_TURN_LAT_ACTIVE_RATIO = 0.15`).
  2. Enforces 65°–125° yaw bounds (`MIN_90_YAW_DEG = 65.0`, `MAX_90_YAW_DEG = 125.0`, rejecting shallow curves & U-turns).
  3. Keeps slow-apex Muscat turns (`MIN_TURN_SPEED_MS = 0.4` m/s = 1.44 km/h).
  4. Rejects false-positive takeoff/coast frames when computing timelines & active guards.
  5. Stitches adjacent 60 s segment boundaries for both SE(2) kinematics (`stitch_adjacent_timelines` + neighbor `rlog.zst` extraction) AND previous segment 5 Hz `features_buffer` hidden history.
  6. Adds training-time Desire lead-time jitter `[0.8 s .. 2.6 s]` + causal `Desire.none` counterfactual loss (`DESIRE_CONTRAST_WEIGHT = 0.8`, `PRE_ENTRY_TURN_MULT = 1.5`).

---

## 2. Google Drive Layout & Complete File Inventory (`stage2_colab/`)

All paths assume Google Drive is mounted at `/content/drive`:

- **Dataset Root:** `/content/drive/MyDrive/my muscat comma4 training dataset`
  - Contains `segments/<seg_name>/{fcamera.hevc, ecamera.hevc, rlog.zst}`, `segments.csv`, `manifest.json`, and `stage2_work/`.
- **Code Folder:** `/content/drive/MyDrive/my muscat comma4 training dataset/stage2_colab`
- **Work / Output Root:** `/content/drive/MyDrive/my muscat comma4 training dataset/stage2_work`

### Files in `stage2_colab/` (9 files total)
1. `AGENT_INSTRUCTIONS.md` — This handoff guide.
2. `Muscat_Stage2_Turn_Finetune.ipynb` — 9-cell Google Colab A100 notebook wrapper around `run_stage2_a100_colab.py` + Gate 1/2 plots.
3. `run_stage2_a100_colab.py` — End-to-end 7-stage resumable orchestrator (clones repos, installs shims, runs tests, fetches base ONNX, stages videos to local `/tmp` for fast A100 ORT extraction, trains, exports ONNX, runs Gate 1+2 ONNXRuntime audit).
4. `colab_shims.py` — Zero-Cython-build Colab shims (`install_colab_openpilot_shims`, pure-NumPy `transformations`, pure-`pycapnp` + `zstandard` `iter_rlog_events`, and `patch_replay_split_for_colab` fixing `CameraOffsetHelper.apply_camera_offset` signature & enabling `CUDAExecutionProvider`).
5. `muscat_targets.py` — SE(2) 100 Hz kinematic replay, 6-fix turn filtering, NR-RFT takeover tagging, neighbor timeline stitching, and causal `Desire` builder.
6. `test_muscat_targets.py` — Unit tests verifying all 6 dataset fixes (`unittest -v test_muscat_targets`).
7. `train_muscat_policy.py` — Stage 2 PyTorch trainer (`onnx2torch`), Desire lead jitter `[0.8..2.6 s]`, SpanVLA NR-RFT margin loss, OP straight anchor, validation checkpoint selection (using `turn_score`, `rec_score`, `hum_score`, `op_drift`, and `nr_pen`), and JSON gate report.
8. `verify_stage2_gates.py` — Standalone FP16 `onnxruntime` Gate 1 (trajectory accuracy, NR dive avoidance, counterfactual Desire pull) + Gate 2 (kinematic `get_curvature_from_plan`, lateral acceleration bounds, turn sign accuracy, straight anchor delta) audit on held-out hotspot routes.
9. `route_splits_stage2.json` — Fixed route-grouped split across 44 routes (`183` ready moving segments: `115` train / `25` val / `43` held-out `hard_hotspot_test`, zero route leakage).

---

## 3. Exact Execution Steps on Google Colab A100

1. Select a **Google Colab A100 GPU** runtime (`Runtime -> Change runtime type -> A100 GPU`).
2. Mount Google Drive:
   ```python
   from google.colab import drive
   drive.mount('/content/drive')
   ```
3. Install zero-build dependencies (no Cython/SCons compilation needed):
   ```bash
   pip install -q onnx onnxruntime-gpu onnx2torch safetensors zstandard pycapnp==2.1.0 opencv-python-headless scipy matplotlib tqdm pandas pyzmq requests
   ```
4. Run the complete resumable 7-stage pipeline:
   ```bash
   python3 "/content/drive/MyDrive/my muscat comma4 training dataset/stage2_colab/run_stage2_a100_colab.py" \
     --dataset-dir "/content/drive/MyDrive/my muscat comma4 training dataset" \
     --epochs 20 --batch-size 512 --lr 1e-4
   ```
   *(Alternatively, open `Muscat_Stage2_Turn_Finetune.ipynb` in Google Colab and run all cells in order.)*

### Resumable / Control Flags for `run_stage2_a100_colab.py`
- `--skip-extract` — Skip Stage 4 video feature extraction once `stage2_work/replays/*.npz` and `stage2_work/kinematics/*.npz` are complete (use this when iterating on training hyperparameters or extra epochs).
- `--skip-train` — Re-export and re-run Stage 6–7 verification only.
- `--workers N` — Extraction thread count (default `2`; keep `<= 2` with GPU ORT to avoid A100 VRAM contention, or `4` with `--cpu-extract`).
- `--cpu-extract` — Force CPU `onnxruntime` during Stage 4 if GPU CUDA/cuDNN EP encounters issues.
- `--max-segments N` — Optional debug limit (default `0` = process all available ready segments).

---

## 4. Expected Output Artifacts

After completion, inspect these files under `/content/drive/MyDrive/my muscat comma4 training dataset/stage2_work`:
- `exports/driving_policy_muscat_v1.onnx` — Exported FP16 ONNX policy ready for comma four (`DEV=QCOM`).
- `exports/gate1_gate2_onnx_audit.json` — Full Stock vs. Tuned FP16 ONNXRuntime audit on held-out `hard_hotspot_test_routes` (`"all_passed"` must be `true`).
- `runs/muscat_v1/gate1_report.json` — Epoch-by-epoch validation metrics & selected best epoch.
- `runs/muscat_v1/policy_finetuned.pt` — Best PyTorch checkpoint (`best_model` state dict).

---

## 5. Mandatory Gate 1 + Gate 2 Acceptance Criteria (`verify_stage2_gates.py`)

`verify_stage2_gates.py` exits with code `0` ONLY if all **8** checks below evaluate to `true` on held-out `hard_hotspot_test` segments using `onnxruntime`:

| Check Key | Exact Condition | What It Validates |
|---|---|---|
| `non_finite_zero` | `tuned.gate2.non_finite_outputs == 0` | No NaNs / Infs in FP16 ONNX output |
| `op_anchor_no_regression_le_2cm` | `tuned.openpilot_anchor.y_mae_m <= stock + 0.02` | Clean OP straight driving does not drift (`<= 2 cm`) |
| `right_turns_beat_stock` | `tuned.turns_right.y_mae_m < stock` | Human 90° right turns improve over Stock |
| `left_turns_beat_stock` | `tuned.turns_left.y_mae_m < stock` | Human 90° left turns improve over Stock |
| `nr_recovery_beats_stock` | `tuned.nr_recovery.y_mae_m < stock` | Human takeover recovery path improves over Stock |
| `nr_dive_avoidance_gt_50pct` | `tuned.nr_negative.dive_avoid_pct > 50.0` | Pre-override policy steers away from failed curb dive |
| `counterfactual_desire_positive` | `pre_entry_desire_pull_2s_m > 0.12` | Causal `Desire.turn*` vs `Desire.none` response >= 12 cm at 2 s |
| `gate2_lat_accel_bounded` | `right & left: p95_lat_accel_ms2 <= 3.6` AND `active_sign_accuracy_pct >= 75.0` | Closed-loop curvature kinematics stay smooth & properly signed |

---

## 6. Reference Local Smoke Test Baseline (2 Epochs on GTX 1050)

Observed before A100 scaling (confirming the pipeline wiring & loss formulation work cleanly):
- `pre_entry_desire_pull_2s_m`: `+0.0169 m` (Stock) -> `+0.352 m` (Tuned)
- `turns_left y_mae_m`: `0.361 m` -> `0.1746 m`
- `turns_right y_mae_m`: `0.4431 m` -> `0.2506 m`
- `nr_recovery y_mae_m`: `0.3506 m` -> `0.2488 m`
- `openpilot_anchor` drift: `+1.9 mm` (`<= 2 cm` budget)

*(Note: 2 epochs was only a quick smoke check before NR convergence; full 20-epoch A100 training over all ready segments is expected to push `nr_dive_avoidance` well above `50%` and tighten all corner/recovery MAEs.)*

---

## 7. Troubleshooting & Tuning Playbook (If Any Stage or Gate Fails)

1. **`CUDAExecutionProvider` ORT failure during Stage 4 feature extraction:**
   - Re-run with `--cpu-extract --workers 4`. Video decoding/warping will still stage cleanly in `/tmp`.
2. **Drive FUSE stalls or interrupted Colab session during extraction:**
   - Simply re-run the exact same `run_stage2_a100_colab.py` command; finished segments in `stage2_work/replays/*.npz` and `stage2_work/kinematics/*.npz` are atomically saved and automatically skipped (`cached`).
3. **`nr_dive_avoidance_gt_50pct` fails (`<= 50.0`):**
   - Re-run training only (`--skip-extract --epochs 30`), or increase `NR_MARGIN_WEIGHT` in `train_muscat_policy.py` from `1.2` to `1.8`–`2.5` (leaving `NR_MARGIN_Y_M = 0.40`). Notice `train_muscat_policy.py` already applies `nr_pen = 0.4 * max(0.0, 0.60 - dive_avoid_pct / 100.0)` during checkpoint selection.
4. **`op_anchor_no_regression_le_2cm` fails (`> +0.02 m`):**
   - Lower `--lr 5e-5`, or increase `ANCHOR_OP_EXTRA` (`3.5` -> `5.0`) / `OP_VAL_PENALTY` (`15.0` -> `25.0`) in `train_muscat_policy.py`, then re-run with `--skip-extract`.
5. **`counterfactual_desire_positive` fails (`pre_entry_desire_pull_2s_m <= 0.12`):**
   - Increase `DESIRE_CONTRAST_WEIGHT` (`0.8` -> `1.2`) or `PRE_ENTRY_TURN_MULT` (`1.5` -> `2.0`) in `train_muscat_policy.py`, then re-run with `--skip-extract`.
6. **DO NOT modify `opendbc/safety/` or bypass `test_muscat_targets.py`.**

---

## 8. Final Confirmation Checklist Before Handing Back to User

Before reporting success:
1. Verify `stage2_work/exports/driving_policy_muscat_v1.onnx` exists and is non-empty (~12 MB).
2. Read `stage2_work/exports/gate1_gate2_onnx_audit.json` and report `"all_passed": true` plus the exact Stock vs. Tuned table (`y_1s_m`, `y_mae_m`, `dive_avoid_pct`, `pre_entry_desire_pull_2s_m`, and Gate 2 `p95_lat_accel_ms2` / `active_sign_accuracy_pct`).
3. Leave all outputs in `stage2_work/exports/` and `stage2_work/runs/muscat_v1/` synced on Google Drive so the next stage can pull `driving_policy_muscat_v1.onnx` for comma four `DEV=QCOM` compilation and integration into `Yousif-GO/sunnypilot` (`custom-c4`).
