#!/bin/bash
# =============================================================================
# check_up.sh — Query Prometheus for up{job="node-exporter"}
# =============================================================================

set -e

UP_VALUE=$(curl -s --fail -G http://localhost:9090/api/v1/query \
  --data-urlencode 'query=up{job="node-exporter"}' \
  | python3 -c "
import sys, json
data = json.load(sys.stdin)
if data['status'] != 'success' or not data['data']['result']:
    print('ERROR: No data returned')
    exit(1)
val = data['data']['result'][0]['value'][1]
print(val)
" 2>/dev/null)

if [ "$?" -ne 0 ] || [ -z "$UP_VALUE" ]; then
  echo "=============================================="
  echo "  UP CHECK — UNKNOWN / NO RESPONSE"
  echo "=============================================="
  echo "Could not query Prometheus API."
  echo "Is Prometheus running on port 9090?"
  exit 1
fi

echo ""
echo "=============================================="
echo "  UP CHECK — Node Exporter Status"
echo "=============================================="
echo "Timestamp : $(date '+%Y-%m-%d %H:%M:%S')"
echo "Query     : up{job=\"node-exporter\"}"
echo "Value     : $UP_VALUE"
echo ""

if [ "$UP_VALUE" = "1" ]; then
  echo "Result: UP = 1 — Node Exporter is reachable"
  echo "        Prometheus is successfully scraping metrics."
  exit 0
else
  echo "Result: UP = 0 — Node Exporter is DOWN"
  echo "        Prometheus cannot reach Node Exporter."
  echo "        Wait for the next scrape cycle (15s) after restart."
  exit 1
fi
