#!/usr/bin/env python3
"""
Generate Bao_cao_Prometheus_Node_Exporter.docx
Vietnamese university report format
"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document()

# ---------------------------------------------------------------------------
# Page setup: A4, margins
# ---------------------------------------------------------------------------
from docx.shared import Inches

for section in doc.sections:
    section.page_width = Inches(8.27)
    section.page_height = Inches(11.69)
    section.left_margin = Cm(3)
    section.right_margin = Cm(2)
    section.top_margin = Cm(2)
    section.bottom_margin = Cm(2)

# ---------------------------------------------------------------------------
# Helper functions
# ---------------------------------------------------------------------------
def set_font(run, name='Times New Roman', size=13, bold=False, italic=False):
    run.font.name = name
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = RGBColor(0, 0, 0)

def set_paragraph_format(para, alignment=WD_ALIGN_PARAGRAPH.JUSTIFY,
                          first_line_indent=Cm(0.74), line_spacing=1.3):
    para.alignment = alignment
    pf = para.paragraph_format
    pf.first_line_indent = first_line_indent
    pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    pf.line_spacing = line_spacing
    pf.space_before = Pt(0)
    pf.space_after = Pt(6)

def add_heading(doc, text, level=1, bold=True, all_caps=False):
    """Add a heading with proper formatting."""
    para = doc.add_paragraph()
    run = para.add_run(text.upper() if all_caps else text)
    if level == 1:
        run.font.name = 'Times New Roman'
        run.font.size = Pt(14)
        run.font.bold = True
    elif level == 2:
        run.font.name = 'Times New Roman'
        run.font.size = Pt(13)
        run.font.bold = True
    else:
        run.font.name = 'Times New Roman'
        run.font.size = Pt(13)
        run.font.bold = True
    run.font.color.rgb = RGBColor(0, 0, 0)
    para.alignment = WD_ALIGN_PARAGRAPH.LEFT
    return para

def add_body(doc, text, indent=True):
    """Add a body paragraph."""
    para = doc.add_paragraph()
    run = para.add_run(text)
    set_font(run, size=13)
    set_paragraph_format(para, first_line_indent=Cm(0.74) if indent else Cm(0))
    return para

def add_code_block(doc, code_text):
    """Add a code block with monospace font."""
    para = doc.add_paragraph()
    run = para.add_run(code_text)
    run.font.name = 'Courier New'
    run.font.size = Pt(10)
    run.font.color.rgb = RGBColor(0, 0, 0)
    para.paragraph_format.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    para.paragraph_format.line_spacing = 1.2
    para.paragraph_format.space_before = Pt(3)
    para.paragraph_format.space_after = Pt(3)
    # Add light gray shading
    pPr = para._p.get_or_add_pPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), 'F0F0F0')
    pPr.append(shd)
    return para

def add_table(doc, headers, rows):
    """Add a formatted table."""
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = 'Table Grid'
    # Header row
    hdr_cells = table.rows[0].cells
    for i, h in enumerate(headers):
        hdr_cells[i].text = h
        run = hdr_cells[i].paragraphs[0].runs[0]
        run.font.name = 'Times New Roman'
        run.font.size = Pt(12)
        run.font.bold = True
        hdr_cells[i].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        # Header shading
        tc = hdr_cells[i]._tc
        tcPr = tc.get_or_add_tcPr()
        shd = OxmlElement('w:shd')
        shd.set(qn('w:val'), 'clear')
        shd.set(qn('w:color'), 'auto')
        shd.set(qn('w:fill'), 'D9E1F2')
        tcPr.append(shd)
    # Data rows
    for ri, row in enumerate(rows):
        cells = table.rows[ri + 1].cells
        for ci, cell_text in enumerate(row):
            cells[ci].text = str(cell_text)
            run = cells[ci].paragraphs[0].runs[0] if cells[ci].paragraphs[0].runs else cells[ci].paragraphs[0].add_run(str(cell_text))
            run.font.name = 'Times New Roman'
            run.font.size = Pt(12)
            cells[ci].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.LEFT
    return table

def add_page_break(doc):
    doc.add_page_break()

def add_blank(doc, count=1):
    for _ in range(count):
        doc.add_paragraph()

# ---------------------------------------------------------------------------
# COVER PAGE
# ---------------------------------------------------------------------------
# Center alignment helper
def add_centered_para(doc, text, font_name='Times New Roman', size=13, bold=False):
    para = doc.add_paragraph()
    run = para.add_run(text)
    run.font.name = font_name
    run.font.size = Pt(size)
    run.font.bold = bold
    para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    para.paragraph_format.space_before = Pt(0)
    para.paragraph_format.space_after = Pt(6)
    return para

def add_cover_line(doc, text, size=13, bold=False):
    para = doc.add_paragraph()
    run = para.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(size)
    run.font.bold = bold
    para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    para.paragraph_format.space_before = Pt(0)
    para.paragraph_format.space_after = Pt(6)
    return para

# BỘ KHOA HỌC VÀ CÔNG NGHỆ
add_blank(doc, 1)
add_centered_para(doc, 'BỘ KHOA HỌC VÀ CÔNG NGHỆ', size=13, bold=True)
add_blank(doc, 1)
add_centered_para(doc, 'HỌC VIỆN CÔNG NGHỆ BƯU CHÍNH VIỄN THÔNG', size=13, bold=True)
add_blank(doc, 2)
add_centered_para(doc, 'BÁO CÁO ĐỒ ÁN MÔN HỌC', size=16, bold=True)
add_blank(doc, 1)
add_centered_para(doc, 'ĐỀ TÀI: KIẾN TRÚC PULL VỚI PROMETHEUS - NODE EXPORTER', size=14, bold=True)
add_blank(doc, 3)

# Info table
info_table = doc.add_table(rows=5, cols=2)
info_table.alignment = WD_TABLE_ALIGNMENT.CENTER
info_data = [
    ('Môn học:', 'Quản lý mạng máy tính'),
    ('Giảng viên hướng dẫn:', '[TÊN GIẢNG VIÊN HƯỚNG DẪN]'),
    ('Sinh viên thực hiện:', 'Nguyễn Khắc Bảo'),
    ('Mã sinh viên:', '[MÃ SINH VIÊN]'),
    ('Nhóm:', '[NHÓM]'),
]
for i, (label, value) in enumerate(info_data):
    row = info_table.rows[i]
    row.cells[0].text = label
    row.cells[1].text = value
    for cell in row.cells:
        for run in cell.paragraphs[0].runs:
            run.font.name = 'Times New Roman'
            run.font.size = Pt(13)
    row.cells[0].paragraphs[0].runs[0].font.bold = True

add_blank(doc, 3)
add_centered_para(doc, 'TP. Hồ Chí Minh, tháng 06/2026', size=13)

add_page_break(doc)

# ---------------------------------------------------------------------------
# TABLE OF CONTENTS (manual)
# ---------------------------------------------------------------------------
add_heading(doc, 'MỤC LỤC', level=1, all_caps=True)
add_blank(doc)

toc_items = [
    ('CHƯƠNG 1:', 'TỔNG QUAN ĐỀ TÀI'),
    ('1.1.', 'Bối cảnh'),
    ('1.2.', 'Mục tiêu đề tài'),
    ('1.3.', 'Phạm vi triển khai'),
    ('CHƯƠNG 2:', 'CƠ SỞ LÝ THUYẾT'),
    ('2.1.', 'Tổng quan về giám sát hệ thống'),
    ('2.2.', 'Time-Series Database (TSDB)'),
    ('2.3.', 'Prometheus'),
    ('2.4.', 'Kiến trúc Pull trong Prometheus'),
    ('2.5.', 'Node Exporter'),
    ('2.6.', 'File cấu hình prometheus.yml'),
    ('2.7.', 'PromQL (Prometheus Query Language)'),
    ('2.8.', 'Ý nghĩa chỉ số up'),
    ('2.9.', 'Các metric hệ thống quan trọng'),
    ('CHƯƠNG 3:', 'THIẾT KẾ VÀ TRIỂN KHAI HỆ THỐNG'),
    ('3.1.', 'Mô hình kiến trúc'),
    ('3.2.', 'Cấu trúc thư mục project'),
    ('3.3.', 'Cấu hình Docker Compose'),
    ('3.4.', 'Cấu hình prometheus.yml'),
    ('3.5.', 'Khởi chạy hệ thống'),
    ('3.6.', 'Kiểm tra Node Exporter metrics'),
    ('3.7.', 'Kiểm tra Prometheus Target UP'),
    ('3.8.', 'Truy vấn PromQL'),
    ('3.9.', 'Kiểm thử bẫy lỗi DOWN'),
    ('3.10.', 'Kiểm thử phục hồi'),
    ('CHƯƠNG 4:', 'KẾT QUẢ, ĐÁNH GIÁ VÀ KẾT LUẬN'),
    ('4.1.', 'Kết quả đạt được'),
    ('4.2.', 'Hạn chế'),
    ('4.3.', 'Hướng phát triển'),
    ('4.4.', 'Kết luận'),
]

for num, title in toc_items:
    para = doc.add_paragraph()
    run1 = para.add_run(num + ' ')
    run1.font.name = 'Times New Roman'
    run1.font.size = Pt(13)
    run1.font.bold = num.startswith('CHƯƠNG')
    run2 = para.add_run(title)
    run2.font.name = 'Times New Roman'
    run2.font.size = Pt(13)
    run2.font.bold = num.startswith('CHƯƠNG')
    para.paragraph_format.space_after = Pt(3)

add_page_break(doc)

# ---------------------------------------------------------------------------
# CHAPTER 1
# ---------------------------------------------------------------------------
add_heading(doc, 'CHƯƠNG 1: TỔNG QUAN ĐỀ TÀI', level=1, all_caps=True)
add_blank(doc)

add_heading(doc, '1.1. Bối cảnh', level=2)
add_body(doc,
    'Trong bối cảnh công nghệ thông tin hiện đại, các hệ thống mạng và trung tâm dữ liệu ngày càng '
    'phức tạp với số lượng server, dịch vụ và thiết bị mạng tăng theo cấp số nhân. Việc giám sát '
    '(monitoring) toàn bộ hạ tầng trở thành yêu cầu bắt buộc đối với bất kỳ tổ chức nào muốn đảm bảo '
    'chất lượng dịch vụ (QoS), sẵn sàng cao (high availability) và phát hiện sự cố kịp thời.')

add_heading(doc, '1.1.1. Hạn chế của các phương pháp giám sát truyền thống', level=2)
add_body(doc,
    'Các công cụ giám sát truyền thống thường sử dụng mô hình Push hoặc dựa trên cơ chế truy vấn '
    'cơ sở dữ liệu quan hệ (RDBMS-style monitoring). Những phương pháp này gặp một số hạn chế đáng kể '
    'khi áp dụng cho các kiến trúc cloud-native và microservice:')

bullets_ch1_1 = [
    'Phải cài đặt agent trên mọi máy cần giám sát, tạo ra chi phí vận hành và bảo trì lớn.',
    'Khó mở rộng (scalability) khi số lượng máy chủ tăng lên hàng trăm hoặc hàng nghìn.',
    'Cơ sở dữ liệu quan hệ (RDBMS) không phù hợp cho dữ liệu chuỗi thời gian (time-series data), '
     'dẫn đến hiệu suất kém khi truy vấn lịch sử hoặc tính toán tốc độ thay đổi.',
    'Khó đảm bảo tính bảo mật khi agent gửi dữ liệu ra bên ngoài qua mạng.',
]
for b in bullets_ch1_1:
    para = doc.add_paragraph(style='List Bullet')
    run = para.add_run(b)
    set_font(run, size=13)
    set_paragraph_format(para, first_line_indent=Cm(0.74), alignment=WD_ALIGN_PARAGRAPH.JUSTIFY)

add_heading(doc, '1.1.2. Tại sao giám sát theo chuỗi thời gian (time-series monitoring) quan trọng', level=2)
add_body(doc,
    'Dữ liệu giám sát hệ thống có đặc điểm liên tục theo thời gian — mỗi điểm dữ liệu đi kèm với '
    'một dấu thời gian. Time-Series Database (TSDB) được thiết kế đặc biệt cho loại dữ liệu này, '
    'hỗ trợ nén dữ liệu hiệu quả, truy vấn nhanh theo khoảng thời gian, và các phép toán như rate(), '
    'increase(), predict_linear(). Prometheus là hệ thống tiêu biểu sử dụng mô hình này.')

add_heading(doc, '1.1.3. Nhu cầu giám sát các chỉ số hệ thống', level=2)
add_body(doc,
    'Một hệ thống giám sát toàn diện cần theo dõi: CPU (phát hiện quá tải xử lý), RAM '
    '(phát hiện rò rỉ bộ nhớ), Disk (theo dõi dung lượng, tránh đầy ổ), Network '
    '(theo dõi lưu lượng vào/ra), và Service Availability (biết khi nào dịch vụ ngừng hoạt động).')

add_heading(doc, '1.2. Mục tiêu đề tài', level=2)
bullets_ch1_2 = [
    'Triển khai Prometheus Server — hệ thống giám sát và cảnh báo mã nguồn mở sử dụng kiến trúc Pull.',
    'Triển khai Node Exporter — agent thu thập metrics cấp hệ điều hành.',
    'Đảm bảo Node Exporter expose metrics trên TCP port 9100.',
    'Cấu hình prometheus.yml để Prometheus scrape từ Node Exporter qua Docker network sử dụng '
     'tên service node-exporter:9100.',
    'Sử dụng PromQL để truy vấn trạng thái hệ thống.',
    'Xác minh target có trạng thái UP khi Node Exporter hoạt động.',
    'Dừng Node Exporter và xác minh target chuyển sang DOWN.',
]
for b in bullets_ch1_2:
    para = doc.add_paragraph(style='List Number')
    run = para.add_run(b)
    set_font(run, size=13)
    set_paragraph_format(para, first_line_indent=Cm(0.74), alignment=WD_ALIGN_PARAGRAPH.JUSTIFY)

add_heading(doc, '1.3. Phạm vi triển khai', level=2)
add_body(doc,
    'Đây là môi trường lab mô phỏng kiến trúc Pull với một Prometheus server và một monitored node '
    'trên Docker Compose. Trên macOS với Docker Desktop, Node Exporter đọc metrics từ Docker VM '
    '(Linux) thay vì host vật lý. Trong môi trường production thực tế, Prometheus thường chạy trên '
    'một server riêng và Node Exporter chạy trên các máy cần giám sát.')

add_page_break(doc)

# ---------------------------------------------------------------------------
# CHAPTER 2
# ---------------------------------------------------------------------------
add_heading(doc, 'CHƯƠNG 2: CƠ SỞ LÝ THUYẾT', level=1, all_caps=True)
add_blank(doc)

add_heading(doc, '2.1. Tổng quan về giám sát hệ thống', level=2)
add_body(doc,
    'Giám sát hệ thống (system monitoring) là quá trình thu thập, phân tích và báo cáo các '
    'thông số hoạt động của hệ thống máy tính và mạng. Mục tiêu chính: phát hiện sự cố sớm, '
    'đảm bảo SLA, lập kế hoạch capacity, và forensic analysis.')

add_heading(doc, '2.2. Time-Series Database (TSDB)', level=2)
add_body(doc,
    'Time-Series Database là loại cơ sở dữ liệu được tối ưu hóa để lưu trữ và truy vấn dữ liệu '
    'theo chuỗi thời gian. Prometheus sử dụng TSDB nội bộ với định dạng lưu trữ trên disk dạng '
    'block (2 giờ/block), hỗ trợ nén dữ liệu cũ thành các block lớn hơn (compaction).')
add_blank(doc)

add_table(doc,
    ['Tiêu chí', 'RDBMS', 'Time-Series DB'],
    [
        ('Mô hình dữ liệu', 'Bảng, hàng, cột', 'Chuỗi thời gian (timestamp + value)'),
        ('Truy vấn theo thời gian', 'Chậm (quét toàn bảng)', 'Nhanh (index theo thời gian)'),
        ('Nén dữ liệu', 'Không tối ưu', 'Tối ưu (delta encoding, chunks)'),
        ('Ví dụ', 'MySQL, PostgreSQL', 'Prometheus TSDB, InfluxDB'),
    ]
)
add_blank(doc)

add_heading(doc, '2.3. Prometheus', level=2)
add_body(doc,
    'Prometheus là hệ thống giám sát và cảnh báo mã nguồn mở, ban đầu được phát triển tại '
    'SoundCloud (2012) và hiện là dự án thuộc CNCF. Prometheus nổi tiếng với mô hình Pull, '
    'PromQL mạnh mẽ, và hệ sinh thái phong phú. Triết lý thiết kế: "You can\'t control what '
    'you can\'t measure".')

add_heading(doc, '2.4. Kiến trúc Pull trong Prometheus', level=2)
add_body(doc,
    'Kiến trúc Pull hoạt động theo chu kỳ: (1) Tại mỗi scrape_interval (mặc định 15 giây), '
    'Prometheus gửi HTTP GET đến target; (2) Target trả về metrics theo Prometheus text format; '
    '(3) Prometheus ghi vào TSDB và ghi nhận metric up: up=1 nếu thành công, up=0 nếu thất bại.')

add_body(doc, 'So sánh Push vs Pull model:', indent=False)
add_body(doc,
    'Mô hình Push (Nagios, Zabbix agent): Agent chủ động gửi dữ liệu đến server. '
    'Mô hình Pull (Prometheus): Server chủ động kết nối đến target và lấy dữ liệu qua HTTP. '
    'Pull model có ưu điểm: decoupled architecture, canary-friendly, health self-reporting.')

add_heading(doc, '2.5. Node Exporter', level=2)
add_body(doc,
    'Node Exporter là exporter thuộc hệ sinh thái Prometheus, thu thập các metrics ở cấp độ '
    'hệ điều hành (OS-level) và expose qua HTTP endpoint /metrics. Nó tận dụng các virtual '
    'filesystems của Linux (/proc, /sys, /) để đọc dữ liệu mà không cần cài thêm thư viện.')
add_blank(doc)
add_table(doc,
    ['Collector', 'Metric prefix', 'Mô tả'],
    [
        ('CPU', 'node_cpu_seconds_total', 'Thời gian CPU theo từng mode'),
        ('Memory', 'node_memory_Mem*_bytes', 'Thông tin RAM'),
        ('Disk', 'node_disk_*', 'Dung lượng và I/O disk'),
        ('Network', 'node_network_*', 'Lưu lượng mạng'),
        ('Load Average', 'node_load*', 'Tải hệ thống 1/5/15 phút'),
    ]
)
add_blank(doc)

add_heading(doc, '2.6. File cấu hình prometheus.yml', level=2)
add_body(doc,
    'File prometheus.yml là file cấu hình chính của Prometheus. scrape_interval: 15s là '
    'khoảng thời gian Prometheus scrape mỗi target. targets: ["node-exporter:9100"] sử dụng '
    'service name thay vì IP cố định — Docker Compose tự động resolve trong cùng bridge network.')
add_blank(doc)
add_code_block(doc,
    'global:\n'
    '  scrape_interval: 15s\n'
    '  evaluation_interval: 15s\n\n'
    'scrape_configs:\n'
    '  - job_name: "prometheus"\n'
    '    static_configs:\n'
    '      - targets: ["localhost:9090"]\n\n'
    '  - job_name: "node-exporter"\n'
    '    static_configs:\n'
    '      - targets: ["node-exporter:9100"]'
)
add_blank(doc)

add_heading(doc, '2.7. PromQL (Prometheus Query Language)', level=2)
add_body(doc,
    'PromQL là ngôn ngữ truy vấn của Prometheus, hỗ trợ instant query, range query, '
    'và các hàm như rate(), increase(), avg(), sum(). Ví dụ: '
    'rate(node_cpu_seconds_total{mode="idle"}[5m]) tính tốc độ thay đổi CPU idle trong 5 phút cuối.')

add_heading(doc, '2.8. Ý nghĩa chỉ số up', level=2)
add_body(doc,
    'Metric up là metric đặc biệt được Prometheus tự động sinh ra cho mỗi target: up=1 nghĩa '
    'là target phản hồi thành công trong lần scrape gần nhất; up=0 nghĩa là target không '
    'phản hồi hoặc trả về lỗi. Ứng dụng: alerting khi up==0, dashboard health, SLA reporting.')

add_heading(doc, '2.9. Các metric hệ thống quan trọng', level=2)
add_body(doc,
    'CPU: node_cpu_seconds_total (counter) — đếm tổng thời gian CPU theo từng mode '
    '(idle, user, system, iowait, irq, softirq). '
    'RAM: node_memory_MemTotal_bytes và node_memory_MemAvailable_bytes (gauge). '
    'Disk: node_filesystem_size_bytes và node_filesystem_avail_bytes. '
    'Network: node_network_receive_bytes_total và node_network_transmit_bytes_total (counter).')
add_blank(doc)

add_table(doc,
    ['Metric', 'Kiểu', 'PromQL'],
    [
        ('CPU Idle %', 'Gauge', 'rate(node_cpu_seconds_total{mode="idle"}[5m]) * 100'),
        ('CPU Usage %', 'Gauge', '100 - rate(node_cpu_seconds_total{mode="idle"}[5m]) * 100'),
        ('RAM Usage %', 'Gauge', '100 * (1 - MemAvailable / MemTotal)'),
        ('Disk Usage %', 'Gauge', '100 * (1 - avail / size)'),
        ('Network Rx Rate', 'Gauge', 'rate(node_network_receive_bytes_total[5m])'),
        ('Network Tx Rate', 'Gauge', 'rate(node_network_transmit_bytes_total[5m])'),
    ]
)

add_page_break(doc)

# ---------------------------------------------------------------------------
# CHAPTER 3
# ---------------------------------------------------------------------------
add_heading(doc, 'CHƯƠNG 3: THIẾT KẾ VÀ TRIỂN KHAI HỆ THỐNG', level=1, all_caps=True)
add_blank(doc)

add_heading(doc, '3.1. Mô hình kiến trúc', level=2)
add_code_block(doc,
    'Docker Network (prometheus-net)\n\n'
    '+---------------------------+     HTTP GET /metrics\n'
    '|   Prometheus Server       |<----------------------------+\n'
    '|      port 9090            |        Pull (15s)           |\n'
    '|  +--------------------+  |                              |\n'
    '|  | TSDB Storage       |  |   +---------------------+    |\n'
    '|  | PromQL Engine     |  |   |   Node Exporter     |    |\n'
    '|  | Web UI + API      |  |   |   port 9100         |    |\n'
    '|  | Alert Engine      |  |   |   /metrics          |    |\n'
    '|  +--------------------+  |   +---------------------+    |\n'
    '+---------------------------+                              '
)
add_blank(doc)
add_body(doc,
    'Luồng: Node Exporter đọc /proc, /sys và expose tại http://node-exporter:9100/metrics. '
    'Prometheus mỗi 15s gửi HTTP GET, parse, ghi vào TSDB, ghi nhận up metric. '
    'Người dùng truy vấn qua Web UI hoặc API HTTP.')

add_heading(doc, '3.2. Cấu trúc thư mục project', level=2)
add_table(doc,
    ['File/Folder', 'Mô tả'],
    [
        ('docker-compose.yml', 'Định nghĩa 2 container Prometheus + Node Exporter'),
        ('prometheus.yml', 'Cấu hình scrape targets'),
        ('Makefile', 'Shortcuts: up, down, logs, check-up, full-demo'),
        ('scripts/', 'check_up.sh, test_down.sh, test_recover.sh, full_demo.sh'),
        ('assets/screenshots/', 'SCREENSHOT_CHECKLIST.md — checklist 12 screenshots'),
        ('README.md', 'Tài liệu tiếng Anh'),
        ('REPORT.md', 'Báo cáo tiếng Việt (markdown)'),
        ('commands.md', 'Danh sách tất cả lệnh terminal'),
    ]
)
add_blank(doc)

add_heading(doc, '3.3. Cấu hình Docker Compose', level=2)
add_body(doc,
    'File docker-compose.yml định nghĩa 2 service trong bridge network prometheus-net. '
    'Node Exporter mount /proc, /sys, / từ host (read-only) để đọc OS metrics. '
    'Prometheus mount prometheus.yml để cấu hình scrape. '
    'restart: unless-stopped đảm bảo container tự khởi động lại khi Docker restart.')
add_blank(doc)
add_code_block(doc,
    'services:\n'
    '  prometheus:\n'
    '    image: prom/prometheus:latest\n'
    '    ports: ["9090:9090"]\n'
    '    volumes: ["./prometheus.yml:/etc/prometheus/prometheus.yml:ro"]\n'
    '    networks: [prometheus-net]\n\n'
    '  node-exporter:\n'
    '    image: prom/node-exporter:latest\n'
    '    ports: ["9100:9100"]\n'
    '    volumes:\n'
    '      - /proc:/host/proc:ro\n'
    '      - /sys:/host/sys:ro\n'
    '      - /:/rootfs:ro\n'
    '    networks: [prometheus-net]'
)
add_blank(doc)

add_heading(doc, '3.4. Cấu hình prometheus.yml', level=2)
add_body(doc,
    'scrape_interval: 15s là khoảng thời gian Prometheus scrape mỗi target. '
    'targets: ["node-exporter:9100"] sử dụng Docker service name — Docker DNS tự động '
    'resolve node-exporter thành IP của container trong cùng network. '
    'Job prometheus scrape chính nó (localhost:9090) để self-monitoring.')
add_blank(doc)
add_code_block(doc,
    'global:\n'
    '  scrape_interval: 15s\n'
    '  evaluation_interval: 15s\n\n'
    'scrape_configs:\n'
    '  - job_name: "prometheus"\n'
    '    static_configs:\n'
    '      - targets: ["localhost:9090"]\n\n'
    '  - job_name: "node-exporter"\n'
    '    static_configs:\n'
    '      - targets: ["node-exporter:9100"]'
)
add_blank(doc)

add_heading(doc, '3.5. Khởi chạy hệ thống', level=2)
add_code_block(doc,
    'docker compose config    # Validate config\n'
    'docker compose up -d     # Start containers\n'
    'docker compose ps       # Check status'
)
add_blank(doc)
add_body(doc,
    'Kết quả: prometheus trên port 9090, node-exporter trên port 9100. '
    'Cả hai cùng trong network prometheus-net nên giao tiếp được qua service name.')

add_heading(doc, '3.6. Kiểm tra Node Exporter metrics', level=2)
add_body(doc,
    'Trình duyệt: http://localhost:9100/metrics hoặc terminal: '
    'curl -s http://localhost:9100/metrics | head -30. '
    'Kết quả: text metrics theo Prometheus format với các metric như '
    'node_cpu_seconds_total, node_memory_MemTotal_bytes, node_network_receive_bytes_total.')

add_heading(doc, '3.7. Kiểm tra Prometheus Target UP', level=2)
add_body(doc,
    'Trình duyệt: http://localhost:9090/targets — cả hai job hiển thị state UP. '
    'API: curl -G http://localhost:9090/api/v1/query '
    '--data-urlencode \'query=up{job="node-exporter"}\' | python3 -m json.tool. '
    'Kết quả: value: "1" xác nhận Prometheus scrape thành công.')

add_heading(doc, '3.8. Truy vấn PromQL', level=2)
add_table(doc,
    ['Chỉ số', 'PromQL'],
    [
        ('UP/DOWN', 'up{job="node-exporter"}'),
        ('CPU Idle % (5 phút)', 'avg by (instance) (rate(node_cpu_seconds_total{mode="idle"}[5m])) * 100'),
        ('CPU Usage % (5 phút)', '100 - avg by (instance) (rate(node_cpu_seconds_total{mode="idle"}[5m])) * 100'),
        ('RAM Usage (%)', '100 * (1 - node_memory_MemAvailable_bytes / node_memory_MemTotal_bytes)'),
        ('Disk Usage (%)', '100 * (1 - node_filesystem_avail_bytes / node_filesystem_size_bytes)'),
        ('Network Rx Rate', 'rate(node_network_receive_bytes_total[5m])'),
        ('Network Tx Rate', 'rate(node_network_transmit_bytes_total[5m])'),
    ]
)
add_blank(doc)

add_heading(doc, '3.9. Kiểm thử bẫy lỗi DOWN', level=2)
add_body(doc,
    'Bước 1: docker compose stop node-exporter (dừng Node Exporter). '
    'Bước 2: sleep 20 (chờ Prometheus scrape — scrape_interval=15s). '
    'Bước 3: Query up metric — kết quả value: "0". '
    'Prometheus tự động phát hiện Node Exporter không phản hồi và ghi nhận up=0. '
    'Web UI: http://localhost:9090/targets hiển thị DOWN ở cột State.')

add_heading(doc, '3.10. Kiểm thử phục hồi', level=2)
add_body(doc,
    'Bước 1: docker compose start node-exporter (khởi động lại). '
    'Bước 2: sleep 20 (chờ Prometheus scrape). '
    'Bước 3: Query up metric — kết quả value: "1". '
    'Prometheus tự động phát hiện Node Exporter trở lại online và ghi nhận up=1. '
    'Điều này chứng minh kiến trúc Pull có khả năng tự phục hồi.')

add_page_break(doc)

# ---------------------------------------------------------------------------
# CHAPTER 4
# ---------------------------------------------------------------------------
add_heading(doc, 'CHƯƠNG 4: KẾT QUẢ, ĐÁNH GIÁ VÀ KẾT LUẬN', level=1, all_caps=True)
add_blank(doc)

add_heading(doc, '4.1. Kết quả đạt được', level=2)
add_table(doc,
    ['#', 'Kết quả', 'Trạng thái'],
    [
        ('1', 'Triển khai Prometheus Server trên Docker (port 9090)', 'Đạt'),
        ('2', 'Triển khai Node Exporter trên Docker (port 9100)', 'Đạt'),
        ('3', 'Prometheus scrape qua Docker network (node-exporter:9100)', 'Đạt'),
        ('4', 'Node Exporter expose /metrics theo Prometheus format', 'Đạt'),
        ('5', 'Target UP (up=1) khi Node Exporter hoạt động', 'Đạt'),
        ('6', 'Target DOWN (up=0) khi Node Exporter dừng', 'Đạt'),
        ('7', 'Tự phục hồi UP khi Node Exporter khởi động lại', 'Đạt'),
        ('8', 'Truy vấn PromQL: CPU, RAM, disk, network', 'Đạt'),
    ]
)
add_blank(doc)

add_heading(doc, '4.2. Hạn chế', level=2)
bullets_ch4_2 = [
    'Docker Desktop on macOS: Node Exporter đọc Docker VM metrics thay vì macOS host.',
    'Chưa triển khai Alertmanager để gửi cảnh báo tự động khi target DOWN.',
    'Chưa triển khai Grafana — chỉ có Prometheus Web UI (graph cơ bản).',
    'Chỉ một target duy nhất. Production cần hàng chục đến hàng nghìn target.',
    'Static configuration thủ công, chưa dùng service discovery.',
    'Chưa có alert rules cho ngưỡng CPU/RAM/disk.',
]
for b in bullets_ch4_2:
    para = doc.add_paragraph(style='List Bullet')
    run = para.add_run(b)
    set_font(run, size=13)
    set_paragraph_format(para, first_line_indent=Cm(0.74), alignment=WD_ALIGN_PARAGRAPH.JUSTIFY)

add_heading(doc, '4.3. Hướng phát triển', level=2)
bullets_ch4_3 = [
    'Thêm Grafana Dashboard cho trực quan hóa metrics.',
    'Thêm Alertmanager gửi cảnh báo qua email/Slack khi up=0 hoặc ngưỡng vượt.',
    'Giám sát nhiều Node Exporter trên nhiều container/VM.',
    'Triển khai trên 2 VM riêng biệt (1 Prometheus server + 1 target).',
    'Cấu hình alert rules cho ngưỡng CPU>90%, RAM>85%.',
    'Thêm Blackbox Exporter để giám sát HTTP/TCP endpoints từ bên ngoài.',
    'Thêm Pushgateway cho batch jobs.',
]
for b in bullets_ch4_3:
    para = doc.add_paragraph(style='List Bullet')
    run = para.add_run(b)
    set_font(run, size=13)
    set_paragraph_format(para, first_line_indent=Cm(0.74), alignment=WD_ALIGN_PARAGRAPH.JUSTIFY)

add_heading(doc, '4.4. Kết luận', level=2)
add_body(doc,
    'Đề tài đã triển khai thành công một lab hoàn chỉnh minh họa kiến trúc Pull của Prometheus '
    'với Node Exporter trên Docker Compose. Qua quá trình thực hiện, các kiến thức cốt lõi đã '
    'được củng cố: kiến trúc Pull (Prometheus chủ động scrape thay vì chờ đợi push), '
    'Time-Series Database (lưu trữ dữ liệu theo thời gian), PromQL (truy vấn time-series), '
    'cơ chế tự phát hiện UP/DOWN, và Docker Compose networking.')
add_blank(doc)
add_body(doc,
    'Kiến trúc Pull của Prometheus là nền tảng của Cloud Native monitoring và được sử dụng '
    'rộng rãi trong các hệ thống Kubernetes hiện đại. Lab này là bước đầu tiên để tiến tới '
    'triển khai Prometheus trong môi trường production thực tế với khả năng mở rộng, '
    'cảnh báo, và trực quan hóa toàn diện.')

add_page_break(doc)

# ---------------------------------------------------------------------------
# REFERENCES
# ---------------------------------------------------------------------------
add_heading(doc, 'TÀI LIỆU THAM KHẢO', level=1, all_caps=True)
add_blank(doc)
refs = [
    'Prometheus Documentation. Available at: https://prometheus.io/docs/',
    'Node Exporter GitHub Repository. Available at: https://github.com/prometheus/node_exporter',
    'Docker Compose Documentation. Available at: https://docs.docker.com/compose/',
    'PromQL Reference. Available at: https://prometheus.io/docs/prometheus/latest/querying/basics/',
    'The Prometheus Time-Series Database. Available at: https://prometheus.io/docs/prometheus/latest/storage/',
]
for i, ref in enumerate(refs, 1):
    para = doc.add_paragraph()
    run = para.add_run(f'[{i}] {ref}')
    set_font(run, size=12)
    set_paragraph_format(para, first_line_indent=Cm(-0.74), alignment=WD_ALIGN_PARAGRAPH.LEFT)
    para.paragraph_format.left_indent = Cm(0.74)
    para.paragraph_format.space_after = Pt(6)

# ---------------------------------------------------------------------------
# Save
# ---------------------------------------------------------------------------
out_path = '/Users/nguyen_bao/Documents/PTIT/nam4/Quanlymang/Prometheus/prometheus-node-exporter-lab/deliverables/Bao_cao_Prometheus_Node_Exporter.docx'
doc.save(out_path)
print(f'Saved: {out_path}')
