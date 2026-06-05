#!/bin/bash
# =============================================================================
# test_recover.sh — Start Node Exporter and verify Prometheus detects UP again
# =============================================================================

set -e

echo ""
echo "=============================================="
echo "  TEST RECOVER — Restart Node Exporter"
echo "=============================================="
echo ""

# Check current DOWN state
echo "[1/4] Current UP status before starting..."
UP_BEFORE=$(curl -s --fail -G http://localhost:9090/api/v1/query \
  --data-urlencode 'query=up{job="node-exporter"}' \
  | python3 -c "
import sys, json
data = json.load(sys.stdin)
print(data['data']['result'][0]['value'][1] if data['status'] == 'success' and data['data']['result'] else 'unknown')
" 2>/dev/null)
echo "  UP before start: $UP_BEFORE"

# Start Node Exporter
echo ""
echo "[2/4] Starting Node Exporter container..."
docker compose start node-exporter
echo "  Container started."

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
print(data['data']['result'][0]['value'][1] if data['status'] == 'success' and data['data']['result'] else 'unknown')
" 2>/dev/null)

echo ""
echo "=============================================="
echo "  RESULT"
echo "=============================================="
echo "UP before: $UP_BEFORE"
echo "UP after:  $UP_AFTER"
echo ""

if [ "$UP_AFTER" = "1" ]; then
  echo "SUCCESS: Prometheus detected UP (up = 1)"
  echo "         Node Exporter recovered automatically."
  echo "         Prometheus Pull model is self-healing."
else
  echo "NOTE: UP is still $UP_AFTER."
  echo "      Wait a bit longer and run check_up.sh again."
fi
