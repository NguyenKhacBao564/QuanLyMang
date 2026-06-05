# Kịch Bản Thuyết Trình Và Demo

**Đề tài:** Kiến trúc Pull với Prometheus - Node Exporter
**Môn học:** Quản lý mạng máy tính
**Thời lượng:** 5–7 phút
**Sinh viên:** Nguyễn Khắc Bảo — [MÃ SINH VIÊN]

---

## PHẦN 1: THUYẾT TRÌNH (2–3 phút)

### Slide 1 — Giới thiệu (30 giây)

> "Em xin chào thầy/cô và các bạn. Em là Nguyễn Khắc Bảo, mã sinh viên [MÃ SV]. Đề tài báo cáo hôm nay là **Kiến trúc Pull với Prometheus - Node Exporter**, thuộc môn Quản lý mạng máy tính."

---

### Slide 2 — Bối cảnh (45 giây)

> "Trong bối cảnh hệ thống mạng ngày càng phức tạp, việc giám sát trở nên bắt buộc. Các phương pháp truyền thống sử dụng mô hình Push có hạn chế: phải cài agent trên mọi máy, khó mở rộng, và cơ sở dữ liệu quan hệ không phù hợp cho dữ liệu theo thời gian."
>
> "Time-series monitoring ra đời để giải quyết vấn đề này. Prometheus sử dụng kiến trúc Pull — server chủ động lấy dữ liệu từ target qua HTTP, không cần agent trên target."

---

### Slide 3 — Mục tiêu (30 giây)

> "Mục tiêu của em là triển khai một lab hoàn chỉnh với Prometheus Server và Node Exporter trên Docker Compose. Em sẽ cấu hình Prometheus scrape Node Exporter qua port 9100, truy vấn metrics bằng PromQL, và quan trọng nhất — phát hiện trạng thái UP và DOWN tự động khi Node Exporter dừng."

---

### Slide 4 — Kiến trúc (30 giây)

> "Đây là kiến trúc của lab. Prometheus chạy trên port 9090, Node Exporter trên port 9100, cả hai cùng trong một Docker network. Mỗi 15 giây, Prometheus chủ động gửi HTTP GET đến Node Exporter, nhận metrics về và lưu vào TSDB. Điểm quan trọng là chỉ cần mount /proc và /sys — không cần cài thêm gì trên host."

---

### Slide 6 — Luồng hoạt động (30 giây)

> "Luồng hoạt động gồm 5 bước: Node Exporter thu thập OS metrics, expose tại /metrics, Prometheus scrape mỗi 15 giây, lưu vào TSDB, và cuối cùng người dùng truy vấn bằng PromQL. Đặc biệt, Prometheus tự động ghi nhận metric `up` — up=1 nếu scrape thành công, up=0 nếu thất bại."

---

## PHẦN 2: DEMO LIVE (3–4 phút)

### Bước 1: Khởi động lab

**Nói:** "Bây giờ em sẽ demo trực tiếp. Trước tiên, khởi động lab bằng Docker Compose."

```bash
# Trên terminal — chạy từ thư mục project
cd prometheus-node-exporter-lab
docker compose up -d
docker compose ps
```

**Nói:** "Hai container đã chạy. Prometheus trên port 9090, Node Exporter trên port 9100."

---

### Bước 2: Kiểm tra Node Exporter

**Nói:** "Em mở trình duyệt truy cập http://localhost:9100/metrics để xem Node Exporter đang expose những metrics gì."

```
curl -s http://localhost:9100/metrics | head -20
```

**Nói:** "Như các thầy/cô thấy, đây là các metrics theo Prometheus text format: CPU, RAM, network... Mỗi dòng gồm tên metric, labels, và giá trị."

---

### Bước 3: Prometheus UI — Targets UP

**Nói:** "Bây giờ em truy cập giao diện Prometheus tại http://localhost:9090, vào mục Status > Targets."

**Nói:** "Cả hai target đều hiển thị trạng thái UP. Em query metric `up` qua API để xác nhận:"

```bash
curl -G http://localhost:9090/api/v1/query \
  --data-urlencode 'query=up{job="node-exporter"}' | python3 -m json.tool
```

**Nói:** "Giá trị `1` ở đây xác nhận Prometheus đang scrape thành công Node Exporter."

---

### Bước 4: Demo DOWN — Stop Node Exporter

**Nói:** "Bây giờ em sẽ dừng Node Exporter để demo Prometheus phát hiện DOWN."

```bash
docker compose stop node-exporter
```

**Nói:** "Em đã dừng Node Exporter. Chờ 20 giây để Prometheus thực hiện một chu kỳ scrape và phát hiện lỗi."

```bash
sleep 20 && curl -G http://localhost:9090/api/v1/query \
  --data-urlencode 'query=up{job="node-exporter"}' | python3 -m json.tool
```

**Nói:** "Giá trị đã chuyển từ `1` sang `0`. Prometheus tự động phát hiện Node Exporter không phản hồi. Đây chính là sức mạnh của kiến trúc Pull — server chủ động kiểm tra, không cần target gửi heartbeat."

---

### Bước 5: Demo UP Recovery — Start Node Exporter

**Nói:** "Bây giờ em khởi động lại Node Exporter để demo khả năng tự phục hồi."

```bash
docker compose start node-exporter
sleep 20 && curl -G http://localhost:9090/api/v1/query \
  --data-urlencode 'query=up{job="node-exporter"}' | python3 -m json.tool
```

**Nói:** "Giá trị trở về `1`. Prometheus tự động phát hiện Node Exporter online trở lại — không cần restart Prometheus, không cần cấu hình lại."

---

### Bước 6: PromQL Queries

**Nói:** "Cuối cùng, em truy vấn một số metrics bằng PromQL. Tất cả query này được thực hiện trên tab Graph của Prometheus."

| Chỉ số | PromQL | Ghi chú |
|---|---|---|
| CPU Usage % | `100 - rate(node_cpu_seconds_total{mode="idle"}[5m]) * 100` | 5 phút cuối |
| RAM Usage % | `100 * (1 - MemAvailable_bytes / MemTotal_bytes)` | Hiện tại |
| Disk Usage % | `100 * (1 - node_filesystem_avail_bytes / node_filesystem_size_bytes)` | Root fs |
| Network Rx | `rate(node_network_receive_bytes_total[5m])` | bytes/giây |

**Nói:** "Hàm `rate()` tính tốc độ thay đổi trung bình mỗi giây. `[5m]` là lookback window — Prometheus nhìn lại 5 phút để tính toán, giúp tránh artifact từ counter reset."

---

## PHẦN 3: KẾT LUẬN (30 giây)

### Slide 11–12

> "Qua bài thực hành, em đã triển khai thành công kiến trúc Pull của Prometheus với Node Exporter. Lab đạt được: triển khai 2 container bằng Docker Compose, cấu hình scrape qua Docker network, truy vấn metrics bằng PromQL, và tự động phát hiện UP/DOWN."
>
> "Hạn chế hiện tại: chạy trên Docker Desktop macOS nên Node Exporter đọc Docker VM thay vì host vật lý, chưa có Grafana dashboard và Alertmanager. Hướng phát triển tiếp theo là thêm Grafana, Alertmanager, và triển khai trên 2 VM riêng biệt."
>
> "Em xin cảm ơn thầy/cô và các bạn đã lắng nghe. Em sẵn sàng trả lời các câu hỏi."

---

## CÂU HỎI THƯỜNG GẶP VÀ TRẢ LỜI GỢI Ý

### Q1: Tại sao Prometheus sử dụng mô hình Pull thay vì Push?

**A:** Mô hình Pull có 3 ưu điểm chính. Thứ nhất, **không cần cài agent** trên target — chỉ cần target expose endpoint /metrics là được. Thứ hai, **rõ ràng ai scrape ai** — Prometheus luôn biết mình đang giám sát những gì. Thứ ba, **target tự phục hồi** — khi target quay lại online, Prometheus tự động phát hiện mà không cần cấu hình thêm.

Mô hình Push vẫn có vai trò — ví dụ Pushgateway cho batch jobs hoặc khi target nằm sau firewall không cho incoming connections. Nhưng trong hệ thống Cloud Native và Kubernetes, Pull là lựa chọn phổ biến hơn.

---

### Q2: Node Exporter là gì và nó hoạt động như thế nào?

**A:** Node Exporter là một exporter thuộc hệ sinh thái Prometheus. Nó chạy dưới dạng daemon đơn giản, đọc dữ liệu từ /proc và /sys filesystem của Linux — đây là các virtual filesystem chuẩn của kernel, không cần cài thêm thư viện. Sau đó nó expose toàn bộ metrics tại endpoint /metrics theo định dạng Prometheus text format. Prometheus chỉ cần gửi HTTP GET là nhận được dữ liệu.

---

### Q3: Tại sao Node Exporter chạy trên port 9100?

**A:** Port 9100 là port mặc định được quy ước bởi cộng đồng Prometheus cho Node Exporter. Mỗi exporter trong hệ sinh thái Prometheus đều có port mặc định riêng: cAdvisor trên 8080, MySQL Exporter trên 9104, Blackbox Exporter trên 9115... Việc sử dụng port mặc định giúp cấu hình đơn giản hơn.

---

### Q4: Metric `up` có ý nghĩa gì?

**A:** `up` là metric đặc biệt được Prometheus tự động sinh ra cho mỗi target sau mỗi lần scrape. `up=1` nghĩa là target phản hồi HTTP thành công trong lần scrape gần nhất. `up=0` nghĩa là target không phản hồi hoặc trả về lỗi. `up` là metric nền tảng cho mọi alerting rule — khi `up=0`, hệ thống nên gửi cảnh báo ngay.

Lưu ý: `up=1` không có nghĩa target khỏe mạnh hoàn toàn — target có thể phản hồi HTTP nhưng CPU 100%. Cần kết hợp với các metrics khác để đánh giá toàn diện.

---

### Q5: PromQL là gì và tại sao cần nó?

**A:** PromQL (Prometheus Query Language) là ngôn ngữ truy vấn được thiết kế đặc biệt cho dữ liệu time-series. Khác với SQL thông thường, PromQL hỗ trợ các hàm xử lý thời gian như `rate()` (tốc độ thay đổi), `increase()` (tổng tăng), và các toán tử tổng hợp theo labels. Ví dụ: `rate(node_cpu_seconds_total{mode="idle"}[5m])` tính CPU idle rate trong 5 phút cuối — điều này rất khó thực hiện với SQL thông thường.

---

### Q6: Dữ liệu time-series là gì và khác gì dữ liệu quan hệ?

**A:** Dữ liệu time-series là dữ liệu được gắn với timestamp — mỗi điểm dữ liệu có thời gian ghi nhận. Ví dụ: nhiệt độ lúc 10:00, 10:01, 10:02. Time-series database (TSDB) được tối ưu cho loại dữ liệu này: nén hiệu quả bằng delta encoding, truy vấn nhanh theo khoảng thời gian, và hỗ trợ native các phép toán như rate of change.

RDBMS (MySQL, PostgreSQL) lưu dữ liệu theo bảng dòng-cột, không có khái niệm timestamp index tối ưu. Khi truy vấn "CPU trung bình 5 phút qua" trên RDBMS, phải quét toàn bảng và tính toán phức tạp. TSDB như Prometheus chỉ cần đọc block dữ liệu trong khoảng 5 phút là xong.

---

### Q7: Hạn chế của Docker Desktop trên macOS đối với Node Exporter là gì?

**A:** Khi Node Exporter chạy trong Docker Desktop trên macOS, nó không đọc trực tiếp macOS host. Docker Desktop chạy một Linux VM (Docker Desktop VM) ngầm bên trong. Các mount point /proc, /sys, / mà Node Exporter đọc thực chất là của Docker VM, không phải macOS host.

Điều này có nghĩa: metrics CPU, RAM, disk mà Node Exporter thu thập phản ánh tài nguyên của Docker VM, không phải máy macOS thật. Trên Linux trực tiếp, Node Exporter sẽ đọc đầy đủ host metrics. Đây là giới hạn của môi trường lab trên macOS, không phải lỗi của Prometheus hay Node Exporter.

---

### Q8: Sự khác nhau giữa Counter và Gauge?

**A:** Counter là kiểu metric chỉ tăng, không bao giờ giảm — dùng cho các giá trị tích lũy như số request, số bytes đã nhận. Gauge là kiểu metric có thể tăng hoặc giảm — dùng cho các giá trị tức thời như CPU usage %, RAM đã dùng, disk đã dùng. Node Exporter dùng cả hai: `node_cpu_seconds_total` là counter, `node_memory_MemAvailable_bytes` là gauge.

---

### Q9: Prometheus có lưu trữ dữ liệu ở đâu?

**A:** Prometheus sử dụng Time-Series Database (TSDB) nội bộ, lưu trữ dữ liệu trên disk trong thư mục /prometheus (trong container). Dữ liệu được tổ chức thành các block 2 giờ, nén bằng thuật toán chunk, và compaction định kỳ gộp các block nhỏ thành block lớn. Retention mặc định là 15 ngày, có thể tùy chỉnh.

---

### Q10: Scrape_interval và scrape_timeout khác nhau thế nào?

**A:** `scrape_interval` là khoảng thời gian giữa hai lần scrape liên tiếp — mặc định 15 giây. `scrape_timeout` là thời gian tối đa Prometheus chờ phản hồi từ target trong một lần scrape — mặc định 10 giây. Nếu target không phản hồi sau 10 giây, scrape được coi là thất bại và `up=0`. Sau đó Prometheus vẫn tiếp tục thử scrape theo `scrape_interval`.

---

## MẸO KHI THUYẾT TRÌNH

1. **Mở sẵn các tab trình duyệt:** http://localhost:9090, http://localhost:9100/metrics trước khi bắt đầu.
2. **Chạy demo UP trước** để đảm bảo mọi thứ hoạt động, tránh rủi ro khi demo.
3. **Dừng lại ở bước DOWN** đủ lâu để giảng viên quan sát — đây là khoảnh khắc quan trọng nhất của demo.
4. **Sử dụng Makefile** thay vì gõ lệnh dài: `make check-up`, `make full-demo`.
5. **Nếu lỡ quên lệnh**, nhìn vào commands.md hoặc slide 7 — cấu hình đã được ghi rõ ở đó.
