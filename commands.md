# All Terminal Commands for Demo
# Run these in the prometheus-node-exporter-lab/ directory

# =============================================================================
# 1. STARTUP
# =============================================================================

# Navigate to project directory
cd prometheus-node-exporter-lab

# Start all containers (detached mode)
docker compose up -d

# Verify containers are running
docker compose ps

# Verify Prometheus config is valid
docker compose config

# =============================================================================
# 2. VERIFY SERVICES
# =============================================================================

# Check Node Exporter is serving metrics (should return text metrics)
curl http://localhost:9100/metrics

# Check Prometheus is ready
curl http://localhost:9090/-/ready

# Check Prometheus version
curl http://localhost:9090/api/v1/status/version

# =============================================================================
# 3. CHECK TARGETS & UP STATUS (BEFORE FAILURE TEST)
# =============================================================================

# View all active targets via API
curl -s http://localhost:9090/api/v1/targets | python3 -m json.tool

# Check UP metric for node-exporter (expect value: 1)
curl -s "http://localhost:9090/api/v1/query?query=up{job=\"node-exporter\"}" | python3 -m json.tool

# =============================================================================
# 4. PROMETHEUS WEB UI
# =============================================================================

# Open in browser:
#   http://localhost:9090          - Prometheus UI
#   http://localhost:9090/graph    - Expression browser
#   http://localhost:9090/targets  - Target status page
#   http://localhost:9100/metrics  - Node Exporter metrics (raw text)

# =============================================================================
# 5. TEST FAILURE - STOP NODE EXPORTER
# =============================================================================

# Stop only the node-exporter container
docker compose stop node-exporter

# Verify it is stopped
docker compose ps

# Wait ~15-20 seconds for Prometheus scrape interval to pass
# Then check that UP changes to 0:

curl -s "http://localhost:9090/api/v1/query?query=up{job=\"node-exporter\"}" | python3 -m json.tool

# Also check via targets API:
curl -s http://localhost:9090/api/v1/targets | python3 -m json.tool

# =============================================================================
# 6. TEST RECOVERY - RESTART NODE EXPORTER
# =============================================================================

# Restart node-exporter
docker compose start node-exporter

# Verify it is back up
docker compose ps

# Wait ~15-20 seconds
# Then check that UP returns to 1:

curl -s "http://localhost:9090/api/v1/query?query=up{job=\"node-exporter\"}" | python3 -m json.tool

# =============================================================================
# 7. USEFUL PROMETHEUS API QUERIES (PROMQL)
# =============================================================================

# Target UP/DOWN status
curl -s "http://localhost:9090/api/v1/query?query=up{job=\"node-exporter\"}"

# CPU idle percentage (last 5 min avg)
curl -s "http://localhost:9090/api/v1/query?query=100%20-%20(avg%20by%20(instance)%20(rate(node_cpu_seconds_total{job=%22node-exporter%22,%20mode=%22idle%22}[5m]))%20*%20100)"

# CPU usage percentage (last 5 min avg)
curl -s "http://localhost:9090/api/v1/query?query=100%20-%20(avg%20by%20(instance)%20(rate(node_cpu_seconds_total{job=%22node-exporter%22,%20mode=%22idle%22}[5m]))%20*%20100)"

# RAM used in bytes
curl -s "http://localhost:9090/api/v1/query?query=node_memory_MemTotal_bytes{job=%22node-exporter%22}%20-%20node_memory_MemAvailable_bytes{job=%22node-exporter%22}"

# RAM usage percentage
curl -s "http://localhost:9090/api/v1/query?query=((node_memory_MemTotal_bytes{job=%22node-exporter%22}%20-%20node_memory_MemAvailable_bytes{job=%22node-exporter%22})%20/%20node_memory_MemTotal_bytes{job=%22node-exporter%22})%20*%20100"

# Disk usage percentage (root fs)
curl -s "http://localhost:9090/api/v1/query?query=(node_filesystem_size_bytes{job=%22node-exporter%22,%20mountpoint=%22/%22}%20-%20node_filesystem_avail_bytes{job=%22node-exporter%22,%20mountpoint=%22/%22})%20/%20node_filesystem_size_bytes{job=%22node-exporter%22,%20mountpoint=%22/%22}%20*%20100"

# Network receive rate (bytes/sec, last 5 min)
curl -s "http://localhost:9090/api/v1/query?query=rate(node_network_receive_bytes_total{job=%22node-exporter%22}[5m])"

# Network transmit rate (bytes/sec, last 5 min)
curl -s "http://localhost:9090/api/v1/query?query=rate(node_network_transmit_bytes_total{job=%22node-exporter%22}[5m])"

# =============================================================================
# 8. VIEW LOGS
# =============================================================================

# Follow logs for all services
docker compose logs -f

# Follow logs for specific service
docker compose logs -f prometheus
docker compose logs -f node-exporter

# =============================================================================
# 9. STOP & CLEANUP
# =============================================================================

# Stop all containers
docker compose down

# Stop and remove volumes (clean slate)
docker compose down -v

# =============================================================================
# 10. MAKEFILE SHORTCUTS
# =============================================================================

make up           # docker compose up -d
make down         # docker compose down
make logs         # docker compose logs -f
make restart      # docker compose restart
make status       # show container status + Prometheus targets
make test-up      # query up metric (should be 1)
make test-down    # stop node-exporter, wait, query up metric (should be 0)
make test-recover # restart node-exporter, wait, query up metric (should be 1)
