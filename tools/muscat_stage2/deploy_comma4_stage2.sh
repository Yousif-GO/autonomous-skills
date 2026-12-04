#!/usr/bin/env bash
set -euo pipefail
# Comma Four Stage 2 Vision-Embedding Model Pull, DEV=QCOM Tinygrad Compile & Gate 3/4 Launcher
#
# Safety Invariants (docs/00_MASTER_GUIDELINES.md):
#   - Lateral-only control via MADS (longitudinal stays human or stock ACC)
#   - opendbc/safety/ (Red Panda ISO 11270 / ISO 15622) & IR DM remain 100% unmodified
#   - Mandatory progression: Gate 3 Shadow Mode -> Gate 4 Empty-Lot Drill -> Public Road

COMMA_HOST="${COMMA_HOST:-comma-remote}"
MODE="${1:-shadow}"  # shadow | compile | active-steer | active-lot | rollback
REMOTE_OPENPILOT="/data/openpilot"
REMOTE_STAGE2="/data/media/0/muscat_stage2"
REMOTE_PKL="${REMOTE_STAGE2}/muscat_stage2_v1_tinygrad.pkl"
REMOTE_ACTIVE_FLAG="${REMOTE_STAGE2}/active_model_pkl"
REMOTE_DESIRE_FLAG="${REMOTE_STAGE2}/enable_desire"
REMOTE_STEER_FLAG="${REMOTE_STAGE2}/enable_steer"
REMOTE_PYTHON="/usr/local/venv/bin/python"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

VISION_ONNX="${VISION_ONNX:-${SCRIPT_DIR}/driving_vision.onnx}"
POLICY_ONNX="${POLICY_ONNX:-${SCRIPT_DIR}/driving_policy_muscat_v1.onnx}"
SHA_FILE="${SHA_FILE:-${SCRIPT_DIR}/SHA256SUMS.txt}"

usage() {
  cat << 'USAGE'
Usage: ./deploy_comma4_stage2.sh <compile | shadow | active-steer | active-lot | rollback>

Environment variables:
  COMMA_HOST   SSH target for comma four (default: comma-remote)
  VISION_ONNX  Local path to driving_vision.onnx
  POLICY_ONNX  Local path to driving_policy_muscat_v1.onnx
  SHA_FILE     Local path to SHA256SUMS.txt

Modes:
  compile       Verify SHA-256, upload ONNXs, compile DEV=QCOM .pkl (1344x760 & 1928x1208) on comma four
  shadow        Gate 3: Activate Stage 2 model + Desire flags and remove enable_steer (human steers; telemetry logged)
  active-steer  Arm Stage 2 model + Desire + active <25 km/h blinker-turn steering with immediate override yield
  active-lot    Gate 4: Print empty-lot verification checklist and arm Stage 2 model + Desire + steer flags
  rollback      Restore stock modeld_v2 + manual blinker pause (remove active_model_pkl, enable_desire, enable_steer)
USAGE
}

if [[ "$MODE" == "-h" || "$MODE" == "--help" ]]; then
  usage
  exit 0
fi

verify_local_sha() {
  [[ -f "$VISION_ONNX" ]] || { echo "Missing VISION_ONNX: $VISION_ONNX"; exit 1; }
  [[ -f "$POLICY_ONNX" ]] || { echo "Missing POLICY_ONNX: $POLICY_ONNX"; exit 1; }
  if [[ -f "$SHA_FILE" ]]; then
    echo "[1/4] Verifying SHA-256 checksums against $SHA_FILE..."
    (cd "$(dirname "$SHA_FILE")" && sha256sum -c "$(basename "$SHA_FILE")")
  else
    echo "[1/4] Computing SHA-256 checksums..."
    sha256sum "$VISION_ONNX" "$POLICY_ONNX"
  fi
}

case "$MODE" in
  compile)
    verify_local_sha
    VISION_SHA="$(sha256sum "$VISION_ONNX" | awk '{print $1}')"
    POLICY_SHA="$(sha256sum "$POLICY_ONNX" | awk '{print $1}')"
    echo "[2/4] Preparing ${REMOTE_STAGE2} on ${COMMA_HOST}..."
    ssh "$COMMA_HOST" "mkdir -p ${REMOTE_STAGE2}"
    echo "[3/4] Uploading driving_vision.onnx & driving_policy_muscat_v1.onnx and verifying remote SHA-256..."
    scp "$VISION_ONNX" "${COMMA_HOST}:${REMOTE_STAGE2}/driving_vision.onnx"
    scp "$POLICY_ONNX" "${COMMA_HOST}:${REMOTE_STAGE2}/driving_policy_muscat_v1.onnx"
    echo "[4/4] Pulling checks & compiling QCOM tinygrad artifact for 1344x760 & 1928x1208 (takes ~2-4 min on comma four)..."
    ssh "$COMMA_HOST" bash -s -- "$VISION_SHA" "$POLICY_SHA" << 'REMOTE'
set -euo pipefail
EXP_VISION_SHA="$1"
EXP_POLICY_SHA="$2"
REMOTE_STAGE2="/data/media/0/muscat_stage2"
echo "${EXP_VISION_SHA}  ${REMOTE_STAGE2}/driving_vision.onnx" | sha256sum -c -
echo "${EXP_POLICY_SHA}  ${REMOTE_STAGE2}/driving_policy_muscat_v1.onnx" | sha256sum -c -
cd /data/openpilot
git status --short
# Ensure opendbc/safety/ has ZERO modifications
if ! git diff --quiet opendbc_repo/opendbc/safety/ 2>/dev/null; then
  echo "SAFETY VIOLATION: opendbc safety has local edits!"
  exit 1
fi
rm -f "${REMOTE_STAGE2}/muscat_stage2_v1_tinygrad.pkl" "${REMOTE_STAGE2}/muscat_stage2_v1_tinygrad.pkl.cache"
PYTHONPATH=/data/openpilot:/data/openpilot/opendbc_repo \
  DEV=QCOM IMAGE=1 FLOAT16=1 NOLOCALS=1 JIT_BATCH_SIZE=0 OPENPILOT_HACKS=1 \
  TINYGRAD_PATH=/data/openpilot/tinygrad_repo \
  /usr/local/venv/bin/python openpilot/sunnypilot/modeld_v2/compile_modeld.py \
  --model-type vision_policy \
  --model-size 512x256 \
  --camera-resolutions 1344x760 1928x1208 \
  --vision-onnx "${REMOTE_STAGE2}/driving_vision.onnx" \
  --policy-onnx "${REMOTE_STAGE2}/driving_policy_muscat_v1.onnx" \
  --output "${REMOTE_STAGE2}/muscat_stage2_v1_tinygrad.pkl"
ls -lh "${REMOTE_STAGE2}/muscat_stage2_v1_tinygrad.pkl"
REMOTE
    ;;

  shadow)
    echo "[Gate 3 Shadow Mode] Enabling read-only Stage 2 logging on ${COMMA_HOST}..."
    echo "  NOTE: Removes enable_steer so human owns every turn while modelV2 logs Stage 2 predictions."
    ssh "$COMMA_HOST" bash -s << 'REMOTE'
set -euo pipefail
REMOTE_STAGE2="/data/media/0/muscat_stage2"
REMOTE_PKL="${REMOTE_STAGE2}/muscat_stage2_v1_tinygrad.pkl"
test -f "$REMOTE_PKL"
echo "$REMOTE_PKL" > "${REMOTE_STAGE2}/active_model_pkl"
touch "${REMOTE_STAGE2}/enable_desire"
rm -f "${REMOTE_STAGE2}/enable_steer" "${REMOTE_STAGE2}/env_stage2_active.sh"
cat > "${REMOTE_STAGE2}/env_stage2_shadow.sh" << 'ENVSH'
export COMBINED_MODEL_PKL="/data/media/0/muscat_stage2/muscat_stage2_v1_tinygrad.pkl"
export MUSCAT_STAGE2_DESIRE=1
export MUSCAT_STAGE2_STEER=0
ENVSH
echo "Active Stage 2 model flag written: $(cat "${REMOTE_STAGE2}/active_model_pkl")"
echo "Stage 2 Desire flag created: ${REMOTE_STAGE2}/enable_desire (enable_steer removed)"
echo "Shadow env helper written: ${REMOTE_STAGE2}/env_stage2_shadow.sh"
REMOTE
    ;;

  active-steer)
    echo "[Active Stage 2 Turn Steering] Arming Stage 2 model + Desire + blinker-turn actuation on ${COMMA_HOST}..."
    echo "  Safety bounds: lateral-only MADS, single blinker <25 km/h, immediate override yield (steeringPressed), blindspot/hazard blocked, all drives logged by loggerd."
    ssh "$COMMA_HOST" bash -s << 'REMOTE'
set -euo pipefail
REMOTE_STAGE2="/data/media/0/muscat_stage2"
REMOTE_PKL="${REMOTE_STAGE2}/muscat_stage2_v1_tinygrad.pkl"
test -f "$REMOTE_PKL"
echo "$REMOTE_PKL" > "${REMOTE_STAGE2}/active_model_pkl"
touch "${REMOTE_STAGE2}/enable_desire"
touch "${REMOTE_STAGE2}/enable_steer"
rm -f "${REMOTE_STAGE2}/env_stage2_shadow.sh"
cat > "${REMOTE_STAGE2}/env_stage2_active.sh" << 'ENVSH'
export COMBINED_MODEL_PKL="/data/media/0/muscat_stage2/muscat_stage2_v1_tinygrad.pkl"
export MUSCAT_STAGE2_DESIRE=1
export MUSCAT_STAGE2_STEER=1
ENVSH
echo "Active Stage 2 model flag written: $(cat "${REMOTE_STAGE2}/active_model_pkl")"
echo "Stage 2 Desire + Steer flags created: enable_desire, enable_steer"
echo "Active env helper written: ${REMOTE_STAGE2}/env_stage2_active.sh"
REMOTE
    ;;

  active-lot)
    echo "[Gate 4 Empty-Lot Drill] Confirming safety checklist before active turn actuation:"
    echo "  1. Empty closed parking lot ONLY — zero pedestrians or cross-traffic."
    echo "  2. Lateral-only MADS active; longitudinal under driver's foot."
    echo "  3. Confirm opendbc/safety/ untouched and driver override yields cleanly."
    ssh "$COMMA_HOST" bash -s << 'REMOTE'
set -euo pipefail
REMOTE_STAGE2="/data/media/0/muscat_stage2"
REMOTE_PKL="${REMOTE_STAGE2}/muscat_stage2_v1_tinygrad.pkl"
test -f "$REMOTE_PKL"
echo "$REMOTE_PKL" > "${REMOTE_STAGE2}/active_model_pkl"
touch "${REMOTE_STAGE2}/enable_desire"
touch "${REMOTE_STAGE2}/enable_steer"
echo "Stage 2 active_model_pkl, enable_desire & enable_steer armed for Gate 4 lot drill."
REMOTE
    ;;

  rollback)
    echo "[Rollback] Disabling Stage 2 model override, Desire & Steer flags on ${COMMA_HOST}..."
    ssh "$COMMA_HOST" "rm -f /data/media/0/muscat_stage2/active_model_pkl /data/media/0/muscat_stage2/enable_desire /data/media/0/muscat_stage2/enable_steer /data/media/0/muscat_stage2/env_stage2_shadow.sh /data/media/0/muscat_stage2/env_stage2_active.sh && echo 'Rolled back cleanly to stock custom-c4.'"
    ;;

  *)
    usage
    exit 1
    ;;
esac
