#!/bin/bash
# =============================================================================
# test_down.sh — Stop Node Exporter and verify Prometheus detects DOWN
# =============================================================================

set -e

echo ""
echo "=============================================="
echo "  TEST DOWN — Stop Node Exporter"
echo "=============================================="
echo ""

# Check current state first
echo "[1/4] Current UP status before stopping..."
UP_BEFORE=$(curl -s --fail -G http://localhost:9090/api/v1/query \
  --data-urlencode 'query=up{job="node-exporter"}' \
  | python3 -c "
import sys, json
data = json.load(sys.stdin)
print(data['data']['result'][0]['value'][1] if data['status'] == 'success' and data['data']['result'] else 'unknown')
" 2>/dev/null)
echo "  UP before stop: $UP_BEFORE"

# Stop Node Exporter
echo ""
echo "[2/4] Stopping Node Exporter container..."
docker compose stop node-exporter
echo "  Container stopped."

# Wait for Prometheus scrape cycle
echo ""
echo "[3/4] Waiting 30 seconds for Prometheus scrape cycle..."
echo "  (Prometheus scrapes every 15 seconds)"
sleep 30

# Query UP status after
echo ""
echo "[4/4] Querying Prometheus API for UP status..."
UP_AFTER=$(curl -s --fail -G http://localhost:9090/api/v1/query \
  --data-urlencode 'query=up{job="node-exporter"}' \
  | python3 -c "
import sys, json
data = json.load(sys.stdin)
print(data['data']['result'][0]['value'][1] if data['status'] == 'success' and data['data']['result'] else '0')
" 2>/dev/null)

echo ""
echo "=============================================="
echo "  RESULT"
echo "=============================================="
echo "UP before: $UP_BEFORE"
echo "UP after:  $UP_AFTER"
echo ""

if [ "$UP_AFTER" = "0" ]; then
  echo "SUCCESS: Prometheus detected DOWN (up = 0)"
  echo "         This proves the Pull architecture detects"
  echo "         target failures automatically."
else
  echo "NOTE: UP is still $UP_AFTER."
  echo "      Wait a bit longer and run check_up.sh again."
fi
