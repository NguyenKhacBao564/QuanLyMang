#!/usr/bin/env python3
"""
Generate Slide_Prometheus_Node_Exporter.pptx
Vietnamese university presentation, 12 slides
"""
from pptx import Presentation
from pptx.util import Inches, Pt, Cm
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import copy

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# ---------------------------------------------------------------------------
# Color palette
# ---------------------------------------------------------------------------
DARK_BLUE  = RGBColor(0x1F, 0x38, 0x64)   # #1F3864
MID_BLUE   = RGBColor(0x2E, 0x74, 0xB5)   # #2E74B5
LIGHT_BLUE = RGBColor(0xBD, 0xD7, 0xEE)   # #BDD7EE
WHITE      = RGBColor(0xFF, 0xFF, 0xFF)
BLACK      = RGBColor(0x00, 0x00, 0x00)
GRAY       = RGBColor(0x59, 0x59, 0x59)
GREEN      = RGBColor(0x37, 0x86, 0x3F)
RED        = RGBColor(0xC0, 0x00, 0x00)
YELLOW     = RGBColor(0xFF, 0xC0, 0x00)

# ---------------------------------------------------------------------------
# Helper functions
# ---------------------------------------------------------------------------
def blank_slide(prs):
    blank_layout = prs.slide_layouts[6]
    return prs.slides.add_slide(blank_layout)

def add_rect(slide, x, y, w, h, fill_color=None, line_color=None, line_width=Pt(0)):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, h)
    if fill_color:
        shape.fill.solid()
        shape.fill.fore_color.rgb = fill_color
    else:
        shape.fill.background()
    if line_color:
        shape.line.color.rgb = line_color
        shape.line.width = line_width
    else:
        shape.line.fill.background()
    return shape

def add_text_box(slide, text, x, y, w, h,
                 font_name='Times New Roman', font_size=Pt(20),
                 bold=False, italic=False, color=BLACK,
                 align=PP_ALIGN.LEFT, wrap=True,
                 v_anchor=MSO_ANCHOR.TOP):
    txBox = slide.shapes.add_textbox(x, y, w, h)
    tf = txBox.text_frame
    tf.word_wrap = wrap
    tf.auto_size = None
    p = tf.paragraphs[0]
    p.alignment = align
    p.space_before = Pt(0)
    p.space_after = Pt(0)
    run = p.add_run()
    run.text = text
    run.font.name = font_name
    run.font.size = font_size
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color
    return txBox

def add_code_text_box(slide, text, x, y, w, h):
    txBox = slide.shapes.add_textbox(x, y, w, h)
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.LEFT
    run = p.add_run()
    run.text = text
    run.font.name = 'Courier New'
    run.font.size = Pt(13)
    run.font.color.rgb = BLACK
    return txBox

def add_bullet_box(slide, items, x, y, w, h,
                   font_name='Times New Roman', font_size=Pt(18),
                   color=BLACK, spacing=Pt(8)):
    txBox = slide.shapes.add_textbox(x, y, w, h)
    tf = txBox.text_frame
    tf.word_wrap = True
    first = True
    for item in items:
        if first:
            p = tf.paragraphs[0]
            first = False
        else:
            p = tf.add_paragraph()
        p.space_before = Pt(0)
        p.space_after = spacing
        run = p.add_run()
        run.text = '  \u2022  ' + item
        run.font.name = font_name
        run.font.size = font_size
        run.font.color.rgb = color
    return txBox

def add_header_bar(slide, title, subtitle=None):
    """Dark blue header bar at top."""
    bar = add_rect(slide,
                   Inches(0), Inches(0),
                   Inches(13.333), Inches(1.3),
                   fill_color=DARK_BLUE)
    add_text_box(slide, title,
                 Inches(0.4), Inches(0.1),
                 Inches(12.5), Inches(0.9),
                 font_size=Pt(30), bold=True,
                 color=WHITE, align=PP_ALIGN.LEFT)
    if subtitle:
        add_text_box(slide, subtitle,
                     Inches(0.4), Inches(0.85),
                     Inches(12.5), Inches(0.4),
                     font_size=Pt(16), italic=True,
                     color=LIGHT_BLUE, align=PP_ALIGN.LEFT)

def add_footer(slide, text='Môn: Quản lý mạng máy tính  |  Prometheus - Node Exporter Lab'):
    bar = add_rect(slide,
                   Inches(0), Inches(7.1),
                   Inches(13.333), Inches(0.4),
                   fill_color=DARK_BLUE)
    add_text_box(slide, text,
                 Inches(0.3), Inches(7.1),
                 Inches(12.7), Inches(0.4),
                 font_size=Pt(11), color=WHITE, align=PP_ALIGN.CENTER)

def add_page_num(slide, num):
    add_text_box(slide, f'{num} / 12',
                 Inches(12.3), Inches(7.15),
                 Inches(0.8), Inches(0.3),
                 font_size=Pt(10), color=WHITE, align=PP_ALIGN.RIGHT)

def add_content_bg(slide):
    """Light gray content area."""
    add_rect(slide,
             Inches(0), Inches(1.3),
             Inches(13.333), Inches(5.8),
             fill_color=RGBColor(0xF5, 0xF5, 0xF5))

# =============================================================================
# SLIDE 1: Title
# =============================================================================
slide = blank_slide(prs)
add_rect(slide, Inches(0), Inches(0), Inches(13.333), Inches(7.5), fill_color=DARK_BLUE)

# Accent line
add_rect(slide, Inches(0), Inches(3.5), Inches(13.333), Inches(0.05), fill_color=YELLOW)

add_text_box(slide, 'BÁO CÁO ĐỒ ÁN MÔN HỌC',
             Inches(1), Inches(0.8),
             Inches(11.3), Inches(0.7),
             font_size=Pt(18), color=LIGHT_BLUE, align=PP_ALIGN.CENTER)

add_text_box(slide,
             'KIẾN TRÚC PULL VỚI\nPROMETHEUS - NODE EXPORTER',
             Inches(1), Inches(1.8),
             Inches(11.3), Inches(1.8),
             font_size=Pt(42), bold=True, color=WHITE, align=PP_ALIGN.CENTER)

add_text_box(slide, 'Môn học: Quản lý mạng máy tính',
             Inches(1), Inches(4.0),
             Inches(11.3), Inches(0.5),
             font_size=Pt(22), color=YELLOW, align=PP_ALIGN.CENTER)

add_text_box(slide, 'Sinh viên: Nguyễn Khắc Bảo  |  [MÃ SINH VIÊN]',
             Inches(1), Inches(4.7),
             Inches(11.3), Inches(0.5),
             font_size=Pt(18), color=WHITE, align=PP_ALIGN.CENTER)

add_text_box(slide, 'Hướng dẫn: [TÊN GIẢNG VIÊN HƯỚNG DẪN]',
             Inches(1), Inches(5.3),
             Inches(11.3), Inches(0.5),
             font_size=Pt(16), color=LIGHT_BLUE, align=PP_ALIGN.CENTER)

add_text_box(slide, 'Học viện Công nghệ Bưu chính Viễn thông  |  TP. Hồ Chí Minh, 06/2026',
             Inches(1), Inches(6.5),
             Inches(11.3), Inches(0.5),
             font_size=Pt(14), italic=True, color=LIGHT_BLUE, align=PP_ALIGN.CENTER)

# =============================================================================
# SLIDE 2: Bối cảnh
# =============================================================================
slide = blank_slide(prs)
add_header_bar(slide, 'BỐI CẢNH')
add_content_bg(slide)
add_footer(slide)
add_page_num(slide, 2)

add_text_box(slide, 'Tại sao cần giám sát hệ thống?',
             Inches(0.5), Inches(1.5),
             Inches(12.3), Inches(0.5),
             font_size=Pt(22), bold=True, color=DARK_BLUE)

add_bullet_box(slide, [
    'Hệ thống mạng ngày càng phức tạp, số lượng server tăng nhanh',
    'Cần phát hiện sự cố SỚM — trước khi gây ra downtime nghiêm trọng',
    'Đảm bảo chất lượng dịch vụ (QoS) và SLA cam kết',
    'Lập kế hoạch capacity cho tương lai',
], Inches(0.5), Inches(2.1), Inches(5.8), Inches(2.5),
   font_size=Pt(17), color=BLACK)

add_text_box(slide, 'Tại sao cần giám sát theo chuỗi thời gian?',
             Inches(0.5), Inches(4.3),
             Inches(12.3), Inches(0.5),
             font_size=Pt(22), bold=True, color=DARK_BLUE)

add_bullet_box(slide, [
    'Dữ liệu giám sát có tính liên tục theo thời gian (CPU, RAM, disk mỗi giây)',
    'Cần truy vấn: "CPU trung bình 5 phút qua", "lưu lượng giờ cao điểm"',
    'Cần tính tốc độ thay đổi (rate of change) — bytes/giây, errors/giây',
    'RDBMS truyền thống không phù hợp → Time-Series DB (Prometheus TSDB)',
], Inches(0.5), Inches(4.9), Inches(12.3), Inches(2.0),
   font_size=Pt(17), color=BLACK)

# Right column: problem box
add_rect(slide, Inches(7.5), Inches(1.8), Inches(5.4), Inches(2.2),
         fill_color=RGBColor(0xFF, 0xF2, 0xCC))
add_text_box(slide, 'Phương pháp truyền thống gặp khó',
             Inches(7.7), Inches(1.9),
             Inches(5.0), Inches(0.4),
             font_size=Pt(15), bold=True, color=RGBColor(0x7F, 0x3F, 0x00))
add_bullet_box(slide, [
    'Phải cài agent trên MỌI máy',
    'RDBMS không tối ưu cho time-series',
    'Khó mở rộng khi scale lên',
    'Bảo mật khi gửi dữ liệu ra ngoài',
], Inches(7.7), Inches(2.3), Inches(5.0), Inches(1.5),
   font_size=Pt(13), color=RGBColor(0x7F, 0x3F, 0x00))

# =============================================================================
# SLIDE 3: Mục tiêu đề tài
# =============================================================================
slide = blank_slide(prs)
add_header_bar(slide, 'MỤC TIÊU ĐỀ TÀI')
add_content_bg(slide)
add_footer(slide)
add_page_num(slide, 3)

objectives = [
    ('Prometheus Server', 'Triển khai hệ thống giám sát sử dụng kiến trúc Pull, port 9090', MID_BLUE),
    ('Node Exporter', 'Agent thu thập OS-level metrics, expose port 9100', MID_BLUE),
    ('Docker Compose', 'Đóng gói lab thành container để dễ triển khai và reproduce', MID_BLUE),
    ('prometheus.yml', 'Cấu hình scrape target qua Docker network (node-exporter:9100)', MID_BLUE),
    ('PromQL', 'Truy vấn CPU, RAM, disk, network bằng Prometheus Query Language', MID_BLUE),
    ('UP / DOWN Detection', 'Xác minh Prometheus tự động phát hiện target UP và DOWN', MID_BLUE),
]

col_x = [Inches(0.4), Inches(6.9)]
row_y = [Inches(1.5), Inches(2.7), Inches(3.9), Inches(5.1), Inches(6.3)]

for i, (title, desc, col) in enumerate(objectives):
    row = i % 3
    col_idx = i // 3
    x = col_x[col_idx]
    y = row_y[row]
    add_rect(slide, x, y, Inches(6.2), Inches(1.0), fill_color=col)
    add_text_box(slide, title,
                 x + Inches(0.1), y + Inches(0.05),
                 Inches(6.0), Inches(0.4),
                 font_size=Pt(16), bold=True, color=WHITE)
    add_text_box(slide, desc,
                 x + Inches(0.1), y + Inches(0.45),
                 Inches(6.0), Inches(0.5),
                 font_size=Pt(13), color=WHITE)

# =============================================================================
# SLIDE 4: Kiến trúc hệ thống
# =============================================================================
slide = blank_slide(prs)
add_header_bar(slide, 'KIẾN TRÚC HỆ THỐNG')
add_content_bg(slide)
add_footer(slide)
add_page_num(slide, 4)

# Architecture diagram
# Prometheus box
add_rect(slide, Inches(1.0), Inches(2.5), Inches(4.0), Inches(2.2), fill_color=DARK_BLUE)
add_text_box(slide, 'Prometheus Server',
             Inches(1.1), Inches(2.6), Inches(3.8), Inches(0.5),
             font_size=Pt(20), bold=True, color=WHITE, align=PP_ALIGN.CENTER)
add_text_box(slide, 'Port: 9090\nScrape Interval: 15s\nTSDB Storage\nPromQL Engine\nWeb UI + API',
             Inches(1.1), Inches(3.1), Inches(3.8), Inches(1.5),
             font_size=Pt(13), color=WHITE, align=PP_ALIGN.CENTER)

# Arrow (using text)
add_text_box(slide, '\u2190\u2190\u2190  HTTP GET /metrics  \u2190\u2190\u2190\n         (Pull, 15s interval)',
             Inches(5.2), Inches(3.2), Inches(3.2), Inches(0.9),
             font_size=Pt(14), bold=True, color=MID_BLUE, align=PP_ALIGN.CENTER)

# Node Exporter box
add_rect(slide, Inches(8.5), Inches(2.5), Inches(4.0), Inches(2.2), fill_color=MID_BLUE)
add_text_box(slide, 'Node Exporter',
             Inches(8.6), Inches(2.6), Inches(3.8), Inches(0.5),
             font_size=Pt(20), bold=True, color=WHITE, align=PP_ALIGN.CENTER)
add_text_box(slide, 'Port: 9100\n/metrics endpoint\nReads /proc, /sys, /\nExposes OS metrics\nPrometheus Text Format',
             Inches(8.6), Inches(3.1), Inches(3.8), Inches(1.5),
             font_size=Pt(13), color=WHITE, align=PP_ALIGN.CENTER)

# Docker Network label
add_rect(slide, Inches(0.4), Inches(5.1), Inches(12.5), Inches(0.5),
         fill_color=LIGHT_BLUE)
add_text_box(slide, 'Docker Network (prometheus-net) — Service Discovery: node-exporter:9100',
             Inches(0.5), Inches(5.1), Inches(12.3), Inches(0.5),
             font_size=Pt(14), bold=True, color=DARK_BLUE, align=PP_ALIGN.CENTER)

add_text_box(slide,
             'Luồng: Node Exporter đọc OS metrics (CPU, RAM, Disk, Network) từ /proc & /sys,\n'
             'expose tại /metrics. Prometheus chủ động scrape mỗi 15s qua HTTP. Dữ liệu lưu vào TSDB.\n'
             'Người dùng truy vấn bằng PromQL qua Web UI hoặc API HTTP.',
             Inches(0.5), Inches(5.7), Inches(12.3), Inches(1.2),
             font_size=Pt(14), color=BLACK, align=PP_ALIGN.LEFT)

# =============================================================================
# SLIDE 5: Công nghệ sử dụng
# =============================================================================
slide = blank_slide(prs)
add_header_bar(slide, 'CÔNG NGHỆ SỬ DỤNG')
add_content_bg(slide)
add_footer(slide)
add_page_num(slide, 5)

techs = [
    ('Docker\nCompose', 'Container orchestration,\n2 services trong 1 network,\nDeclarative configuration', MID_BLUE),
    ('Prometheus\nServer', 'Time-series DB,\nPull-based scraper,\nPromQL engine, Web UI', DARK_BLUE),
    ('Node\nExporter', 'OS-level metrics,\n/proc & /sys reader,\n/metrics endpoint :9100', GREEN),
    ('PromQL', 'Query language cho\ntime-series data,\nrate(), avg(), sum()', RGBColor(0x7F, 0x3F, 0x00)),
    ('HTTP/TCP', 'Prometheus scrape\nqua HTTP GET,\nPort 9090 & 9100', RGBColor(0x5A, 0x5A, 0x5A)),
]

for i, (name, desc, col) in enumerate(techs):
    x = Inches(0.4) + i * Inches(2.55)
    add_rect(slide, x, Inches(1.8), Inches(2.4), Inches(4.5), fill_color=col)
    add_text_box(slide, name,
                 x + Inches(0.05), Inches(2.0),
                 Inches(2.3), Inches(1.2),
                 font_size=Pt(18), bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    add_text_box(slide, desc,
                 x + Inches(0.05), Inches(3.3),
                 Inches(2.3), Inches(2.8),
                 font_size=Pt(12), color=WHITE, align=PP_ALIGN.CENTER)

# =============================================================================
# SLIDE 6: Luồng hoạt động
# =============================================================================
slide = blank_slide(prs)
add_header_bar(slide, 'LUỒNG HOẠT ĐỘNG')
add_content_bg(slide)
add_footer(slide)
add_page_num(slide, 6)

steps = [
    ('1', 'Node Exporter\nthu thập', '/proc, /sys\nfilesystem', LIGHT_BLUE),
    ('2', 'Expose\n/metrics', 'http://node-exporter\n:9100/metrics', MID_BLUE),
    ('3', 'Prometheus\nscrapes', 'HTTP GET\nmỗi 15 giây', MID_BLUE),
    ('4', 'Lưu vào\nTSDB', 'Time-series\ndatabase', DARK_BLUE),
    ('5', 'PromQL\ntruy vấn', 'Web UI\nhoặc API', RGBColor(0x59, 0x86, 0x3F)),
]

arrow_x = [Inches(0.3), Inches(2.85), Inches(5.4), Inches(7.95), Inches(10.5)]
box_x   = [Inches(0.5), Inches(3.05), Inches(5.6), Inches(8.15), Inches(10.7)]

for i, (num, title, sub, col) in enumerate(steps):
    x = box_x[i]
    # Circle with number
    add_rect(slide, x, Inches(1.9), Inches(2.2), Inches(0.55), fill_color=DARK_BLUE)
    add_text_box(slide, num,
                 x, Inches(1.9), Inches(0.4), Inches(0.55),
                 font_size=Pt(22), bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    add_text_box(slide, title,
                 x + Inches(0.4), Inches(1.9), Inches(1.8), Inches(0.55),
                 font_size=Pt(13), bold=True, color=WHITE)
    add_rect(slide, x, Inches(2.55), Inches(2.2), Inches(1.5), fill_color=col)
    add_text_box(slide, sub,
                 x + Inches(0.05), Inches(2.65),
                 Inches(2.1), Inches(1.3),
                 font_size=Pt(12), color=WHITE, align=PP_ALIGN.CENTER)
    if i < 4:
        add_text_box(slide, '\u27a4',
                     x + Inches(2.2), Inches(2.9),
                     Inches(0.5), Inches(0.5),
                     font_size=Pt(28), bold=True, color=DARK_BLUE)

add_text_box(slide,
             'Lưu ý: Prometheus tự động ghi nhận metric `up` — up=1 nếu scrape thành công, up=0 nếu thất bại.\n'
             'Đây là cơ chế foundation cho alerting và trạng thái sức khỏe của hệ thống giám sát.',
             Inches(0.5), Inches(4.3), Inches(12.3), Inches(1.0),
             font_size=Pt(15), italic=True, color=RGBColor(0x7F, 0x3F, 0x00))

# =============================================================================
# SLIDE 7: Cấu hình chính
# =============================================================================
slide = blank_slide(prs)
add_header_bar(slide, 'CẤU HÌNH CHÍNH')
add_content_bg(slide)
add_footer(slide)
add_page_num(slide, 7)

# docker-compose.yml box
add_rect(slide, Inches(0.3), Inches(1.45), Inches(6.2), Inches(5.4), fill_color=RGBColor(0xF8, 0xF8, 0xF8))
add_rect(slide, Inches(0.3), Inches(1.45), Inches(6.2), Inches(0.4), fill_color=DARK_BLUE)
add_text_box(slide, 'docker-compose.yml',
             Inches(0.4), Inches(1.45), Inches(6.0), Inches(0.4),
             font_size=Pt(14), bold=True, color=WHITE)
add_code_text_box(slide,
    'services:\n'
    '  prometheus:\n'
    '    image: prom/prometheus\n'
    '    ports: ["9090:9090"]\n'
    '    volumes:\n'
    '      ./prometheus.yml:/etc/prometheus/\n'
    '        prometheus.yml:ro\n'
    '    networks: [prometheus-net]\n'
    '    restart: unless-stopped\n\n'
    '  node-exporter:\n'
    '    image: prom/node-exporter\n'
    '    ports: ["9100:9100"]\n'
    '    volumes:\n'
    '      - /proc:/host/proc:ro\n'
    '      - /sys:/host/sys:ro\n'
    '      - /:/rootfs:ro\n'
    '    networks: [prometheus-net]',
    Inches(0.4), Inches(1.9), Inches(6.0), Inches(4.8))

# prometheus.yml box
add_rect(slide, Inches(6.8), Inches(1.45), Inches(6.2), Inches(5.4), fill_color=RGBColor(0xF8, 0xF8, 0xF8))
add_rect(slide, Inches(6.8), Inches(1.45), Inches(6.2), Inches(0.4), fill_color=MID_BLUE)
add_text_box(slide, 'prometheus.yml',
             Inches(6.9), Inches(1.45), Inches(6.0), Inches(0.4),
             font_size=Pt(14), bold=True, color=WHITE)
add_code_text_box(slide,
    'global:\n'
    '  scrape_interval: 15s\n'
    '  evaluation_interval: 15s\n\n'
    'scrape_configs:\n'
    '  - job_name: "prometheus"\n'
    '    static_configs:\n'
    '      - targets: ["localhost:9090"]\n\n'
    '  - job_name: "node-exporter"\n'
    '    static_configs:\n'
    '      - targets: ["node-exporter:9100"]',
    Inches(6.9), Inches(1.9), Inches(6.0), Inches(4.8))

add_text_box(slide, '\u2192 node-exporter:9100 hoạt động nhờ Docker DNS resolve service name trong cùng bridge network',
             Inches(0.4), Inches(6.9), Inches(12.5), Inches(0.4),
             font_size=Pt(13), italic=True, color=GRAY)

# =============================================================================
# SLIDE 8: Kiểm thử UP
# =============================================================================
slide = blank_slide(prs)
add_header_bar(slide, 'KIỂM THỬ TRẠNG THÁI UP')
add_content_bg(slide)
add_footer(slide)
add_page_num(slide, 8)

add_text_box(slide, 'Mục tiêu: Xác nhận Prometheus scrape thành công Node Exporter (up = 1)',
             Inches(0.5), Inches(1.5), Inches(12.3), Inches(0.5),
             font_size=Pt(18), bold=True, color=DARK_BLUE)

steps_up = [
    ('Bước 1', 'docker compose up -d', 'Khởi động Prometheus & Node Exporter'),
    ('Bước 2', 'docker compose ps', 'Kiểm tra 2 container đang chạy'),
    ('Bước 3', 'curl http://localhost:9090/-/ready', 'Xác nhận Prometheus ready'),
    ('Bước 4', 'curl http://localhost:9100/metrics | head', 'Kiểm tra Node Exporter metrics'),
    ('Bước 5', 'curl -G .../api/v1/query --data-urlencode\n\'query=up{job="node-exporter"}\'',
     'API trả về value: "1" — UP'),
]

for i, (step, cmd, desc) in enumerate(steps_up):
    y = Inches(2.1) + i * Inches(0.9)
    add_rect(slide, Inches(0.4), y, Inches(1.2), Inches(0.7), fill_color=GREEN)
    add_text_box(slide, step,
                 Inches(0.4), y, Inches(1.2), Inches(0.7),
                 font_size=Pt(13), bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    add_code_text_box(slide, cmd,
                      Inches(1.7), y, Inches(6.5), Inches(0.7))
    add_text_box(slide, '\u2192 ' + desc,
                 Inches(8.3), y, Inches(4.7), Inches(0.7),
                 font_size=Pt(13), color=BLACK)

add_rect(slide, Inches(0.4), Inches(6.6), Inches(12.5), Inches(0.4), fill_color=GREEN)
add_text_box(slide, 'KẾT QUẢ: up{job="node-exporter"} = 1  |  Prometheus Targets page: State = UP',
             Inches(0.5), Inches(6.6), Inches(12.3), Inches(0.4),
             font_size=Pt(15), bold=True, color=WHITE, align=PP_ALIGN.CENTER)

# =============================================================================
# SLIDE 9: Kiểm thử DOWN
# =============================================================================
slide = blank_slide(prs)
add_header_bar(slide, 'KIỂM THỬ TRẠNG THÁI DOWN')
add_content_bg(slide)
add_footer(slide)
add_page_num(slide, 9)

add_text_box(slide, 'Mục tiêu: Chứng minh Prometheus tự động phát hiện khi Node Exporter dừng (up = 0)',
             Inches(0.5), Inches(1.5), Inches(12.3), Inches(0.5),
             font_size=Pt(18), bold=True, color=DARK_BLUE)

add_text_box(slide, 'Nguyên lý: Prometheus chủ động thử scrape mỗi 15s. Nếu không nhận phản hồi sau scrape_timeout (10s),\n'
             'Prometheus ghi nhận scrape thất bại và đặt up = 0. Không cần cấu hình hay can thiệp thủ công.',
             Inches(0.5), Inches(2.0), Inches(12.3), Inches(0.8),
             font_size=Pt(14), italic=True, color=RGBColor(0x7F, 0x3F, 0x00))

steps_down = [
    ('Bước 1', 'docker compose stop node-exporter', 'Dừng container Node Exporter', RED),
    ('Bước 2', 'sleep 20', 'Chờ Prometheus scrape (15s) để phát hiện lỗi', YELLOW),
    ('Bước 3', 'curl -G .../api/v1/query\n--data-urlencode \'query=up{job="node-exporter"}\'',
     'API trả về value: "0" — DOWN', RED),
    ('Bước 4', 'Web UI: http://localhost:9090/targets', 'Trang Targets: State = DOWN', RED),
]

for i, (step, cmd, desc, col) in enumerate(steps_down):
    y = Inches(3.0) + i * Inches(0.9)
    add_rect(slide, Inches(0.4), y, Inches(1.2), Inches(0.7), fill_color=col)
    add_text_box(slide, step,
                 Inches(0.4), y, Inches(1.2), Inches(0.7),
                 font_size=Pt(13), bold=True, color=BLACK if col == YELLOW else WHITE,
                 align=PP_ALIGN.CENTER)
    add_code_text_box(slide, cmd,
                      Inches(1.7), y, Inches(6.5), Inches(0.7))
    add_text_box(slide, '\u2192 ' + desc,
                 Inches(8.3), y, Inches(4.7), Inches(0.7),
                 font_size=Pt(13), color=BLACK)

add_rect(slide, Inches(0.4), Inches(6.6), Inches(12.5), Inches(0.4), fill_color=RED)
add_text_box(slide, 'KẾT QUẢ: up{job="node-exporter"} = 0  |  Prometheus tự động phát hiện DOWN',
             Inches(0.5), Inches(6.6), Inches(12.3), Inches(0.4),
             font_size=Pt(15), bold=True, color=WHITE, align=PP_ALIGN.CENTER)

# =============================================================================
# SLIDE 10: PromQL Demo
# =============================================================================
slide = blank_slide(prs)
add_header_bar(slide, 'PROMQL — TRUY VẤN METRICS')
add_content_bg(slide)
add_footer(slide)
add_page_num(slide, 10)

queries = [
    ('Target Status', 'up{job="node-exporter"}', '1 = UP, 0 = DOWN'),
    ('CPU Idle %', 'rate(node_cpu_seconds_total{mode="idle"}[5m]) * 100',
     'Phan tram thoi gian CPU idle (5 phut cuoi)'),
    ('CPU Usage %', '100 - rate(node_cpu_seconds_total{mode="idle"}[5m]) * 100',
     '100% - CPU Idle = phan tram CPU dang su dung'),
    ('RAM Usage %', '100 * (1 - MemAvailable_bytes / MemTotal_bytes)',
     'Phan tram RAM da su dung'),
    ('Disk Usage %', '100 * (1 - node_filesystem_avail_bytes / node_filesystem_size_bytes)',
     'Phan tram disk da su dung'),
    ('Network Rx Rate', 'rate(node_network_receive_bytes_total[5m])',
     'Toc do nhan du lieu (bytes/giay, 5 phut)'),
    ('Network Tx Rate', 'rate(node_network_transmit_bytes_total[5m])',
     'Toc do gui du lieu (bytes/giay, 5 phut)'),
]

add_text_box(slide, 'PromQL Function: rate() — tinh toc do thay doi trung binh / giay trong khoang thoi gian',
             Inches(0.5), Inches(1.45), Inches(12.3), Inches(0.35),
             font_size=Pt(13), italic=True, color=GRAY)

for i, (name, query, desc) in enumerate(queries):
    row = i // 1
    col = i % 1
    y = Inches(1.9) + i * Inches(0.73)
    bg = LIGHT_BLUE if i % 2 == 0 else RGBColor(0xE8, 0xF0, 0xF8)
    add_rect(slide, Inches(0.3), y, Inches(12.7), Inches(0.68), fill_color=bg)
    add_text_box(slide, name,
                 Inches(0.4), y, Inches(2.2), Inches(0.65),
                 font_size=Pt(13), bold=True, color=DARK_BLUE)
    add_code_text_box(slide, query,
                      Inches(2.6), y, Inches(7.0), Inches(0.65))
    add_text_box(slide, '\u2192 ' + desc,
                 Inches(9.7), y, Inches(3.2), Inches(0.65),
                 font_size=Pt(11), italic=True, color=GRAY)

# =============================================================================
# SLIDE 11: Kết quả & Hạn chế
# =============================================================================
slide = blank_slide(prs)
add_header_bar(slide, 'KẾT QUẢ ĐẠT ĐƯỢC VÀ HẠN CHẾ')
add_content_bg(slide)
add_footer(slide)
add_page_num(slide, 11)

# Achieved
add_rect(slide, Inches(0.3), Inches(1.45), Inches(6.1), Inches(5.4), fill_color=RGBColor(0xE2, 0xEF, 0xDA))
add_rect(slide, Inches(0.3), Inches(1.45), Inches(6.1), Inches(0.45), fill_color=GREEN)
add_text_box(slide, 'KẾT QUẢ ĐẠT ĐƯỢC',
             Inches(0.4), Inches(1.45), Inches(5.9), Inches(0.45),
             font_size=Pt(15), bold=True, color=WHITE)
add_bullet_box(slide, [
    'Triển khai Prometheus Server (port 9090)',
    'Triển khai Node Exporter (port 9100)',
    'Scrape qua Docker network (node-exporter:9100)',
    'Xác nhận target UP khi hoạt động',
    'Phát hiện DOWN khi Node Exporter dừng',
    'Tự phục hồi UP khi Node Exporter restart',
    'Truy vấn PromQL: CPU, RAM, Disk, Network',
    'Lab hoàn toàn reproducible bằng Docker Compose',
], Inches(0.4), Inches(2.0), Inches(5.9), Inches(4.7),
   font_size=Pt(14), color=BLACK, spacing=Pt(6))

# Limitations
add_rect(slide, Inches(6.8), Inches(1.45), Inches(6.2), Inches(5.4), fill_color=RGBColor(0xFF, 0xE6, 0xE6))
add_rect(slide, Inches(6.8), Inches(1.45), Inches(6.2), Inches(0.45), fill_color=RED)
add_text_box(slide, 'HẠN CHẾ',
             Inches(6.9), Inches(1.45), Inches(6.0), Inches(0.45),
             font_size=Pt(15), bold=True, color=WHITE)
add_bullet_box(slide, [
    'Docker Desktop on macOS: Node Exporter đọc Docker VM metrics thay vì macOS host',
    'Chưa triển khai Alertmanager — chưa gửi cảnh báo tự động',
    'Chưa triển khai Grafana — chỉ có Prometheus Web UI cơ bản',
    'Chỉ một target duy nhất',
    'Static configuration thủ công — chưa dùng service discovery',
    'Chưa có alert rules cho ngưỡng CPU/RAM/disk',
    'Retention policy mặc định (15 ngày)',
], Inches(6.9), Inches(2.0), Inches(6.0), Inches(4.7),
   font_size=Pt(14), color=BLACK, spacing=Pt(6))

# =============================================================================
# SLIDE 12: Kết luận và hướng phát triển
# =============================================================================
slide = blank_slide(prs)
add_header_bar(slide, 'KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN')
add_content_bg(slide)
add_footer(slide)
add_page_num(slide, 12)

add_text_box(slide, 'KẾT LUẬN',
             Inches(0.5), Inches(1.5), Inches(12.3), Inches(0.45),
             font_size=Pt(20), bold=True, color=DARK_BLUE)
add_bullet_box(slide, [
    'Kiến trúc Pull của Prometheus: Server chủ động scrape, không cần agent trên target',
    'Time-Series Database (TSDB): Lưu trữ dữ liệu theo thời gian, tối ưu cho monitoring',
    'Cơ chế UP/DOWN: Prometheus tự động phát hiện và tự phục hồi, nền tảng cho alerting',
    'Docker Compose: Triển khai lab đơn giản, có thể reproduce dễ dàng',
    'PromQL: Truy vấn mạnh mẽ, linh hoạt cho mọi loại metrics',
], Inches(0.5), Inches(1.95), Inches(12.3), Inches(2.2),
   font_size=Pt(15), color=BLACK, spacing=Pt(6))

add_text_box(slide, 'HƯỚNG PHÁT TRIỂN',
             Inches(0.5), Inches(4.2), Inches(12.3), Inches(0.45),
             font_size=Pt(20), bold=True, color=DARK_BLUE)

future = [
    ('Thêm Grafana', 'Dashboard trực quan cho CPU, RAM, Disk, Network với biểu đồ đẹp'),
    ('Thêm Alertmanager', 'Gửi cảnh báo tự động qua email/Slack khi target DOWN'),
    ('Nhiều Node Exporter', 'Giám sát nhiều target cùng lúc để minh họa scale'),
    ('Alert Rules', 'Cấu hình ngưỡng CPU>90%, RAM>85%, Disk>80% → Alert'),
    ('2 VM riêng biệt', 'Prometheus trên VM 1, Node Exporter trên VM 2 — production thực tế'),
    ('Blackbox Exporter', 'Giám sát HTTP/TCP endpoint từ bên ngoài'),
]

for i, (title, desc) in enumerate(future):
    col = i % 2
    row = i // 2
    x = Inches(0.4) + col * Inches(6.4)
    y = Inches(4.7) + row * Inches(0.75)
    add_rect(slide, x, y, Inches(6.2), Inches(0.65), fill_color=LIGHT_BLUE)
    add_text_box(slide, title,
                 x + Inches(0.1), y + Inches(0.02),
                 Inches(2.0), Inches(0.6),
                 font_size=Pt(13), bold=True, color=DARK_BLUE)
    add_text_box(slide, desc,
                 x + Inches(2.1), y + Inches(0.02),
                 Inches(4.0), Inches(0.6),
                 font_size=Pt(12), color=BLACK)

# Save
out_path = '/Users/nguyen_bao/Documents/PTIT/nam4/Quanlymang/Prometheus/prometheus-node-exporter-lab/deliverables/Slide_Prometheus_Node_Exporter.pptx'
prs.save(out_path)
print(f'Saved: {out_path}')
