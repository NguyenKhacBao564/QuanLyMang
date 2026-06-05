# Prometheus + Node Exporter Lab

## Project Purpose

This lab demonstrates the **Prometheus Pull Architecture** — how Prometheus actively scrapes metrics from Node Exporter, stores them, and exposes the `up` metric to track target availability. It is designed as a university course project for the **Network Management** subject.

---

## Architecture

```
┌─────────────────────────────────────────────────────┐
│                 Docker Network                       │
│                                                     │
│   ┌──────────────────┐    scrape    ┌────────────┐ │
│   │   Prometheus     │◄────────────│  Node      │ │
│   │   :9090          │   pull       │  Exporter  │ │
│   └──────────────────┘              │  :9100     │ │
│                                     └────────────┘ │
└─────────────────────────────────────────────────────┘
```

- **Prometheus** pulls metrics from Node Exporter every 15 seconds via HTTP.
- Node Exporter exposes OS-level hardware and kernel metrics on port 9100.
- Prometheus runs on port 9090 for the web UI and API.

---

## Technologies Used

| Component       | Image                    | Purpose                          |
|-----------------|--------------------------|----------------------------------|
| Prometheus      | `prom/prometheus:latest`  | Time-series DB & scraper         |
| Node Exporter   | `prom/node-exporter:latest` | Host-level metrics exporter   |
| Docker Compose  | `docker/compose`         | Container orchestration          |

---

## How the Prometheus Pull Model Works

1. Prometheus runs as a **standalone server**, not as an agent on each target.
2. At every `scrape_interval` (default 15s), Prometheus initiates an HTTP `GET` request to each target's `/metrics` endpoint.
3. The target (Node Exporter) does **not** push data — it simply exposes it; Prometheus pulls.
4. Prometheus stores the received samples as time-series data locally.
5. If a target fails to respond within the scrape timeout, Prometheus marks that scrape as failed and sets the `up` metric to `0` for that target.

**Why pull?**
- No need to install agents on monitored hosts.
- Targets can be discovered via service discovery or static config.
- Easy to achieve high availability with federation.

---

## How Node Exporter Exposes Metrics

Node Exporter runs on the host and collects OS-level metrics by reading from:
- `/proc` filesystem (CPU, memory, process info)
- `/sys` filesystem (disk, network, kernel parameters)
- `/` root filesystem (filesystem usage)

It then exposes all metrics at `http://<host>:9100/metrics` in the Prometheus text format:

```
# HELP node_cpu_seconds_total Seconds the CPUs spent in each mode.
# TYPE node_cpu_seconds_total counter
node_cpu_seconds_total{cpu="0",mode="idle"} 12345.67
```

Each metric line follows the format:
```
METRIC_NAME{label="value"} metric_value
```

---

## How to Run the Project

### 1. Start all services

```bash
cd prometheus-node-exporter-lab
docker compose up -d
```

### 2. Verify containers are running

```bash
docker compose ps
```

Expected output:
```
NAME            IMAGE               PORTS
prometheus      prom/prometheus     0.0.0.0:9090->9090/tcp
node-exporter   prom/node-exporter  0.0.0.0:9100->9100/tcp
```

### 3. Verify services are responding

```bash
# Check Node Exporter metrics
curl http://localhost:9100/metrics

# Check Prometheus is ready
curl http://localhost:9090/-/ready
```

---

## How to Check Prometheus Target Status

### Via Web UI
1. Open http://localhost:9090 in your browser.
2. Go to **Status → Targets**.
3. You should see `node-exporter:9100` with state **UP**.

### Via API (terminal)

```bash
curl http://localhost:9090/api/v1/targets | jq '.data.activeTargets'
```

### Check the `up` metric

```bash
curl -s "http://localhost:9090/api/v1/query?query=up{job=\"node-exporter\"}" | jq
```

Expected output (healthy):
```json
{
  "status": "success",
  "data": {
    "result": [
      {
        "metric": { "job": "node-exporter", "instance": "node-exporter:9100" },
        "value": [1234567890.123, "1"]
      }
    ]
  }
}
```

---

## How to Test UP/DOWN Behavior

### Test DOWN (stop Node Exporter)

```bash
docker compose stop node-exporter
```

Wait ~15-20 seconds for Prometheus to attempt a scrape and fail.

Query the `up` metric again:
```bash
curl -s "http://localhost:9090/api/v1/query?query=up{job=\"node-exporter\"}" | jq
```

The value should change from `"1"` to `"0"`.

You can also check in the Web UI: **Status → Targets** → state becomes **DOWN**.

### Test UP recovery

```bash
docker compose start node-exporter
```

Wait ~15 seconds, then query again — the value returns to `"1"`.

---

## Useful PromQL Queries

### Target Status

```promql
up{job="node-exporter"}
```

### CPU Idle Percentage (last 5 minutes)

```promql
100 - (avg by (instance) (rate(node_cpu_seconds_total{job="node-exporter", mode="idle"}[5m])) * 100)
```

### CPU Usage Percentage (last 5 minutes)

```promql
100 - (avg by (instance) (rate(node_cpu_seconds_total{job="node-exporter", mode="idle"}[5m])) * 100)
```

### RAM Usage (bytes used)

```promql
node_memory_MemTotal_bytes{job="node-exporter"} - node_memory_MemAvailable_bytes{job="node-exporter"}
```

### RAM Usage Percentage

```promql
((node_memory_MemTotal_bytes{job="node-exporter"} - node_memory_MemAvailable_bytes{job="node-exporter"}) / node_memory_MemTotal_bytes{job="node-exporter"}) * 100
```

### Disk Usage (root filesystem)

```promql
(node_filesystem_size_bytes{job="node-exporter", mountpoint="/"} - node_filesystem_avail_bytes{job="node-exporter", mountpoint="/"}) / node_filesystem_size_bytes{job="node-exporter", mountpoint="/"} * 100
```

### Network Receive Rate (bytes/sec, last 5 minutes)

```promql
rate(node_network_receive_bytes_total{job="node-exporter"}[5m])
```

### Network Transmit Rate (bytes/sec, last 5 minutes)

```promql
rate(node_network_transmit_bytes_total{job="node-exporter"}[5m])
```

---

## Project Structure

```
prometheus-node-exporter-lab/
├── docker-compose.yml
├── prometheus.yml
├── Makefile
├── README.md
├── REPORT.md
└── commands.md
```
