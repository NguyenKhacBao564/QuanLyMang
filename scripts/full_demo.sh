#!/bin/bash
# =============================================================================
# full_demo.sh — Complete UP → DOWN → UP demonstration script
# =============================================================================

set -e

PROJECT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
cd "$PROJECT_DIR"

banner() {
  echo ""
  echo "============================================================"
  echo "  $1"
  echo "============================================================"
}

get_up() {
  curl -s --fail -G http://localhost:9090/api/v1/query \
    --data-urlencode 'query=up{job="node-exporter"}' \
    | python3 -c "
import sys, json
data = json.load(sys.stdin)
print(data['data']['result'][0]['value'][1] if data['status'] == 'success' and data['data']['result'] else 'unknown')
" 2>/dev/null
}

banner "FULL DEMO — Prometheus Pull Architecture"
echo "Date       : $(date '+%Y-%m-%d %H:%M:%S')"
echo "Prometheus : http://localhost:9090"
echo "Node Exp.  : http://localhost:9100"
echo ""

# ---------------------------------------------------------------------------
# Step 1: Check containers running
# ---------------------------------------------------------------------------
banner "STEP 1 — Verify Containers Running"
docker compose ps
echo ""

# ---------------------------------------------------------------------------
# Step 2: Check initial UP status
# ---------------------------------------------------------------------------
banner "STEP 2 — Initial UP Status"
UP_INIT=$(get_up)
echo "up{job=\"node-exporter\"} = $UP_INIT"
if [ "$UP_INIT" = "1" ]; then
  echo "  [OK] Node Exporter is reachable (UP)"
else
  echo "  [WARN] Node Exporter not UP yet. Starting containers..."
  docker compose up -d
  sleep 15
  UP_INIT=$(get_up)
  echo "  Retry: up{job=\"node-exporter\"} = $UP_INIT"
fi
echo ""

# ---------------------------------------------------------------------------
# Step 3: Stop Node Exporter
# ---------------------------------------------------------------------------
banner "STEP 3 — Stop Node Exporter (Simulate Failure)"
echo "Running: docker compose stop node-exporter"
docker compose stop node-exporter
echo ""
echo "Waiting 30 seconds for Prometheus scrape cycle..."
sleep 30

# ---------------------------------------------------------------------------
# Step 4: Check DOWN status
# ---------------------------------------------------------------------------
banner "STEP 4 — DOWN Detection"
UP_DOWN=$(get_up)
echo "up{job=\"node-exporter\"} = $UP_DOWN"
if [ "$UP_DOWN" = "0" ]; then
  echo "  [OK] Prometheus detected DOWN (up = 0)"
  echo "  The Pull model automatically detected the failure."
else
  echo "  [WARN] Prometheus still reports UP = $UP_DOWN"
fi
echo ""

# ---------------------------------------------------------------------------
# Step 5: Start Node Exporter
# ---------------------------------------------------------------------------
banner "STEP 5 — Recover Node Exporter"
echo "Running: docker compose start node-exporter"
docker compose start node-exporter
echo ""
echo "Waiting 30 seconds for Prometheus scrape cycle..."
sleep 30

# ---------------------------------------------------------------------------
# Step 6: Check UP recovery
# ---------------------------------------------------------------------------
banner "STEP 6 — UP Recovery"
UP_RECOVER=$(get_up)
echo "up{job=\"node-exporter\"} = $UP_RECOVER"
if [ "$UP_RECOVER" = "1" ]; then
  echo "  [OK] Prometheus detected UP again (up = 1)"
  echo "  The Pull model automatically recovered."
else
  echo "  [WARN] Prometheus still reports UP = $UP_RECOVER"
fi
echo ""

# ---------------------------------------------------------------------------
# Summary
# ---------------------------------------------------------------------------
banner "DEMO COMPLETE — Summary"
echo "  Step 2 (Initial UP)  : up = $UP_INIT"
echo "  Step 4 (After Stop)  : up = $UP_DOWN"
echo "  Step 6 (After Start) : up = $UP_RECOVER"
echo ""
if [ "$UP_INIT" = "1" ] && [ "$UP_DOWN" = "0" ] && [ "$UP_RECOVER" = "1" ]; then
  echo "ALL CHECKS PASSED — Prometheus Pull Architecture verified!"
else
  echo "Some checks did not produce expected values."
  echo "Check container logs: docker compose logs -f"
fi
