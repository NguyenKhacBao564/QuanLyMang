# BÁO CÁO ĐỒ ÁN MÔN HỌC

## ĐỀ TÀI: KIẾN TRÚC PULL VỚI PROMETHEUS - NODE EXPORTER

---

**Môn học:** Quản lý mạng máy tính

**Giảng viên hướng dẫn:** [TÊN GIẢNG VIÊN HƯỚNG DẪN]

**Sinh viên thực hiện:** Nguyễn Khắc Bảo — [MÃ SINH VIÊN]

**Nhóm:** [NHÓM]

**Thời gian nộp:** TP. Hồ Chí Minh, tháng 06/2026

---

# MỤC LỤC

- **Chương 1:** Tổng quan đề tài
- **Chương 2:** Cơ sở lý thuyết
- **Chương 3:** Thiết kế và triển khai hệ thống
- **Chương 4:** Kết quả, đánh giá và kết luận

---

# CHƯƠNG 1: TỔNG QUAN ĐỀ TÀI

## 1.1. Bối cảnh

Trong bối cảnh công nghệ thông tin hiện đại, các hệ thống mạng và trung tâm dữ liệu ngày càng phức tạp với số lượng server, dịch vụ và thiết bị mạng tăng theo cấp số nhân. Việc giám sát (monitoring) toàn bộ hạ tầng trở thành yêu cầu bắt buộc đối với bất kỳ tổ chức nào muốn đảm bảo chất lượng dịch vụ (QoS), sẵn sàng cao (high availability) và phát hiện sự cố kịp thời.

### 1.1.1. Hạn chế của các phương pháp giám sát truyền thống

Các công cụ giám sát truyền thống thường sử dụng mô hình **Push** (đẩy dữ liệu) hoặc dựa trên cơ chế truy vấn cơ sở dữ liệu quan hệ (RDBMS-style monitoring). Những phương pháp này gặp một số hạn chế đáng kể khi áp dụng cho các kiến trúc cloud-native và microservice:

- **Phải cài đặt agent trên mọi máy cần giám sát:** Mỗi server hoặc thiết bị mạng phải được cài một phần mềm agent, tạo ra chi phí vận hành và bảo trì lớn khi hệ thống mở rộng.

- **Khó mở rộng (scalability):** Khi số lượng máy chủ tăng lên hàng trăm hoặc hàng nghìn, việc quản lý hàng trăm agent gửi dữ liệu đồng thời về một điểm tập trung tạo ra nút thắt cổ chai và nguy cơ mất dữ liệu.

- **Cơ sở dữ liệu quan hệ không phù hợp cho dữ liệu chuỗi thời gian:** Dữ liệu giám sát về bản chất là dữ liệu theo thời gian (time-series data) — mỗi điểm dữ liệu đi kèm với một dấu thời gian. Các hệ quản trị cơ sở dữ liệu quan hệ (RDBMS) như MySQL hay PostgreSQL không được tối ưu cho việc lưu trữ và truy vấn loại dữ liệu này, dẫn đến hiệu suất kém khi truy vấn lịch sử hoặc tính toán tốc độ thay đổi theo thời gian.

- **Khó đảm bảo tính bảo mật:** Agent gửi dữ liệu ra bên ngoài qua mạng, đòi hỏi các cổng và quy tắc firewall phức tạp.

### 1.1.2. Tại sao giám sát theo chuỗi thời gian (time-series monitoring) quan trọng

Dữ liệu giám sát hệ thống có đặc điểm:

- **Tính liên tục:** Dữ liệu được sinh ra liên tục theo thời gian (CPU, RAM, disk mỗi giây đều có giá trị mới).
- **Tính truy vấn theo khoảng thời gian:** Người vận hành thường cần truy vấn "CPU trung bình trong 5 phút qua", "lưu lượng mạng giờ cao điểm", hoặc "số request lỗi trong 1 giờ".
- **Tính tốc độ thay đổi (rate of change):** Quan trọng hơn giá trị tuyệt đối là tốc độ thay đổi — ví dụ số lỗi/giây thay vì tổng số lỗi.

Time-series database (TSDB) được thiết kế đặc biệt cho loại dữ liệu này, hỗ trợ nén dữ liệu hiệu quả, truy vấn nhanh theo khoảng thời gian, và các phép toán như `rate()`, `increase()`, `predict_linear()`.

### 1.1.3. Nhu cầu giám sát các chỉ số hệ thống

Một hệ thống giám sát toàn diện cần theo dõi:

- **CPU:** Phát hiện quá tải xử lý, lập kế hoạch capacity.
- **RAM:** Phát hiện rò rỉ bộ nhớ (memory leak), tránh tình trạng swap.
- **Disk:** Theo dõi dung lượng, tránh đầy ổ và gây lỗi.
- **Network:** Theo dõi lưu lượng vào/ra, phát hiện bất thường.
- **Service Availability:** Biết khi nào một dịch vụ ngừng hoạt động để có biện pháp xử lý kịp thời.

Prometheus kết hợp với Node Exporter là giải pháp mã nguồn mở phổ biến nhất đáp ứng đầy đủ các nhu cầu trên.

## 1.2. Mục tiêu đề tài

Đề tài này nhằm mục tiêu:

1. Triển khai **Prometheus Server** — hệ thống giám sát và cảnh báo mã nguồn mở sử dụng kiến trúc Pull.
2. Triển khai **Node Exporter** — agent thu thập metrics cấp hệ điều hành.
3. Đảm bảo Node Exporter expose metrics trên **TCP port 9100**.
4. Cấu hình file `prometheus.yml` để Prometheus scrape metrics từ Node Exporter qua Docker network sử dụng tên service `node-exporter:9100`.
5. Sử dụng **PromQL** (Prometheus Query Language) để truy vấn trạng thái hệ thống.
6. Xác minh target có trạng thái **UP** khi Node Exporter hoạt động.
7. Dừng Node Exporter và xác minh target chuyển sang **DOWN**.

## 1.3. Phạm vi triển khai

| Thành phần | Mô tả |
|---|---|
| Môi trường | Docker Compose trên máy local (macOS) |
| Prometheus Server | Container Docker, port 9090 |
| Node Exporter | Container Docker, port 9100 |
| Docker Network | Bridge network mô phỏng giao tiếp giữa server giám sát và target |
| Hệ điều hành (metrics) | macOS container host (Docker VM metrics) |

**Lưu ý quan trọng:** Đây là môi trường lab mô phỏng kiến trúc Pull với một Prometheus server và một monitored node. Trong môi trường production thực tế, Prometheus thường chạy trên một server riêng và Node Exporter chạy trên các máy cần giám sát (có thể là VM, bare-metal hoặc container). Trên macOS với Docker Desktop, Node Exporter đọc metrics từ Docker VM thay vì host vật lý, do đó một số metrics có thể phản ánh tài nguyên của Docker VM.

---

# CHƯƠNG 2: CƠ SỞ LÝ THUYẾT

## 2.1. Tổng quan về giám sát hệ thống

Giám sát hệ thống (system monitoring) là quá trình thu thập, phân tích và báo cáo các thông số hoạt động của hệ thống máy tính và mạng theo thời gian thực hoặc gần thời gian thực. Mục tiêu chính:

- **Phát hiện sự cố sớm:** Nhận biết các dấu hiệu bất thường (CPU quá cao, RAM đầy, disk gần đầy) trước khi gây ra sự cố nghiêm trọng.
- **Đảm bảo SLA (Service Level Agreement):** Theo dõi các chỉ số cam kết với khách hàng.
- **Lập kế hoạch capacity:** Dự đoán nhu cầu tài nguyên trong tương lai.
- **Forensic analysis:** Phân tích nguyên nhân gốc rễ sau sự cố dựa trên dữ liệu lịch sử.

Các phương pháp giám sát phổ biến bao gồm: push-based (Nagios, Zabbix agent, Sensu), pull-based (Prometheus), log-based (ELK Stack), và network-based (SNMP polling).

## 2.2. Time-Series Database (TSDB)

Time-Series Database là loại cơ sở dữ liệu được tối ưu hóa để lưu trữ và truy vấn dữ liệu theo chuỗi thời gian. So với RDBMS truyền thống:

| Tiêu chí | RDBMS | Time-Series DB |
|---|---|---|
| Mô hình dữ liệu | Bảng, hàng, cột | Chuỗi thời gian (timestamp + value) |
| Truy vấn theo thời gian | Chậm (quét toàn bảng) | Nhanh (index theo thời gian) |
| Nén dữ liệu | Không tối ưu | Tối ưu (delta encoding, chunks) |
| Aggregation theo thời gian | Phức tạp | Hỗ trợ native (downsampling) |
| Ví dụ | MySQL, PostgreSQL | Prometheus TSDB, InfluxDB, TimescaleDB |

Prometheus sử dụng TSDB nội bộ với định dạng lưu trữ trên disk dạng block (2 giờ/block), hỗ trợ nén dữ liệu cũ thành các block lớn hơn (compaction), và xóa dữ liệu quá cũ theo retention policy.

## 2.3. Prometheus

### 2.3.1. Giới thiệu

Prometheus là hệ thống giám sát và cảnh báo mã nguồn mở, ban đầu được phát triển tại SoundCloud (2012) và hiện là dự án độc lập thuộc CNCF (Cloud Native Computing Foundation). Prometheus nổi tiếng với mô hình Pull, PromQL mạnh mẽ, và生态系统 phong phú.

**Triết lý thiết kế:** "You can't control what you can't measure" — bạn không thể kiểm soát những gì bạn không thể đo lường.

### 2.3.2. Đặc điểm chính

**Mô hình Pull (Active Scraping):** Prometheus chủ động kết nối đến các target và thu thập metrics qua HTTP. Target không cần cài agent — chỉ cần expose endpoint `/metrics`. Điều này có nghĩa Prometheus biết chính xác mình đang scrape ai, khi nào, và kết quả ra sao.

**Time-Series Database tích hợp:** Prometheus lưu trữ dữ liệu trong TSDB nội bộ với cấu trúc:

```
metric_name{label1="value1", label2="value2"} timestamp value
```

Ví dụ:
```
node_cpu_seconds_total{job="node-exporter", cpu="0", mode="idle"} 45321.45 1780283341
```

**PromQL (Prometheus Query Language):** Ngôn ngữ truy vấn mạnh mẽ cho phép:
- Tính toán rate of change: `rate(metric[5m])`
- Tổng hợp theo labels: `avg by (job)(rate(metric[5m]))`
- Dự đoán: `predict_linear(metric[5m], 3600)`
- Arithmetic, comparison, and logical operators

**Service Discovery:** Hỗ trợ tự động phát hiện target mới qua Kubernetes, DNS, Consul, file-based discovery, và Azure/GCE/EC2.

**Alerting:** Kết hợp với Alertmanager để gửi cảnh báo qua email, Slack, PagerDuty, v.v.

### 2.3.3. Kiến trúc thành phần

```
┌─────────────┐     ┌──────────────────┐     ┌────────────────┐
│ AlertManager│◄────│    Prometheus     │────►│   PushGateway  │
└─────────────┘     │  (Scrape + TSDB   │     └────────────────┘
                    │   + Alert Engine)  │
┌─────────────┐     │                   │────►┌───────────────┐
│  Web UI /   │◄────│                   │     │  Node Exporter │
│  API Client │     │                   │     │   :9100        │
└─────────────┘     └──────────────────┘     └───────────────┘
                              │
                              ▼
                    ┌──────────────────┐
                    │   TSDB (local)   │
                    │  /prometheus     │
                    └──────────────────┘
```

## 2.4. Kiến trúc Pull trong Prometheus

### 2.4.1. Nguyên lý hoạt động

Kiến trúc Pull hoạt động theo chu kỳ:

1. **Lên lịch (Scheduling):** Tại mỗi `scrape_interval` (mặc định 15 giây), Prometheus gọi worker để scrape từng target.
2. **Kết nối HTTP:** Prometheus gửi HTTP GET đến `http://<target>:<port>/metrics`.
3. **Thu thập (Collection):** Target trả về metrics theo Prometheus text format.
4. **Xử lý (Processing):** Prometheus parse dữ liệu, attach timestamp hiện tại, ghi vào TSDB.
5. **Ghi nhận health:** Prometheus ghi metric `up{job="<job_name>", instance="<target>"}`:
   - Nếu scrape thành công → `up = 1`
   - Nếu scrape thất bại → `up = 0`

### 2.4.2. So sánh Push vs Pull

| Tiêu chí | Push Model | Pull Model (Prometheus) |
|---|---|---|
| Ai khởi tạo | Agent chủ động gửi | Server chủ động lấy |
| Cài agent trên target | Bắt buộc | Không bắt buộc |
| Biết ai scrape ai | Không rõ ràng | Rất rõ ràng |
| Mở port trên target | Cần (agent → server) | Cần (/metrics endpoint) |
| Phát hiện target DOWN | Phụ thuộc agent | Tự động bởi server |
| Batch jobs | Dễ dàng | Cần Pushgateway |
| Firewall issues | Gặp khó | Cần cho phép incoming |

### 2.4.3. Tại sao Pull model được ưa chuộng trong Cloud Native

- **Decoupling:** Server giám sát không cần biết trước về target. Chỉ cần target expose `/metrics`.
- **Canary deployment friendly:** Prometheus luôn scrape phiên bản mới nhất của target mà không cần cấu hình lại.
- **Health self-reporting:** Target không cần gửi heartbeat — Prometheus chủ động kiểm tra.

## 2.5. Node Exporter

### 2.5.1. Giới thiệu

Node Exporter là một exporter (middleware thu thập metrics) nằm trong hệ sinh thái Prometheus. Nó thu thập các metrics ở cấp độ hệ điều hành (OS-level metrics) và expose chúng qua HTTP endpoint `/metrics` để Prometheus scrape.

### 2.5.2. Các nhóm metrics

Node Exporter cung cấp hàng chục collector, bao gồm:

| Collector | Metric prefix | Mô tả |
|---|---|---|
| CPU | `node_cpu_seconds_total` | Thời gian CPU theo từng mode |
| Memory | `node_memory_Mem*_bytes` | Thông tin RAM |
| Disk | `node_disk_*` | Dung lượng và I/O disk |
| Filesystem | `node_filesystem_*` | Dung lượng filesystem |
| Network | `node_network_*` | Lưu lượng mạng |
| Load Average | `node_load*` | Tải hệ thống 1/5/15 phút |
| Uptime | `node_time_seconds` | Thời gian hoạt động |
| Meminfo | `node_meminfo_*` | Chi tiết bộ nhớ |
| Netstat | `node_netstat_*` | Thống kê mạng TCP/UDP |

### 2.5.3. Cách Node Exporter đọc dữ liệu

Node Exporter tận dụng các **virtual filesystems** của Linux kernel, không đọc trực tiếp phần cứng:

```
/proc          → Process info, CPU stats, interrupts, memory info, load
/sys           → Kernel parameters, hardware info, device stats
/              → Mounted filesystems (capacity, usage)
```

Đây là thiết kế thông minh vì `/proc` và `/sys` là giao diện chuẩn của kernel Linux, hoạt động trên mọi bản phân phối mà không cần cài thêm thư viện.

### 2.5.4. Prometheus Text Exposition Format

Node Exporter trả về metrics theo format chuẩn Prometheus:

```text
# HELP node_cpu_seconds_total Seconds the CPUs spent in each mode.
# TYPE node_cpu_seconds_total counter
node_cpu_seconds_total{cpu="0",mode="idle"} 45321.45
node_cpu_seconds_total{cpu="0",mode="user"} 1234.56

# HELP node_memory_MemTotal_bytes Memory information field MemTotal_bytes.
# TYPE node_memory_MemTotal_bytes gauge
node_memory_MemTotal_bytes 1.71785216e+10

# HELP node_memory_MemAvailable_bytes Memory information field MemAvailable_bytes.
# TYPE node_memory_MemAvailable_bytes gauge
node_memory_MemAvailable_bytes 9.7482752e+09
```

Cấu trúc:
- `# HELP`: Mô tả ngắn về metric
- `# TYPE`: Khai báo kiểu metric
- Dòng giá trị: `metric_name{labels} value`

### 2.5.5. Các kiểu metric trong Prometheus

| Kiểu | Mô tả | Ví dụ |
|---|---|---|
| **Counter** | Giá trị chỉ tăng (không bao giờ giảm) | Số request, số bytes nhận |
| **Gauge** | Giá trị có thể tăng hoặc giảm | CPU %, RAM %, disk % |
| **Histogram** | Phân phối giá trị vào các bucket | Thời gian phản hồi HTTP |
| **Summary** | Tổng hợp percentile | P50, P90, P99 latencies |

Node Exporter chủ yếu sử dụng **Counter** (CPU seconds, disk bytes) và **Gauge** (memory bytes, load average).

## 2.6. File cấu hình prometheus.yml

File `prometheus.yml` là file cấu hình chính của Prometheus, khai báo cách scrape metrics từ các target.

```yaml
global:
  scrape_interval: 15s       # Tần suất scrape mặc định (15 giây)
  evaluation_interval: 15s   # Tần suất đánh giá alerting rules

scrape_configs:
  # Job 1: Prometheus tự giám sát chính mình
  - job_name: "prometheus"
    static_configs:
      - targets: ["localhost:9090"]

  # Job 2: Giám sát Node Exporter
  - job_name: "node-exporter"
    static_configs:
      - targets: ["node-exporter:9100"]
```

**Giải thích chi tiết:**

- `scrape_interval: 15s`: Prometheus sẽ scrape mỗi target cứ sau 15 giây. Đây là khoảng thời gian đủ ngắn để phát hiện sự cố nhanh, nhưng không quá ngắn để gây tải.

- `job_name`: Tên duy nhất của job. Job này xuất hiện trong labels `job="..."` của mọi metric scrape được.

- `targets: ["node-exporter:9100"]`:
  - Sử dụng **service name** `node-exporter` thay vì IP cố định.
  - Docker Compose tự động resolve service name thành IP nội bộ của container trong cùng bridge network.
  - Port `9100` là port mặc định của Node Exporter.
  - URL đầy đủ khi scrape: `http://node-exporter:9100/metrics`.

## 2.7. PromQL (Prometheus Query Language)

PromQL là ngôn ngữ truy vấn của Prometheus, được thiết kế đặc biệt cho dữ liệu time-series.

### 2.7.1. Instant query vs Range query

- **Instant query:** Trả về giá trị tại một thời điểm cụ thể.
  ```promql
  up{job="node-exporter"}
  ```

- **Range query:** Trả về chuỗi giá trị trong một khoảng thời gian.
  ```promql
  rate(node_cpu_seconds_total{mode="idle"}[5m])
  ```

### 2.7.2. Các hàm phổ biến

| Hàm | Mô tả | Ví dụ |
|---|---|---|
| `rate()` | Tốc độ thay đổi trung bình/giây | `rate(node_cpu_seconds_total[5m])` |
| `increase()` | Tổng tăng trong khoảng thời gian | `increase(http_requests[1h])` |
| `avg()` | Trung bình | `avg by (job)(rate(...))` |
| `sum()` | Tổng | `sum(rate(node_network_receive_bytes_total[5m]))` |
| `max()` | Giá trị lớn nhất | `max(node_load1)` |
| `min()` | Giá trị nhỏ nhất | `min(node_load1)` |

### 2.7.3. Aggregation operators

PromQL hỗ trợ các toán tử tổng hợp: `sum`, `min`, `max`, `avg`, `stddev`, `stdvar`, `count`, `bottomk`, `topk`, `count_values`.

```promql
# Trung bình CPU theo instance
avg by (instance) (rate(node_cpu_seconds_total[5m])) * 100
```

## 2.8. Ý nghĩa chỉ số `up`

Metric `up` là metric đặc biệt được Prometheus tự động sinh ra cho mỗi target sau mỗi lần scrape:

```
up{job="node-exporter", instance="node-exporter:9100"} 1
up{job="prometheus", instance="localhost:9090"} 1
```

**Ý nghĩa:**
- `up = 1`: Target phản hồi thành công trong lần scrape gần nhất.
- `up = 0`: Target không phản hồi hoặc trả về lỗi trong lần scrape gần nhất.

**Ứng dụng:**
- **Alerting:** Cảnh báo khi `up == 0` (target không hoạt động).
- **Dashboard:** Widget trạng thái sức khỏe tổng thể.
- **SLA reporting:** Tính toán uptime percentage.

**Lưu ý:** `up = 1` không có nghĩa target "khỏe mạnh" hoàn toàn — nó chỉ có nghĩa là target phản hồi HTTP. Target có thể phản hồi nhưng CPU 100% hoặc RAM đầy — cần các metrics khác để đánh giá.

## 2.9. Các metric hệ thống quan trọng

### 2.9.1. CPU

**Metric:** `node_cpu_seconds_total`

Là một **counter** đếm tổng thời gian (tính bằng giây) CPU đã hoạt động ở mỗi mode (idle, user, system, iowait, irq, softirq).

**Các mode CPU:**
- `idle`: CPU không làm gì (đang chờ)
- `user`: CPU chạy user-space code
- `system`: CPU chạy kernel code
- `iowait`: CPU đang chờ I/O disk
- `irq`: CPU xử lý hardware interrupt
- `softirq`: CPU xử lý software interrupt

**PromQL — CPU Idle % (5 phút):**
```promql
avg by (instance) (rate(node_cpu_seconds_total{mode="idle"}[5m])) * 100
```

**PromQL — CPU Usage % (5 phút):**
```promql
100 - (avg by (instance) (rate(node_cpu_seconds_total{mode="idle"}[5m])) * 100)
```

**Giải thích:**
1. `rate(node_cpu_seconds_total{mode="idle"}[5m])` — tính tốc độ tăng của counter idle trong 5 phút cuối (tức là fraction thời gian CPU idle mỗi giây, nằm trong khoảng 0–1).
2. `* 100` — chuyển thành phần trăm.
3. `100 - ...` — tính phần trăm CPU đang sử dụng.
4. `avg by (instance)` — trung bình theo instance (nếu có nhiều core).

### 2.9.2. RAM (Memory)

**Metric:** `node_memory_MemTotal_bytes`, `node_memory_MemAvailable_bytes`

Là các **gauge** cho biết tổng và khả dụng RAM.

**PromQL — RAM Usage (bytes):**
```promql
node_memory_MemTotal_bytes - node_memory_MemAvailable_bytes
```

**PromQL — RAM Usage (%):**
```promql
100 * (node_memory_MemTotal_bytes - node_memory_MemAvailable_bytes)
  / node_memory_MemTotal_bytes
```

**Giải thích:**
- `MemTotal` = tổng RAM vật lý
- `MemAvailable` = RAM còn có thể cấp phát cho processes mà không swap
- Phần đã dùng = Tổng - Khả dụng

### 2.9.3. Disk

**Metrics:**
- `node_filesystem_size_bytes` — tổng dung lượng filesystem
- `node_filesystem_avail_bytes` — dung lượng còn khả dụng
- `node_disk_read_bytes_total` — tổng bytes đã đọc (counter)
- `node_disk_written_bytes_total` — tổng bytes đã ghi (counter)

**PromQL — Disk Usage (%):**
```promql
100 * (1 - node_filesystem_avail_bytes{fstype!="tmpfs"}
          / node_filesystem_size_bytes{fstype!="tmpfs"})
```

**Giải thích:**
- Lọc `fstype!="tmpfs"` để loại trừ các filesystem ảo (tmpfs, devtmpfs) không phải disk thực.
- `(1 - avail/size)` = phần trăm đã dùng.

### 2.9.4. Network

**Metrics:**
- `node_network_receive_bytes_total` — tổng bytes nhận qua interface (counter)
- `node_network_transmit_bytes_total` — tổng bytes gửi qua interface (counter)
- `node_network_receive_packets_total` — tổng packets nhận
- `node_network_transmit_packets_total` — tổng packets gửi

**PromQL — Network Receive Rate (bytes/giây, 5 phút):**
```promql
rate(node_network_receive_bytes_total[5m])
```

**PromQL — Network Transmit Rate (bytes/giây, 5 phút):**
```promql
rate(node_network_transmit_bytes_total[5m])
```

**Giải thích:**
- `rate()` tính tốc độ thay đổi trung bình/giây của counter trong khoảng thời gian chỉ định.
- Kết quả là **bytes/giây** — cho biết tốc độ truyền dữ liệu tức thời.
- `[5m]` là lookback window — Prometheus nhìn lại 5 phút để tính rate, tránh artifact từ counter reset.

---

# CHƯƠNG 3: THIẾT KẾ VÀ TRIỂN KHAI HỆ THỐNG

## 3.1. Mô hình kiến trúc

```
  ┌─────────────────────────────────────────────────────────────────────┐
  │                     Docker Network (prometheus-net)                   │
  │                                                                      │
  │  ┌──────────────────────────┐       HTTP GET /metrics               │
  │  │    Prometheus Server     │◄──────────────────────────────────────│
  │  │       (port 9090)         │         Pull (15s interval)          │
  │  │  ┌──────────────────┐   │                                        │
  │  │  │  TSDB Storage     │   │                                        │
  │  │  │  PromQL Engine    │   │   ┌────────────────────────────────┐  │
  │  │  │  Web UI           │   │   │       Node Exporter           │  │
  │  │  │  Alert Engine     │   │   │         (port 9100)            │  │
  │  │  └──────────────────┘   │   │  /metrics endpoint             │  │
  │  └──────────────────────────┘   │  Reads /proc, /sys, /          │  │
  │                                  └────────────────────────────────┘  │
  └─────────────────────────────────────────────────────────────────────┘
```

**Luồng dữ liệu:**

1. **Node Exporter** chạy trong container, đọc metrics từ `/proc`, `/sys`, `/` filesystem.
2. Expose metrics tại `http://node-exporter:9100/metrics`.
3. **Prometheus** mỗi 15 giây gửi HTTP GET đến `http://node-exporter:9100/metrics`.
4. Prometheus parse response, ghi vào TSDB với timestamp.
5. Prometheus tự động ghi nhận `up` metric.
6. Người dùng truy vấn qua Web UI hoặc API HTTP.

## 3.2. Cấu trúc thư mục project

```
prometheus-node-exporter-lab/
├── docker-compose.yml          # Docker Compose: định nghĩa 2 container
├── prometheus.yml              # Cấu hình scrape targets
├── Makefile                    # Shortcut commands cho demo
├── README.md                   # Tài liệu tiếng Anh
├── REPORT.md                   # Báo cáo tiếng Việt (markdown)
├── commands.md                 # Danh sách tất cả lệnh terminal
├── scripts/
│   ├── check_up.sh             # Kiểm tra trạng thái UP
│   ├── test_down.sh            # Test bẫy lỗi DOWN
│   ├── test_recover.sh         # Test phục hồi
│   └── full_demo.sh            # Demo đầy đủ UP → DOWN → UP
├── assets/
│   └── screenshots/
│       └── SCREENSHOT_CHECKLIST.md  # Checklist 12 screenshots
└── deliverables/
    ├── Bao_cao_Prometheus_Node_Exporter.docx   # Báo cáo Word
    ├── Slide_Prometheus_Node_Exporter.pptx       # Slide PowerPoint
    └── Kich_ban_thuyet_trinh_va_demo.md         # Kịch bản demo
```

## 3.3. Cấu hình Docker Compose

File `docker-compose.yml` định nghĩa 2 service trong cùng Docker network:

```yaml
services:
  prometheus:
    image: prom/prometheus:latest
    container_name: prometheus
    command:
      - '--config.file=/etc/prometheus/prometheus.yml'
      - '--storage.tsdb.path=/prometheus'
      - '--web.enable-lifecycle'
    ports:
      - "9090:9090"
    volumes:
      - ./prometheus.yml:/etc/prometheus/prometheus.yml:ro
      - prometheus-data:/prometheus
    networks:
      - prometheus-net
    restart: unless-stopped

  node-exporter:
    image: prom/node-exporter:latest
    container_name: node-exporter
    command:
      - '--path.procfs=/host/proc'
      - '--path.sysfs=/host/sys'
      - '--collector.filesystem.mount-points-exclude=^/(sys|proc|dev|host|etc)($$|/)'
    ports:
      - "9100:9100"
    volumes:
      - /proc:/host/proc:ro
      - /sys:/host/sys:ro
      - /:/rootfs:ro
    networks:
      - prometheus-net
    restart: unless-stopped

networks:
  prometheus-net:
    driver: bridge

volumes:
  prometheus-data:
```

**Giải thích:**

- **`volumes` của node-exporter:** Mount `/proc`, `/sys`, `/` từ host vào container để Node Exporter có thể đọc thông tin hệ thống. `:ro` (read-only) đảm bảo bảo mật.
- **`--collector.filesystem.mount-points-exclude`:** Loại trừ các mount point nhạy cảm như `/sys`, `/proc` để tránh trùng lặp metrics.
- **`prometheus-net`:** Bridge network riêng — container prometheus và node-exporter có thể giao tiếp qua service name `node-exporter`.
- **`--web.enable-lifecycle`:** Cho phép reload config qua HTTP POST mà không cần restart container.

## 3.4. Cấu hình prometheus.yml

```yaml
global:
  scrape_interval: 15s
  evaluation_interval: 15s

scrape_configs:
  - job_name: "prometheus"
    static_configs:
      - targets: ["localhost:9090"]

  - job_name: "node-exporter"
    static_configs:
      - targets: ["node-exporter:9100"]
```

**Giải thích:**

- `scrape_interval: 15s`: Prometheus scrape mỗi target cứ mỗi 15 giây. Nếu scrape mất >10s (scrape_timeout mặc định), được coi là thất bại.
- `targets: ["node-exporter:9100"]`: Vì cả hai container cùng trong network `prometheus-net`, Docker DNS tự động resolve `node-exporter` thành IP của container node-exporter.
- Job `prometheus` scrape chính nó (localhost:9090) để self-monitoring.

## 3.5. Khởi chạy hệ thống

**Bước 1:** Validate cấu hình Docker Compose
```bash
docker compose config
```

**Bước 2:** Khởi động các container
```bash
docker compose up -d
```

**Bước 3:** Kiểm tra trạng thái
```bash
docker compose ps
```

Kết quả mong đợi:
```
NAME            IMAGE                   PORTS
prometheus      prom/prometheus:latest  0.0.0.0:9090->9090/tcp
node-exporter   prom/node-exporter      0.0.0.0:9100->9100/tcp
```

## 3.6. Kiểm tra Node Exporter metrics

**Trên trình duyệt:** http://localhost:9100/metrics

**Trên terminal:**
```bash
curl -s http://localhost:9100/metrics | head -30
```

Kết quả: Text metrics theo Prometheus format, bao gồm `node_cpu_seconds_total`, `node_memory_MemTotal_bytes`, `node_network_receive_bytes_total`, v.v.

## 3.7. Kiểm tra Prometheus Target UP

**Trên trình duyệt:** http://localhost:9090/targets

Trang Targets hiển thị:
- Job `prometheus` — state: **UP**
- Job `node-exporter` — state: **UP**

**Qua API:**
```bash
curl -G http://localhost:9090/api/v1/query \
  --data-urlencode 'query=up{job="node-exporter"}' \
  | python3 -m json.tool
```

Kết quả mong đợi:
```json
{
    "status": "success",
    "data": {
        "result": [
            {
                "metric": {
                    "__name__": "up",
                    "instance": "node-exporter:9100",
                    "job": "node-exporter"
                },
                "value": [1780283341.148, "1"]
            }
        ]
    }
}
```

## 3.8. Truy vấn PromQL

### 3.8.1. Target UP/DOWN

```promql
up{job="node-exporter"}
```

Trả về `1` (UP) hoặc `0` (DOWN).

### 3.8.2. CPU Idle Percentage (5 phút)

```promql
avg by (instance) (rate(node_cpu_seconds_total{mode="idle"}[5m])) * 100
```

Trả về phần trăm thời gian CPU ở trạng thái idle trong 5 phút cuối.

### 3.8.3. CPU Usage Percentage (5 phút)

```promql
100 - avg by (instance) (rate(node_cpu_seconds_total{mode="idle"}[5m])) * 100
```

CPU Usage = 100% - CPU Idle.

### 3.8.4. RAM Usage (%)

```promql
100 * (1 - node_memory_MemAvailable_bytes / node_memory_MemTotal_bytes)
```

Trả về phần trăm RAM đã sử dụng.

### 3.8.5. Disk Usage (%)

```promql
100 * (1 - node_filesystem_avail_bytes{fstype!="tmpfs"}
          / node_filesystem_size_bytes{fstype!="tmpfs"})
```

Trả về phần trăm disk đã dùng (loại trừ tmpfs).

### 3.8.6. Network Receive Rate (bytes/giây, 5 phút)

```promql
rate(node_network_receive_bytes_total[5m])
```

### 3.8.7. Network Transmit Rate (bytes/giây, 5 phút)

```promql
rate(node_network_transmit_bytes_total[5m])
```

## 3.9. Kiểm thử bẫy lỗi DOWN

### Mục tiêu
Chứng minh Prometheus tự động phát hiện khi Node Exporter ngừng hoạt động.

### Nguyên lý
Prometheus chủ động thử scrape mỗi 15 giây. Nếu Node Exporter không phản hồi HTTP sau `scrape_timeout` (mặc định 10 giây), Prometheus ghi nhận scrape thất bại và đặt `up = 0`.

### Các bước thực hiện

**Bước 1:** Dừng Node Exporter
```bash
docker compose stop node-exporter
```

**Bước 2:** Chờ Prometheus scrape
```bash
sleep 20
```

**Bước 3:** Query UP status
```bash
curl -G http://localhost:9090/api/v1/query \
  --data-urlencode 'query=up{job="node-exporter"}' \
  | python3 -m json.tool
```

**Kết quả mong đợi:**
```json
{
    "status": "success",
    "data": {
        "result": [
            {
                "metric": {
                    "__name__": "up",
                    "instance": "node-exporter:9100",
                    "job": "node-exporter"
                },
                "value": [1780283521.653, "0"]
            }
        ]
    }
}
```

Giá trị `"0"` chứng minh Prometheus tự động phát hiện Node Exporter DOWN.

**Kiểm tra trên Web UI:** http://localhost:9090/targets — cột **State** hiển thị **DOWN**.

## 3.10. Kiểm thử phục hồi

### Mục tiêu
Chứng minh Prometheus tự động phát hiện khi Node Exporter khởi động lại.

### Các bước thực hiện

**Bước 1:** Khởi động lại Node Exporter
```bash
docker compose start node-exporter
```

**Bước 2:** Chờ Prometheus scrape
```bash
sleep 20
```

**Bước 3:** Query UP status
```bash
curl -G http://localhost:9090/api/v1/query \
  --data-urlencode 'query=up{job="node-exporter"}' \
  | python3 -m json.tool
```

**Kết quả mong đợi:** Giá trị trở về `"1"`.

Điều này chứng minh kiến trúc Pull có **khả năng tự phục hồi** — không cần restart Prometheus hay cấu hình lại khi target quay lại online.

---

# CHƯƠNG 4: KẾT QUẢ, ĐÁNH GIÁ VÀ KẾT LUẬN

## 4.1. Kết quả đạt được

Qua quá trình triển khai và kiểm thử, đề tài đã đạt được các kết quả sau:

| # | Kết quả | Trạng thái |
|---|---|---|
| 1 | Triển khai thành công Prometheus Server trên Docker (port 9090) | Đạt |
| 2 | Triển khai thành công Node Exporter trên Docker (port 9100) | Đạt |
| 3 | Prometheus scrape Node Exporter qua Docker network sử dụng `node-exporter:9100` | Đạt |
| 4 | Node Exporter expose metrics tại `/metrics` theo Prometheus text format | Đạt |
| 5 | Prometheus target `node-exporter` có trạng thái **UP** khi hoạt động (`up = 1`) | Đạt |
| 6 | Prometheus tự động phát hiện DOWN khi Node Exporter dừng (`up = 0`) | Đạt |
| 7 | Prometheus tự động phục hồi UP khi Node Exporter khởi động lại (`up = 1`) | Đạt |
| 8 | Truy vấn PromQL cho CPU, RAM, disk, network | Đạt |

## 4.2. Hạn chế

1. **Docker Desktop on macOS:** Node Exporter đọc metrics từ Docker VM (Linux) chứ không phải macOS host. Trên Linux trực tiếp, Node Exporter sẽ đọc đầy đủ host metrics.
2. **Không có Alertmanager:** Chưa triển khai cơ chế gửi cảnh báo tự động khi target DOWN.
3. **Không có Grafana:** Chưa có dashboard trực quan cho metrics. Prometheus Web UI có graph nhưng không đẹp bằng Grafana.
4. **Một target duy nhất:** Lab chỉ giám sát một Node Exporter. Môi trường production thường có hàng chục đến hàng nghìn target.
5. **Static configuration:** Sử dụng `static_configs` thủ công. Production thường dùng service discovery tự động.
6. **Không có retention policy tùy chỉnh:** Sử dụng mặc định (15 ngày). Môi trường production có thể cần lưu trữ lâu hơn.

## 4.3. Hướng phát triển

1. **Thêm Grafana Dashboard:** Tạo dashboard trực quan cho CPU, RAM, disk, network với biểu đồ đẹp và có khả năng tương tác.
2. **Thêm Alertmanager:** Cấu hình alert rules để gửi cảnh báo qua email hoặc Slack khi `up = 0` hoặc CPU/RAM vượt ngưỡng.
3. **Giám sát nhiều node:** Triển khai nhiều Node Exporter trên các container khác nhau để minh họa multi-target monitoring.
4. **Triển khai trên 2 VM riêng biệt:** Một VM chạy Prometheus, một VM chạy Node Exporter — mô phỏng production environment thực tế hơn.
5. **Alert rules cho ngưỡng:** Cấu hình Prometheus rules như:
   - `CPU > 90%` trong 5 phút → Alert
   - `RAM > 85%` trong 5 phút → Alert
   - `up == 0` → Alert
6. **Blackbox Exporter:** Giám sát các endpoint HTTP/TCP từ bên ngoài (ping, HTTP check).
7. **Pushgateway:** Hỗ trợ các batch jobs không expose `/metrics` thường xuyên.

## 4.4. Kết luận

Đề tài đã triển khai thành công một lab hoàn chỉnh minh họa kiến trúc Pull của Prometheus với Node Exporter, sử dụng Docker Compose. Qua đó, các kiến thức cốt lõi đã được củng cố:

1. **Kiến trúc Pull:** Hiểu rõ Prometheus chủ động scrape thay vì chờ đợi push — đây là điểm khác biệt nền tảng với các hệ thống giám sát truyền thống.

2. **Time-Series Database:** Hiểu cách Prometheus lưu trữ dữ liệu theo thời gian, khác biệt so với RDBMS.

3. **PromQL:** Sử dụng thành thạo các function `rate()`, `avg by()`, và operators để trích xuất metrics có ý nghĩa từ raw data.

4. **Cơ chế tự phát hiện UP/DOWN:** Prometheus tự động ghi nhận `up = 0` khi target không phản hồi và tự phục hồi `up = 1` khi target quay lại — không cần can thiệp thủ công.

5. **Docker Compose networking:** Hiểu cách service name resolution hoạt động trong Docker bridge network.

Kiến trúc Pull của Prometheus là nền tảng của Cloud Native monitoring và được sử dụng rộng rãi trong các hệ thống Kubernetes hiện đại. Lab này là bước đầu tiên để tiến tới triển khai Prometheus trong môi trường production thực tế với khả năng mở rộng, cảnh báo, và trực quan hóa toàn diện.

---

*Tài liệu tham khảo:*
- Prometheus Documentation: https://prometheus.io/docs/
- Node Exporter GitHub: https://github.com/prometheus/node_exporter
- Docker Compose Documentation: https://docs.docker.com/compose/
- PromQL Reference: https://prometheus.io/docs/prometheus/latest/querying/basics/

*Báo cáo được thực hiện cho môn Quản lý mạng máy tính, Học viện Công nghệ Bưu chính Viễn thông, tháng 06/2026.*
