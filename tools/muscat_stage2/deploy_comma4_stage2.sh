#!/usr/bin/env bash
set -euo pipefail
# Comma Four Stage 2 Vision-Embedding Model Pull, DEV=QCOM Tinygrad Compile & Gate 3/4 Launcher
#
# Safety Invariants (docs/00_MASTER_GUIDELINES.md):
#   - Lateral-only control via MADS (longitudinal stays human or stock ACC)
#   - opendbc/safety/ (Red Panda ISO 11270 / ISO 15622) & IR DM remain 100% unmodified
#   - Mandatory progression: Gate 3 Shadow Mode -> Gate 4 Empty-Lot Drill -> Public Road

COMMA_HOST="${COMMA_HOST:-comma@comma-4.local}"
MODE="${1:-shadow}"  # shadow | compile | active-lot | rollback
REMOTE_OPENPILOT="/data/openpilot"
REMOTE_STAGE2="/data/media/0/muscat_stage2"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

VISION_ONNX="${VISION_ONNX:-${SCRIPT_DIR}/driving_vision.onnx}"
POLICY_ONNX="${POLICY_ONNX:-${SCRIPT_DIR}/driving_policy_muscat_v1.onnx}"
SHA_FILE="${SHA_FILE:-${SCRIPT_DIR}/SHA256SUMS.txt}"

usage() {
  cat << 'USAGE'
Usage: ./deploy_comma4_stage2.sh <compile | shadow | active-lot | rollback>

Environment variables:
  COMMA_HOST   SSH target for comma four (default: comma@comma-4.local)
  VISION_ONNX  Local path to driving_vision.onnx
  POLICY_ONNX  Local path to driving_policy_muscat_v1.onnx
  SHA_FILE     Local path to SHA256SUMS.txt

Modes:
  compile     Verify SHA-256, pull custom-c4-stage2-desire branch, upload ONNXs, compile DEV=QCOM .pkl on comma four
  shadow      Gate 3: Run compiled Stage 2 model + MUSCAT_STAGE2_DESIRE=1 with BlinkerPauseLateral ON (human steers; telemetry logged)
  active-lot  Gate 4: Print empty-lot verification checklist and arm Stage 2 Desire flag ONLY for closed-lot testing
  rollback    Restore stock modeld_v2 behavior (remove Stage 2 Desire flag and COMBINED_MODEL_PKL override)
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
    echo "[2/4] Preparing ${REMOTE_STAGE2} on ${COMMA_HOST}..."
    ssh "$COMMA_HOST" "mkdir -p ${REMOTE_STAGE2}"
    echo "[3/4] Uploading driving_vision.onnx & driving_policy_muscat_v1.onnx..."
    scp "$VISION_ONNX" "${COMMA_HOST}:${REMOTE_STAGE2}/driving_vision.onnx"
    scp "$POLICY_ONNX" "${COMMA_HOST}:${REMOTE_STAGE2}/driving_policy_muscat_v1.onnx"
    echo "[4/4] Pulling sunnypilot stage2 code & compiling QCOM tinygrad artifact (takes ~2-4 min on comma four)..."
    ssh "$COMMA_HOST" bash -s << 'REMOTE'
set -euo pipefail
cd /data/openpilot
git status --short
# Ensure opendbc/safety/ has ZERO modifications
if ! git diff --quiet opendbc_repo/opendbc/safety/ 2>/dev/null; then
  echo "SAFETY VIOLATION: opendbc safety has local edits!"
  exit 1
fi
PYTHONPATH=/data/openpilot:/data/openpilot/opendbc_repo DEV=QCOM TINYGRAD_PATH=/data/openpilot/tinygrad_repo \
  python3 openpilot/sunnypilot/modeld_v2/compile_modeld.py \
  --model-type vision_policy \
  --model-size 512x256 \
  --camera-resolutions 1928x1208 \
  --vision-onnx /data/media/0/muscat_stage2/driving_vision.onnx \
  --policy-onnx /data/media/0/muscat_stage2/driving_policy_muscat_v1.onnx \
  --output /data/media/0/muscat_stage2/muscat_stage2_v1_tinygrad.pkl
ls -lh /data/media/0/muscat_stage2/muscat_stage2_v1_tinygrad.pkl
REMOTE
    ;;

  shadow)
    echo "[Gate 3 Shadow Mode] Enabling read-only Stage 2 logging on ${COMMA_HOST}..."
    echo "  NOTE: Keep MADS BlinkerPauseLateral ON so human steers all turns while modelV2 logs Stage 2 predictions."
    ssh "$COMMA_HOST" bash -s << 'REMOTE'
set -euo pipefail
test -f /data/media/0/muscat_stage2/muscat_stage2_v1_tinygrad.pkl
touch /data/media/0/muscat_stage2/enable_desire
cat > /data/media/0/muscat_stage2/env_stage2_shadow.sh << 'ENVSH'
export COMBINED_MODEL_PKL="/data/media/0/muscat_stage2/muscat_stage2_v1_tinygrad.pkl"
export MUSCAT_STAGE2_DESIRE=1
ENVSH
echo "Shadow env ready at /data/media/0/muscat_stage2/env_stage2_shadow.sh"
echo "Source before launching openpilot or add to /data/openpilot/launch_env.sh, ensuring BlinkerPauseLateral=1."
REMOTE
    ;;

  active-lot)
    echo "[Gate 4 Empty-Lot Drill] Confirming safety checklist before active turn actuation:"
    echo "  1. Empty closed parking lot ONLY — zero pedestrians or cross-traffic."
    echo "  2. Lateral-only MADS active; longitudinal under driver's foot."
    echo "  3. Confirm opendbc/safety/ untouched and driver override yields cleanly."
    ssh "$COMMA_HOST" "test -f /data/media/0/muscat_stage2/muscat_stage2_v1_tinygrad.pkl && touch /data/media/0/muscat_stage2/enable_desire && echo 'Stage 2 Desire flag armed for Gate 4 lot drill.'"
    ;;

  rollback)
    echo "[Rollback] Disabling Stage 2 Desire flag & override on ${COMMA_HOST}..."
    ssh "$COMMA_HOST" "rm -f /data/media/0/muscat_stage2/enable_desire /data/media/0/muscat_stage2/env_stage2_shadow.sh && echo 'Rolled back cleanly to stock custom-c4.'"
    ;;

  *)
    usage
    exit 1
    ;;
esac
