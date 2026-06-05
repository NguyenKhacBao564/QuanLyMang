# Screenshot Checklist — Prometheus Node Exporter Lab

Danh sach cac anh chup man hinh can thiet cho bao cao va bai thuyet trinh.

---

## 1. Docker Containers Running

**Filename:** `01_containers_running.png`

**Where to capture:** Terminal

**Command:**
```bash
docker compose ps
```

**What it proves:** Ca hai container `prometheus` va `node-exporter` dang chay, cac port 9090 va 9100 duoc expose.

---

## 2. Node Exporter Raw Metrics

**Filename:** `02_node_exporter_metrics.png`

**Where to capture:** Browser hoac terminal

**URL:** http://localhost:9100/metrics

**Command:**
```bash
curl -s http://localhost:9100/metrics | head -30
```

**What it proves:** Node Exporter dang expose metrics theo Prometheus text format, bao gom cac chi so CPU, RAM, disk, network.

---

## 3. Prometheus Targets Page — UP

**Filename:** `03_prometheus_targets_up.png`

**Where to capture:** Browser

**URL:** http://localhost:9090/targets

**What it proves:** Giao dien Prometheus hien thi target `node-exporter:9100` voi trang thai **UP** (cot State = UP).

---

## 4. PromQL Query — up = 1

**Filename:** `04_query_up_equals_1.png`

**Where to capture:** Prometheus Web UI Graph tab hoac terminal

**PromQL:**
```
up{job="node-exporter"}
```

**Terminal:**
```bash
curl -G http://localhost:9090/api/v1/query \
  --data-urlencode 'query=up{job="node-exporter"}' | python3 -m json.tool
```

**What it proves:** API tra ve `value: "1"`, xac nhan Prometheus scrape thanh cong Node Exporter.

---

## 5. Prometheus Targets Page — DOWN

**Filename:** `05_prometheus_targets_down.png`

**Where to capture:** Browser

**URL:** http://localhost:9090/targets

**Steps to capture:**
1. `docker compose stop node-exporter`
2. Choi 20 giay
3. Mo trinh duyet tai http://localhost:9090/targets

**What it proves:** Sau khi Node Exporter dung, cot State chuyen thanh **DOWN**.

---

## 6. PromQL Query — up = 0

**Filename:** `06_query_up_equals_0.png`

**Where to capture:** Terminal

**Command:**
```bash
curl -G http://localhost:9090/api/v1/query \
  --data-urlencode 'query=up{job="node-exporter"}' | python3 -m json.tool
```

**What it proves:** API tra ve `value: "0"`, xac nhan Prometheus phat hien Node Exporter khong phan hoi.

---

## 7. PromQL Query — Recovery to up = 1

**Filename:** `07_query_up_recovered.png`

**Where to capture:** Terminal

**Command:**
```bash
docker compose start node-exporter
sleep 20
curl -G http://localhost:9090/api/v1/query \
  --data-urlencode 'query=up{job="node-exporter"}' | python3 -m json.tool
```

**What it proves:** Sau khi khoi dong lai, `up` tu dong tro ve `1` — kha nang tu phuc hoi cua Pull model.

---

## 8. PromQL Graph — CPU Idle Percentage

**Filename:** `08_promql_cpu_idle.png`

**Where to capture:** Prometheus Web UI → Graph tab

**PromQL:**
```
avg by (instance) (rate(node_cpu_seconds_total{mode="idle"}[5m])) * 100
```

**What it proves:** Do thi CPU idle percentage theo thoi gian (5 phut cuoi).

---

## 9. PromQL Graph — CPU Usage Percentage

**Filename:** `09_promql_cpu_usage.png`

**Where to capture:** Prometheus Web UI → Graph tab

**PromQL:**
```
100 - avg by (instance) (rate(node_cpu_seconds_total{mode="idle"}[5m])) * 100
```

**What it proves:** Do thi CPU usage percentage = 100% - idle%.

---

## 10. PromQL Graph — RAM Usage

**Filename:** `10_promql_ram_usage.png`

**Where to capture:** Prometheus Web UI → Graph tab

**PromQL:**
```
100 * (1 - node_memory_MemAvailable_bytes / node_memory_MemTotal_bytes)
```

**What it proves:** Do thi RAM usage percentage hien tai.

---

## 11. PromQL Graph — Disk Usage

**Filename:** `11_promql_disk_usage.png`

**Where to capture:** Prometheus Web UI → Graph tab

**PromQL:**
```
100 * (1 - node_filesystem_avail_bytes{fstype!="tmpfs"} / node_filesystem_size_bytes{fstype!="tmpfs"})
```

**What it proves:** Do thi disk usage percentage tren cac filesystem.

---

## 12. PromQL Graph — Network Receive/Transmit Rate

**Filename:** `12_promql_network_rate.png`

**Where to capture:** Prometheus Web UI → Graph tab

**PromQL (Receive):**
```
rate(node_network_receive_bytes_total[5m])
```

**PromQL (Transmit):**
```
rate(node_network_transmit_bytes_total[5m])
```

**What it proves:** Toc do nhan va gui du lieu mang (bytes/giay) trung binh trong 5 phut.

---

## Tong ket

| # | Ten file | Cong cu |
|---|----------|---------|
| 1 | 01_containers_running.png | Terminal |
| 2 | 02_node_exporter_metrics.png | Browser/Terminal |
| 3 | 03_prometheus_targets_up.png | Browser |
| 4 | 04_query_up_equals_1.png | Browser/Terminal |
| 5 | 05_prometheus_targets_down.png | Browser |
| 6 | 06_query_up_equals_0.png | Terminal |
| 7 | 07_query_up_recovered.png | Terminal |
| 8 | 08_promql_cpu_idle.png | Browser |
| 9 | 09_promql_cpu_usage.png | Browser |
| 10 | 10_promql_ram_usage.png | Browser |
| 11 | 11_promql_disk_usage.png | Browser |
| 12 | 12_promql_network_rate.png | Browser |

Luu tat ca cac file vao thu muc `assets/screenshots/` trong project.
