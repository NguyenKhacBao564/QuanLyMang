.PHONY: up down restart logs status check-up test-down test-recover full-demo clean

# =============================================================================
# Docker Compose shortcuts
# =============================================================================

up:
	docker compose up -d
	@echo "Services started. Prometheus: http://localhost:9090  Node Exporter: http://localhost:9100"

down:
	docker compose down

restart:
	docker compose restart

logs:
	docker compose logs -f

status:
	@echo "=== Container Status ==="
	@docker compose ps
	@echo ""
	@echo "=== Prometheus Targets ==="
	@curl -s http://localhost:9090/api/v1/targets \
	| python3 -c "import sys,json; d=json.load(sys.stdin); [print('  ' + t['labels']['job'] + ' (' + t['labels']['instance'] + '): ' + t['health'].upper()) for t in d['data']['activeTargets']]" 2>/dev/null \
	|| echo "  (Could not reach Prometheus API)"

# =============================================================================
# Demo / Testing scripts
# =============================================================================

check-up:
	@echo "Querying up{job=\"node-exporter\"}..."
	@curl -s -G http://localhost:9090/api/v1/query \
		--data-urlencode 'query=up{job="node-exporter"}' \
	| python3 -c "import sys,json; d=json.load(sys.stdin); v=d['data']['result'][0]['value'][1] if d['status']=='success' and d['data']['result'] else 'unknown'; print('up =', v); exit(0 if v=='1' else 1)" \
	&& echo "  [UP] Node Exporter is reachable" \
	|| echo "  [DOWN or UNKNOWN] Check: docker compose ps"

test-down: down-logs
	@$(CURDIR)/scripts/test_down.sh

test-recover: recover-logs
	@$(CURDIR)/scripts/test_recover.sh

full-demo:
	@echo ""
	@echo "============================================================"
	@echo "  FULL DEMO — Prometheus Pull Architecture"
	@echo "============================================================"
	@$(CURDIR)/scripts/full_demo.sh

# =============================================================================
# Internal targets (used by test-down/test-recover)
# =============================================================================

down-logs:
	@echo ""
	@echo ">>> Stopping node-exporter to simulate failure..."

recover-logs:
	@echo ""
	@echo ">>> Restarting node-exporter to test recovery..."

# =============================================================================
# Cleanup
# =============================================================================

clean:
	docker compose down -v
	@echo "Containers stopped and volumes removed."

clean-all: clean
	@echo "All Docker resources cleaned."
