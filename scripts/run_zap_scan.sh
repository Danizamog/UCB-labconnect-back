#!/usr/bin/env sh
set -eu

SCAN_MODE="${SCAN_MODE:-baseline}"
TARGET_URL="${1:-http://host.docker.internal:8000}"
OUTPUT_DIR="${2:-reports/zap/$(date -u +%Y%m%dT%H%M%SZ)}"
ZAP_IMAGE="${ZAP_IMAGE:-ghcr.io/zaproxy/zaproxy:stable}"

mkdir -p "$OUTPUT_DIR"
ABS_OUTPUT="$(cd "$OUTPUT_DIR" && (pwd -W 2>/dev/null || pwd))"

if [ "$SCAN_MODE" = "api" ]; then
  MSYS_NO_PATHCONV=1 docker run --rm \
    -v "$ABS_OUTPUT:/zap/wrk:rw" \
    "$ZAP_IMAGE" zap-api-scan.py \
    -t "$TARGET_URL" \
    -f openapi \
    -r zap-report.html \
    -J zap-report.json \
    -w zap-report.md \
    -I
else
  MSYS_NO_PATHCONV=1 docker run --rm \
    -v "$ABS_OUTPUT:/zap/wrk:rw" \
    "$ZAP_IMAGE" zap-baseline.py \
    -t "$TARGET_URL" \
    -r zap-report.html \
    -J zap-report.json \
    -w zap-report.md \
    -I
fi

PYTHON_BIN=""
for candidate in python3 python; do
  if "$candidate" -c "import sys" >/dev/null 2>&1; then
    PYTHON_BIN="$candidate"
    break
  fi
done
if [ -z "$PYTHON_BIN" ]; then
  echo "No se encontro un interprete de Python funcional" >&2
  exit 2
fi

"$PYTHON_BIN" "$(dirname "$0")/summarize_zap_report.py" "$OUTPUT_DIR/zap-report.json" "$OUTPUT_DIR/resumen.md"
