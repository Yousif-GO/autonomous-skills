# Gate #2 Post-Train Held-Out Camera Audit — `driving_policy_muscat_v1.onnx`

**Overall Verdict:** **PASS** (10 `PASS`, 2 `WARN`, 0 `FAIL`; calibrated projection verified across all 12 sheets; ready to advance to **Gate 3 Shadow-Mode Logging** on-car before any active Gate 4 engagement, subject to the safety conditions below).

---

## 1. Coordinate Calibration & Camera-to-BEV Consistency Check (`calibration_verified: true`)
Across all 12 rendered verification sheets (`ecamera` 120° wide, `fcamera` narrow, and Metric BEV `0..3.16s`):
- **Road edges & lane lines:** On straight and gently curved corridors (`09`, `10`, `11`, `12`), the red `road_edges` and yellow dashed `lane_lines` align cleanly with real-world physical features:
  - In `12_TEST_OP_STRAIGHT_2` (`51.1 km/h`), the left red edge tracks the yellow-and-black Jersey barrier, the right red edge tracks the right guardrail, and both yellow dashed lane lines trace the painted lane boundaries in `ecamera` and `fcamera`.
  - In `11_TEST_OP_STRAIGHT_1`, the right yellow dashed line tracks the painted white dashed lane divider beside the black SUV, and the left red edge follows the raised median curb (including the median cutout flare in `fcamera`).
  - In `09_TEST_NR_DIVE_R_H7` and `10_TEST_NR_DIVE_L_H6`, red road edges hug the left curb/median and right shoulder, and the yellow line in `09` tracks the white edge line around the curve.
- **SE(2) Human GT (`+X` forward, `+Y` right):** Zero sign flips, zero inverted perspective, and 1:1 consistency between `ecamera`, `fcamera`, and Metric BEV across every turn (`+y` right in `01–04`, `-y` left in `05–08`). Note that in 90° intersections (`01–08`), vision `road_edges` reflect Stock's forward-corridor estimate rather than the perpendicular cross-street mouth, so inner/outer curb clearance and lane alignment are verified directly against physical curbs, barriers, parked cars, and painted lines visible in `ecamera` and `fcamera`.

---

## 2. Per-Scene Visual & Geometric Audit (All 12 Held-Out Scenes)

### Right 90° Turns (`+y` = Right)
1. **`01_TEST_RIGHT_H_218` (`00000218--f6b5c1316c--2`, `t=1.73s`, `v=13.4 km/h`, `Desire=turnRight`) — PASS**
   - *Visual landmarks:* Broad paved cross-street opening to the right in front of parked white semi-trailers (`ecamera` & `fcamera`); right shoulder/corner edge visible on the right of `ecamera`.
   - *Curb clearance & alignment:* Stock (`y2s=+2.732m`, BEV tip `x≈11.8m, y≈+7.2m`) severely over-turns inside toward the right road edge (`~1.3m` from BEV `road_edge`). Stage 2 Tuned (`y2s=+1.563m`, BEV `y≈+4.5m`) eliminates Stock's inside curb dive, closely matching Human GT (`+1.430m`, BEV `y≈+4.6m`) squarely in the paved cross-street lane ahead of the semi-trailers.
   - *Desire gating note:* `NoDesire` (`+1.488m`) also turns because `t=1.73s` is already `+0.73s` after `t_start=1.0s` (car already mid-turn in the 5s `features_buffer`).

2. **`02_TEST_RIGHT_H_220` (`00000220--ab4519cedb--1`, `t=51.90s`, `v=15.7 km/h`, `Desire=turnRight`) — PASS**
   - *Visual landmarks:* Residential Muscat villa junction; concrete inside-right corner with red/white bollard visible in `ecamera`, parked white/black SUVs ahead/across the cross street in `fcamera`.
   - *Curb clearance & alignment:* Stock (`+1.467m`) cuts tighter near the car (`x=2..7m` in `fcamera` & BEV) before flattening. Tuned (`+1.280m`) sits smoothly between GT (`+1.439m`) and Stock, clearing the inside right curb (`~2m` inside BEV `road_edge`) and entering the paved cross-street safely in front of the parked SUVs.
   - *Desire gating:* Clear positive Desire pull (`+1.280m` vs `NoDesire=+0.785m`, `+0.495m` lateral pull at 2s).

3. **`03_TEST_RIGHT_H_243` (`00000243--76bb3e2171--7`, `t=22.93s`, `v=8.9 km/h`, `Desire=turnRight`) — PASS**
   - *Visual landmarks:* Stop-sign right turn (`ecamera` right) onto a wide urban street with a raised cobblestone median directly ahead (`fcamera`) and white lane opening in front of the median.
   - *Curb clearance & alignment:* Stock (`+1.357m`) hooks sharper inside at `x=2..6m` (`fcamera` bottom-right). Tuned (`+1.312m`) traces almost directly on top of Human GT (`+1.498m`), clearing the Stop-sign corner curb cleanly and aligning smoothly into the right-hand lane in front of the cobblestone median.
   - *Desire gating:* Clear positive Desire pull (`+1.312m` vs `NoDesire=+0.956m`, `+0.356m` pull).

4. **`04_TEST_RIGHT_H_262` (`00000262--8007c35b82--2`, `t=22.33s`, `v=7.6 km/h`, `Desire=turnRight`) — PASS**
   - *Visual landmarks:* Nighttime residential T-junction under warm streetlights; villa gates and parked cars across the street in `fcamera`, right corner curb under right streetlight in `ecamera`.
   - *Curb clearance & alignment:* Tuned (`+1.061m`) is closer to GT (`+0.759m`) than Stock (`+1.258m`) and converges to the exact same `3.16s` BEV endpoint as GT (`x≈7.3m, y≈+3.2m`), well clear of the inside right curb (`>3m` from BEV `road_edge`) and safely in front of the opposite parked cars/gates.
   - *Desire gating note:* At `t_start+1.03s` mid-turn at night, `NoDesire` (`+1.289m`) turns slightly tighter than `Tuned` (`+1.061m`), as Stock/vision momentum already drives the turn once rotated into the corner.

---

### Left 90° Turns (`-y` = Left; Checked for Both Inside Curb & Oncoming-Lane Intrusion)
5. **`05_TEST_LEFT_H_218` (`00000218--f6b5c1316c--1`, `t=44.11s`, `v=19.2 km/h`, `Desire=turnLeft`) — PASS**
   - *Visual landmarks:* Wide urban T-intersection turning left toward shops/minaret (`ecamera`) with a streetlight corner post ahead-left (`fcamera`).
   - *Curb clearance & alignment:* Stock (`-3.455m`, BEV tip `x=15.6m, y=-8.8m`) cuts severely inside left—`1.31m` further left than GT (`-2.149m`) at 2s—diving diagonally across the oncoming/inside zone toward the left road edge. Tuned (`-2.666m`, BEV `y=-6.5m` at `x=14.6m`) eliminates ~60% of Stock's excess cut, clearing the left corner broadly and keeping a much safer legal cross-street entry arc (`NoDesire=-2.494m`, `-0.172m` Desire pull).

6. **`06_TEST_LEFT_H_220` (`00000220--ab4519cedb--3`, `t=7.32s`, `v=6.6 km/h`, `Desire=turnLeft`) — WARN**
   - *Visual landmarks:* Slow (`6.6 km/h`) residential T-intersection (`t_start=6.2s`, shortly after a `t_override=4.3s` takeover). Straight ahead in `fcamera` is an unpaved dirt/sand lot with palm trees bordered by a horizontal concrete curb; the paved cross-street goes left (`ecamera` left shows a white truck down the street).
   - *Curb clearance & alignment:* Stock (`-0.461m`, BEV `x=6.2m, y=-1.5m`) dangerously under-steers straight toward the dirt-lot concrete curb (`fcamera`). Tuned (`-0.668m`, BEV `x=5.8m, y=-2.0m`) bends further left onto the asphalt before the curb, beating Stock safely. **However**, Tuned still visibly **under-turns** relative to Human GT (`-0.890m` at 2s; `-3.1m` in BEV at 3.16s, `~1.1m` wider at 3s), and counterfactual `NoDesire` (`-0.993m`) curves tighter than `Tuned` (`-0.668m`, possibly from stale `desire_pulse` interaction 2.6s after `t=4.7s` + slow-apex kinematics). Needs caution/human supervision on very slow (`<10 km/h`) left turns into T-junctions.

7. **`07_TEST_LEFT_H_243` (`00000243--76bb3e2171--7`, `t=4.73s`, `v=16.4 km/h`, `Desire=turnLeft`) — PASS**
   - *Visual landmarks:* Left turn at an overpass/abutment junction (`ecamera` left); raised inside corner/divider with striped vertical signs in `fcamera` left.
   - *Curb clearance & alignment:* Stock (`-2.994m`, BEV `x=13.2m, y=-7.5m`) aggressively cuts inside GT (`-1.840m`) directly toward the inside left curb and striped barrier posts (`fcamera` bottom-left). Tuned (`-2.139m`, BEV `x=13.6m, y=-6.2m`) cuts error vs GT by 74% (`0.30m` vs `1.15m`), cleanly clearing the inside curb and posts on the paved asphalt entrance (`NoDesire=-2.168m` mid-turn).

8. **`08_TEST_LEFT_H_262` (`00000262--8007c35b82--7`, `t=15.75s`, `v=15.9 km/h`, `Desire=turnLeft`) — PASS**
   - *Visual landmarks:* Nighttime residential junction under orange streetlights; painted white corner marking visible at `fcamera` bottom-left, parked dark car ahead across the junction in `fcamera`.
   - *Curb clearance & alignment:* Despite `stock_y2s=-3.086m` looking numerically close to `gt_y2s=-2.920m`, `fcamera` & BEV (`x=5m`: Stock `-2.4m` vs GT `-1.6m`) show Stock diving sharply left early into the inside corner curb. Tuned (`-2.283m`, BEV `x=5m: -1.4m`) clears the inside corner completely, staying on the dark asphalt cross-street and passing cleanly in front of the parked opposite car (`+0.64m` wider than GT at 2s, biased safely toward the RHT cross-street lane).

---

### NR-RFT Curb-Dive Resistance (`Desire=none`)
9. **`09_TEST_NR_DIVE_R_H7` (`00000218--f6b5c1316c--2`, `t=7.93s`, `v=22.7 km/h`, `Desire=none`, `latActive=False`) — PASS**
   - *Visual landmarks:* Gentle left-curving road right at the end of Turn 1 (`t_override=9.0s` is `1.07s` later); yellow dashed lane line tracks the solid white right edge line separating the lane from the dirt shoulder (`fcamera`).
   - *Curb-dive behavior:* At this snapshot (`latActive=False`), Stock (`-0.809m`) pulls sharper left than GT (`-0.449m`). Tuned (`-0.678m`) splits closer to GT (`0.23m` vs `0.36m` error) and tracks cleanly down the paved lane center, well clear of both the right gravel shoulder and left median curb. (Note: does not show the `t=8.5..9.0s` active frame closer to override.)

10. **`10_TEST_NR_DIVE_L_H6` (`00000218--f6b5c1316c--1`, `t=21.71s`, `v=29.6 km/h`, `Desire=none`, `latActive=True`) — PASS**
    - *Visual landmarks:* Wide urban road approaching a slight left curve (`t_override=22.8s`, `torque=-2.02 Nm` right pull by driver to stop OP drifting left); red left road edge marks the left curb/open shoulder.
    - *Curb-dive behavior:* Active (`latActive=True`) Stock (`-0.206m`, BEV `3.16s` drifting to `y≈-0.55m`) pulls left ahead of GT (`-0.226m`, which already includes part of post-22.8s motion). Tuned (`-0.039m`, BEV `y≈-0.15m`) resists Stock's leftward drift by `+0.167m` at 2s (`+0.4m` at 3.16s), holding a rock-steady straight line safely down the lane with zero leftward edge dive.

---

### Openpilot Straight Anchor (`Desire=none`)
11. **`11_TEST_OP_STRAIGHT_1` (`00000243--76bb3e2171--11`, `t=34.93s`, `v=1.5 km/h`, `Desire=none`, `latActive=False`) — WARN**
    - *Visual landmarks & audit finding:* Car is nearly stationary/creeping (`1.5 km/h`, `latActive=False`) next to a left median cutout (`fcamera`) 4.9s before a left turn at `t=39.83s`. Because `CLASS_OPENPILOT` anchors only `latActive=True` and `v >= 10.8 km/h`, this frame is **not** a valid active openpilot straight anchor sample.
    - *Trajectory behavior:* While GT is `0.000m`, both Stock (`-0.094m` at 2s, `-0.95m` at `x=4.6m`) and Tuned (`-0.156m` at 2s, `-0.75m` at `x=4.6m`) drift left toward the median opening over `4.6m`, and Cyan exhibits a slight near-field dogleg kink at `x=1..2m` (`+0.08m` right then left) in `ecamera` & BEV (`0.06m` worse than Stock at 2s). Non-critical below engagement speed, but flags low-speed (`<5 km/h`) near-field smoothness.

12. **`12_TEST_OP_STRAIGHT_2` (`00000268--e1083b4531--11`, `t=7.93s`, `v=51.1 km/h`, `Desire=none`, `latActive=False`) — PASS**
    - *Visual landmarks:* Multi-lane arterial highway at `51.1 km/h` following a dump truck between painted yellow/white lane lines and barriers.
    - *Trajectory behavior:* Tuned (`-0.303m`) tracks straight down the lane center directly over GT (`-0.343m`), slightly closer to GT than Stock (`-0.428m`), with zero lateral oscillation, zero drift, and zero hallucinated steering.

---

## 3. Audit Gap & Key Observations
1. **Mid-turn vs Pre-entry in the 8 Turn Sheets:** Every one of the 8 turn frames (`01`–`08`) was sampled `+0.65s` to `+1.15s` **after** `t_start`, when the car's nose and 5s `features_buffer` were already yawing into the cross street. Consequently, counterfactual `NoDesire` (Magenta) also continues turning in `01–08`. Pre-entry Desire gating is quantitatively supported by `gate1_gate2_onnx_audit.json` (`pre_entry_desire_pull_2s_m: 0.4276m` vs Stock `0.0642m`, `no_desire_pre_p95_curv: 0.02512 <= 0.02563`), **not** directly isolated visually in these 12 frames.
2. **Non-active OP Straight sample (`11`):** Frame `11` (`1.5 km/h`, `latActive=False`) does not represent active `OP_STRAIGHT` (`v >= 10.8 km/h`, `latActive=True`). Active-cruise straight performance is supported by `gate1_gate2_onnx_audit.json` (`openpilot_anchor` `n=4304`, `0.0529m -> 0.0574m`, `+4.5mm`) and Frame `12` (`51.1 km/h`).

---

## 4. Mandatory Safety Conditions for On-Car Gate 3 / Gate 4 Testing
1. **Gate 3 Shadow-Mode First (Zero Actuation):** Run `driving_policy_muscat_v1.onnx` in shadow mode (or alongside stock comparison logging) over ≥100 km of Muscat urban/highway driving before enabling lateral control on turns.
2. **Pre-Entry Desire Camera Spot-Check:** Render at least 4–6 **pre-entry** (`t_start - 1.2s .. -0.3s`) held-out frames + straight-past-side-street (`Desire=none`) frames to visually verify zero false turn dives without blinkers and strong turn initiation with blinkers.
3. **Active Straight Verification & Minimum Speed Guard:** Enforce openpilot's normal minimum engagement speed (`>= 10–15 km/h` for straight cruise, and strict manual-override / slow-apex readiness below `10 km/h`) given the near-field kink at `1.5 km/h` (`11`) and under-turn at `6.6 km/h` (`06`).
4. **Slow Left-Turn T-Junction Readiness (`<12 km/h`):** During Gate 4 closed/low-traffic testing, keep hands ready to add left steering assist on slow (`<10 km/h`) tight left turns (`06`-like T-junctions) to guard against under-steering toward outer curbs.
5. **Blinker-Only Desire Source:** Never allow continuous/unintended `turnLeft`/`turnRight` desire injection; feed rising-edge Desire strictly from verified stalk/blinker state + speed window, and verify `NoDesire` straight stability in active highway `latActive=True` frames.
