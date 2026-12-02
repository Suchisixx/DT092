"""Build DT092_Midterm_Presentation.pptx (15 editable slides, 16:9 Academic Minimalist).

Reads exact metrics from results/tables/*.csv and results/verification_report.json.
"""

from __future__ import annotations

import csv
import json
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

ROOT = Path(__file__).resolve().parents[2]
TABLES = ROOT / "results" / "tables"
ASSETS = ROOT / "scripts" / "02_midterm_slides" / "assets"
OUT_PPTX = ROOT / "docs" / "04_midterm_archive" / "DT092_Midterm_Presentation.pptx"

# Palette: Academic Minimalist
NAVY = RGBColor(0x1B, 0x36, 0x5D)
TEAL = RGBColor(0x0D, 0x73, 0x77)
BLUE = RGBColor(0x2B, 0x6C, 0xB0)
GREEN = RGBColor(0x1E, 0x7E, 0x34)
RED = RGBColor(0xC0, 0x39, 0x2B)
AMBER = RGBColor(0xB7, 0x79, 0x1F)
DARK_TEXT = RGBColor(0x1A, 0x20, 0x2C)
MUTED = RGBColor(0x4A, 0x55, 0x68)
LIGHT_BG = RGBColor(0xF4, 0xF6, 0xF9)
CARD_BORDER = RGBColor(0xCB, 0xD5, 0xE0)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
SOFT_TEAL = RGBColor(0xE6, 0xFF, 0xFA)
SOFT_AMBER = RGBColor(0xFF, 0xFB, 0xEB)
SOFT_RED = RGBColor(0xFF, 0xF5, 0xF5)
SOFT_GREEN = RGBColor(0xF0, 0xFF, 0xF4)

FONT = "Segoe UI"


def read_csv(name: str) -> list[dict[str, str]]:
    with open(TABLES / name, "r", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def new_prs() -> Presentation:
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    return prs


def blank_slide(prs: Presentation):
    return prs.slides.add_slide(prs.slide_layouts[6])


def add_header(slide, section: str, title: str, slide_num: int, total: int = 15):
    # Top accent bar
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.08))
    bar.fill.solid()
    bar.fill.fore_color.rgb = NAVY
    bar.line.fill.background()

    # Section pill
    pill = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), Inches(0.24), Inches(2.6), Inches(0.32))
    pill.fill.solid()
    pill.fill.fore_color.rgb = SOFT_TEAL
    pill.line.color.rgb = TEAL
    pill.line.width = Pt(1)
    tf = pill.text_frame
    tf.word_wrap = False
    tf.margin_left = tf.margin_right = Inches(0.1)
    tf.margin_top = tf.margin_bottom = Inches(0.02)
    p = tf.paragraphs[0]
    p.text = section.upper()
    p.font.name = FONT
    p.font.size = Pt(10.5)
    p.font.bold = True
    p.font.color.rgb = TEAL
    p.alignment = PP_ALIGN.CENTER

    # Title
    tb = slide.shapes.add_textbox(Inches(0.6), Inches(0.60), Inches(12.1), Inches(0.55))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.text = title
    p.font.name = FONT
    p.font.size = Pt(25)
    p.font.bold = True
    p.font.color.rgb = NAVY

    # Divider line
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.6), Inches(1.22), Inches(12.133), Inches(0.02))
    line.fill.solid()
    line.fill.fore_color.rgb = CARD_BORDER
    line.line.fill.background()

    # Footer
    ft = slide.shapes.add_textbox(Inches(0.6), Inches(7.12), Inches(9.5), Inches(0.28))
    tf = ft.text_frame
    tf.margin_left = tf.margin_top = 0
    p = tf.paragraphs[0]
    p.text = "DT092 – Văn hóa ATTT & Hành vi Báo cáo Phishing  |  Tái lập có chọn lọc & mở rộng trên dữ liệu tổng hợp"
    p.font.name = FONT
    p.font.size = Pt(10.5)
    p.font.color.rgb = MUTED

    pg = slide.shapes.add_textbox(Inches(11.3), Inches(7.12), Inches(1.433), Inches(0.28))
    tf = pg.text_frame
    tf.margin_right = tf.margin_top = 0
    p = tf.paragraphs[0]
    p.text = f"Slide {slide_num} / {total}"
    p.font.name = FONT
    p.font.size = Pt(10.5)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.alignment = PP_ALIGN.RIGHT


def add_card(slide, left, top, width, height, fill=LIGHT_BG, border=CARD_BORDER, radius=True):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE
    sh = slide.shapes.add_shape(shape_type, Inches(left), Inches(top), Inches(width), Inches(height))
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill
    if border:
        sh.line.color.rgb = border
        sh.line.width = Pt(1.0)
    else:
        sh.line.fill.background()
    if radius:
        sh.adjustments[0] = 0.04
    return sh


def add_bullets(slide, left, top, width, height, items: list[tuple[str, str]], font_size=15, space_after=8):
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    for idx, (lead, body) in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        p.line_spacing = 1.2
        if lead:
            r1 = p.add_run()
            r1.text = f"• {lead}: "
            r1.font.name = FONT
            r1.font.size = Pt(font_size)
            r1.font.bold = True
            r1.font.color.rgb = NAVY
        r2 = p.add_run()
        r2.text = body if lead else f"• {body}"
        r2.font.name = FONT
        r2.font.size = Pt(font_size)
        r2.font.color.rgb = DARK_TEXT
    return tb


def add_text(slide, left, top, width, height, text, size=15, bold=False, color=DARK_TEXT, align=PP_ALIGN.LEFT):
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.text = text
    p.font.name = FONT
    p.font.size = Pt(size)
    p.font.bold = bold
    p.font.color.rgb = color
    p.alignment = align
    return tb


def style_table(table, col_widths, headers, rows, font_size=11.5, highlight_cols=None):
    highlight_cols = highlight_cols or {}
    for c_idx, w in enumerate(col_widths):
        table.columns[c_idx].width = Inches(w)

    # Header
    for c_idx, h in enumerate(headers):
        cell = table.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.name = FONT
        p.font.size = Pt(font_size)
        p.font.bold = True
        p.font.color.rgb = WHITE
        p.alignment = PP_ALIGN.CENTER if c_idx > 0 else PP_ALIGN.LEFT

    # Rows
    for r_idx, row in enumerate(rows, start=1):
        bg = WHITE if r_idx % 2 == 1 else LIGHT_BG
        for c_idx, val in enumerate(row):
            cell = table.cell(r_idx, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            p.text = str(val)
            p.font.name = FONT
            p.font.size = Pt(font_size)
            p.font.color.rgb = highlight_cols.get((r_idx, c_idx), DARK_TEXT)
            p.font.bold = (c_idx == 0) or ((r_idx, c_idx) in highlight_cols)
            p.alignment = PP_ALIGN.CENTER if c_idx > 0 else PP_ALIGN.LEFT


def build():
    prs = new_prs()

    # Load ground-truth CSVs
    cfa_fit = {r["group"]: r for r in read_csv("table2_cfa_fit_indices.csv")}
    pooled_sem = read_csv("table5_pooled_sem.csv")
    sem_fit = read_csv("table5_sem_fit_indices.csv")[0]
    inv_rows = read_csv("table7_measurement_invariance.csv")
    hyp_rows = read_csv("table8_hypothesis_testing.csv")
    rob_rows = read_csv("table9_robustness_hc3.csv")
    comp_rows = read_csv("paper_comparison.csv")
    with open(ROOT / "results" / "verification_report.json", "r", encoding="utf-8") as f:
        verif = json.load(f)

    # =========================================================================
    # SLIDE 1: Title Slide
    # =========================================================================
    s1 = blank_slide(prs)
    bg_left = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.45), Inches(7.5))
    bg_left.fill.solid()
    bg_left.fill.fore_color.rgb = NAVY
    bg_left.line.fill.background()

    teal_bar = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.45), Inches(0), Inches(0.12), Inches(7.5))
    teal_bar.fill.solid()
    teal_bar.fill.fore_color.rgb = TEAL
    teal_bar.line.fill.background()

    badge = add_card(s1, 1.1, 1.15, 5.4, 0.44, fill=SOFT_TEAL, border=TEAL)
    add_text(s1, 1.25, 1.21, 5.1, 0.35, "BÁO CÁO GIỮA KỲ  •  ĐỀ TÀI DT092", size=12.5, bold=True, color=TEAL)

    add_text(
        s1, 1.1, 1.85, 11.2, 1.45,
        "Văn hóa An toàn thông tin & Mô hình\nBáo cáo Phishing Đa quốc gia (DE, UK, US)",
        size=34, bold=True, color=NAVY,
    )
    add_text(
        s1, 1.1, 3.45, 11.0, 0.7,
        "Tái lập có chọn lọc và mở rộng kiểm định thống kê trên dữ liệu tổng hợp (N = 1,017)",
        size=18, bold=False, color=TEAL,
    )

    ref_card = add_card(s1, 1.1, 4.45, 11.2, 1.35, fill=LIGHT_BG, border=CARD_BORDER)
    add_text(s1, 1.35, 4.60, 10.7, 0.3, "Cơ sở nghiên cứu gốc:", size=12.5, bold=True, color=NAVY)
    add_text(
        s1, 1.35, 4.92, 10.7, 0.7,
        "Petrič, G., & Just, J. N. (2025). Information security culture and phishing-reporting model: structural equivalence across Germany, UK, and USA. Journal of Cybersecurity, 11(1), tyaf011. DOI: 10.1093/cybsec/tyaf011",
        size=13, color=DARK_TEXT,
    )

    add_text(s1, 1.1, 6.25, 6.5, 0.4, "Phương pháp: CFA • Measurement Invariance • Multigroup SEM • OLS-HC3", size=13, bold=True, color=MUTED)
    add_text(s1, 8.2, 6.25, 4.1, 0.4, "Pipeline: Python + semopy (MLW)  |  Seed: 20261029", size=13, color=MUTED, align=PP_ALIGN.RIGHT)

    # =========================================================================
    # SLIDE 2: Bối cảnh & Câu hỏi nghiên cứu
    # =========================================================================
    s2 = blank_slide(prs)
    add_header(s2, "1. Giới thiệu & Đặt vấn đề", "Bối cảnh Phishing & Hai câu hỏi nghiên cứu cốt lõi", 2)

    add_card(s2, 0.6, 1.5, 5.85, 5.2, fill=LIGHT_BG, border=CARD_BORDER)
    add_text(s2, 0.85, 1.72, 5.35, 0.4, "Vì sao nghiên cứu hành vi báo cáo Phishing?", size=18, bold=True, color=NAVY)
    add_bullets(
        s2, 0.85, 2.25, 5.35, 4.2,
        [
            ("Mối đe dọa hàng đầu", "Phishing và lừa đảo email doanh nghiệp (BEC) vẫn là vector tấn công phổ biến nhất nhắm vào con người."),
            ("Khoảng trống nghiên cứu", "Nhiều nghiên cứu trước chỉ tập trung vào \"vì sao nhân viên bị lừa\", ít phân tích động lực \"chủ động báo cáo email đáng ngờ\"."),
            ("Chuyển dịch Human Firewall", "Khi bộ lọc kỹ thuật lọt lưới, hành vi báo cáo của nhân viên là tuyến phòng thủ cuối cùng giúp IT phản ứng sớm."),
            ("Góc nhìn văn hóa ATTT", "Chuẩn mực hỗ trợ, nhận thức chính sách, kiến thức và giao tiếp có thực sự chuyển hóa thành thái độ, trách nhiệm và hành động?"),
        ],
        font_size=14.5, space_after=12,
    )

    add_card(s2, 6.75, 1.5, 5.95, 2.45, fill=WHITE, border=BLUE)
    add_text(s2, 7.0, 1.70, 5.4, 0.35, "RQ1 – Mô hình nhân quả tổng thể", size=17, bold=True, color=BLUE)
    add_text(
        s2, 7.0, 2.15, 5.4, 1.55,
        "Những yếu tố nào của văn hóa an toàn thông tin (Chuẩn mực, Nhận thức, Kiến thức, Giao tiếp, Thái độ, Trách nhiệm) và Công cụ báo cáo tác động đến tần suất báo cáo email phishing?",
        size=15, color=DARK_TEXT,
    )

    add_card(s2, 6.75, 4.2, 5.95, 2.5, fill=WHITE, border=TEAL)
    add_text(s2, 7.0, 4.40, 5.4, 0.35, "RQ2 – Khác biệt đa quốc gia (DE, UK, US)", size=17, bold=True, color=TEAL)
    add_text(
        s2, 7.0, 4.85, 5.4, 1.6,
        "Cấu trúc quan hệ này có đồng nhất giữa 3 quốc gia Đức (n=306), Anh (n=205) và Mỹ (n=506) không? Trong bài báo DT092, điều này được kiểm chứng nghiêm ngặt bằng kiểm định Wald và Z-test.",
        size=15, color=DARK_TEXT,
    )

    # =========================================================================
    # SLIDE 3: Khung lý thuyết & Mô hình ISCB (Native Editable Diagram)
    # =========================================================================
    s3 = blank_slide(prs)
    add_header(s3, "2. Khung lý thuyết", "Mô hình cấu trúc ISCB & 15 giả thuyết nghiên cứu (H1a – H7b)", 3)

    # Left: 4 IVs
    ivs = [
        ("NORM", "Chuẩn mực hỗ trợ ATTT\n(H1a, H1b, H1c)"),
        ("AWARE", "Nhận thức chính sách ISP\n(H2a, H2b, H2c)"),
        ("COMM", "Chất lượng giao tiếp\n(H3a, H3b, H3c)"),
        ("KNOW", "Kiến thức ATTT\n(H4a, H4b)"),
    ]
    for i, (code, desc) in enumerate(ivs):
        y = 1.55 + i * 1.28
        c = add_card(s3, 0.65, y, 2.85, 1.05, fill=LIGHT_BG, border=NAVY)
        add_text(s3, 0.8, y + 0.12, 2.55, 0.32, code, size=15, bold=True, color=NAVY)
        add_text(s3, 0.8, y + 0.45, 2.55, 0.5, desc, size=11.5, color=DARK_TEXT)

    # Middle: 2 Mediators
    meds = [
        ("ATT – Thái độ với ATTT", "Biến trung gian (H5 → REPORT)", 2.15),
        ("RESP – Ý thức trách nhiệm", "Biến trung gian (H6 → REPORT)", 4.15),
    ]
    for title_m, sub_m, y in meds:
        add_card(s3, 4.75, y, 3.1, 1.25, fill=RGBColor(0xED, 0xF2, 0xF7), border=BLUE)
        add_text(s3, 4.9, y + 0.22, 2.8, 0.4, title_m, size=14.5, bold=True, color=NAVY, align=PP_ALIGN.CENTER)
        add_text(s3, 4.9, y + 0.68, 2.8, 0.4, sub_m, size=11.5, color=MUTED, align=PP_ALIGN.CENTER)

    # Right: Outcome + Moderator
    add_card(s3, 9.2, 2.45, 3.45, 1.65, fill=SOFT_TEAL, border=TEAL)
    add_text(s3, 9.35, 2.72, 3.15, 0.4, "REPORT", size=18, bold=True, color=TEAL, align=PP_ALIGN.CENTER)
    add_text(s3, 9.35, 3.18, 3.15, 0.65, "Tần suất báo cáo email phishing\n(Biến phụ thuộc chính)", size=12.5, color=DARK_TEXT, align=PP_ALIGN.CENTER)

    add_card(s3, 9.2, 4.55, 3.45, 0.95, fill=SOFT_AMBER, border=AMBER)
    add_text(s3, 9.35, 4.65, 3.15, 0.35, "TOOL (H7a)", size=14, bold=True, color=AMBER, align=PP_ALIGN.CENTER)
    add_text(s3, 9.35, 5.02, 3.15, 0.35, "Có nút/công cụ báo cáo (0/1)", size=11.5, color=DARK_TEXT, align=PP_ALIGN.CENTER)

    add_card(s3, 9.2, 5.70, 3.45, 0.95, fill=SOFT_AMBER, border=AMBER)
    add_text(s3, 9.35, 5.80, 3.15, 0.35, "COMM × TOOL (H7b)", size=14, bold=True, color=AMBER, align=PP_ALIGN.CENTER)
    add_text(s3, 9.35, 6.16, 3.15, 0.35, "Tác động điều tiết (Mean-centered)", size=11.5, color=DARK_TEXT, align=PP_ALIGN.CENTER)

    # Connectors (simple right arrows)
    for y_arr in (2.3, 3.3, 4.4, 5.4):
        arr = s3.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(3.7), Inches(y_arr), Inches(0.85), Inches(0.24))
        arr.fill.solid()
        arr.fill.fore_color.rgb = BLUE
        arr.line.fill.background()
    for y_arr in (2.65, 4.65):
        arr = s3.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(8.05), Inches(y_arr), Inches(0.95), Inches(0.24))
        arr.fill.solid()
        arr.fill.fore_color.rgb = TEAL
        arr.line.fill.background()

    add_text(
        s3, 0.65, 6.55, 8.2, 0.4,
        "Nền tảng lý thuyết: Văn hóa tổ chức (Schein) + Mô hình KAB + Thuyết hành vi có kế hoạch (TRA/TPB) + Chuẩn mực xã hội.",
        size=12, bold=True, color=MUTED,
    )

    # =========================================================================
    # SLIDE 4: Dữ liệu tổng hợp & Thiết kế đo lường
    # =========================================================================
    s4 = blank_slide(prs)
    add_header(s4, "3. Dữ liệu & Đo lường", "Dữ liệu tổng hợp đa nhóm (N = 1,017) & Đặc tả biến số", 4)

    # Hero metrics row
    heroes = [
        ("1,017", "Tổng mẫu tổng hợp\nDE: 306 | UK: 205 | US: 506", NAVY),
        ("28 cột", "24 items (6 nhân tố × 4)\n+ TOOL + REPORT + ID/Country", TEAL),
        ("20261029", "Seed cố định (Gaussian Copula)\nTái lập chuẩn xác 100%", BLUE),
    ]
    for i, (val, desc, col) in enumerate(heroes):
        x = 0.6 + i * 1.95
        add_card(s4, x, 1.48, 1.82, 1.35, fill=LIGHT_BG, border=col)
        add_text(s4, x + 0.08, 1.58, 1.66, 0.5, val, size=22, bold=True, color=col, align=PP_ALIGN.CENTER)
        add_text(s4, x + 0.08, 2.12, 1.66, 0.65, desc, size=10.5, color=DARK_TEXT, align=PP_ALIGN.CENTER)

    add_card(s4, 0.6, 3.02, 5.72, 3.75, fill=WHITE, border=CARD_BORDER)
    add_text(s4, 0.8, 3.16, 5.3, 0.35, "Minh bạch nguồn gốc dữ liệu (DATASET_DECLARATION.md)", size=14, bold=True, color=RED)
    add_bullets(
        s4, 0.8, 3.58, 5.3, 3.05,
        [
            ("Không phải khảo sát thật", "Đây là dữ liệu tổng hợp (synthetic) sinh theo tham số công bố của Petrič & Just (2025), không thay thế dữ liệu thu thập thực địa."),
            ("Xử lý biến đảo chiều", "5 câu hỏi ngược chiều {KNOW3, AWARE3, NORM3, ATT2, ATT3} được mã hóa ngược trước khi chạy CFA/SEM."),
            ("Biến đầu ra & công cụ", "TOOL là biến nhị phân (0/1); REPORT là thang Likert 1–5."),
            ("Khác biệt số item", "DT092 dùng 24 items (4/nhân tố) trên 28 cột, gọn hơn bộ gốc 36/40 biến."),
        ],
        font_size=12.5, space_after=8,
    )

    s4.shapes.add_picture(str(ASSETS / "fig_sample_dist.png"), Inches(6.5), Inches(1.48), width=Inches(6.25))

    # =========================================================================
    # SLIDE 5: Quy trình thực nghiệm & Kiểm chứng tự động
    # =========================================================================
    s5 = blank_slide(prs)
    add_header(s5, "4. Quy trình thực nghiệm", "Pipeline phân tích 4 bước & Hệ thống kiểm chứng tự động", 5)

    steps = [
        ("Bước 1", "Sinh dữ liệu & Mô tả", "Sinh N=1,017 mẫu theo quốc gia (seed=20261029), đảo chiều 5 items, kiểm tra phân bố & tương quan."),
        ("Bước 2", "CFA & Bất biến đo lường", "Kiểm định cấu trúc 6 nhân tố (MLW), tính α, CR, AVE; kiểm tra Configural → Metric → Scalar."),
        ("Bước 3", "SEM Gộp & Đa nhóm", "Ước lượng 15 đường dẫn trên Pooled & DE/UK/US; kiểm định khác biệt quốc gia bằng Wald χ²(2) & Z-test."),
        ("Bước 4", "Kiểm định độ bền", "Đối chiếu với OLS-HC3 (bền phương sai thay đổi) và lặp lại trên 5 seeds (20261029–20261102)."),
    ]
    for i, (st, title_s, desc_s) in enumerate(steps):
        x = 0.6 + i * 3.1
        add_card(s5, x, 1.6, 2.88, 2.75, fill=LIGHT_BG, border=NAVY)
        pill_s = add_card(s5, x + 0.18, 1.78, 0.95, 0.34, fill=NAVY, border=None)
        add_text(s5, x + 0.18, 1.81, 0.95, 0.3, st, size=11.5, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
        add_text(s5, x + 0.18, 2.25, 2.52, 0.45, title_s, size=15, bold=True, color=NAVY)
        add_text(s5, x + 0.18, 2.78, 2.52, 1.4, desc_s, size=12.5, color=DARK_TEXT)

    # Verification banner
    add_card(s5, 0.6, 4.68, 12.13, 2.05, fill=SOFT_GREEN, border=GREEN)
    add_text(s5, 0.85, 4.85, 11.6, 0.4, "Kiểm chứng tự động & Khác biệt phương pháp ước lượng", size=16, bold=True, color=GREEN)
    passed_checks = sum(1 for c in verif.get("checks", []) if c.get("passed"))
    total_checks = len(verif.get("checks", []))
    add_bullets(
        s5, 0.85, 5.32, 11.6, 1.3,
        [
            ("Kiểm chứng hệ thống", f"{passed_checks}/{total_checks} verification checks PASS (verification_report.json) và 120/120 E2E tests đạt chuẩn tái lập."),
            ("Lưu ý kỹ thuật (MLW vs WLSMV)", "Bài báo dùng R/lavaan với WLSMV (phù hợp biến thứ bậc); DT092 dùng Python/semopy với MLW (xem thang Likert như liên tục)."),
        ],
        font_size=13.5, space_after=8,
    )

    # =========================================================================
    # SLIDE 6: Kết quả CFA - Độ phù hợp mô hình
    # =========================================================================
    s6 = blank_slide(prs)
    add_header(s6, "5. Kết quả CFA", "Độ phù hợp mô hình đo lường (Model Fit Indices)", 6)

    tbl_shape = s6.shapes.add_table(6, 7, Inches(0.6), Inches(1.55), Inches(12.13), Inches(3.25))
    headers_cfa = ["Nhóm / Nguồn", "N", "χ² (df)", "CFI", "TLI", "RMSEA", "SRMR"]
    rows_cfa = [
        ["DT092 Pooled", "1,017", f"{float(cfa_fit['POOLED']['chi2']):.2f} ({cfa_fit['POOLED']['df']})", f"{float(cfa_fit['POOLED']['cfi']):.4f}", f"{float(cfa_fit['POOLED']['tli']):.4f}", f"{float(cfa_fit['POOLED']['rmsea']):.4f}", f"{float(cfa_fit['POOLED']['srmr']):.4f}"],
        ["DT092 Đức (DE)", "306", f"{float(cfa_fit['DE']['chi2']):.2f} ({cfa_fit['DE']['df']})", f"{float(cfa_fit['DE']['cfi']):.4f}", f"{float(cfa_fit['DE']['tli']):.4f}", f"{float(cfa_fit['DE']['rmsea']):.4f}", f"{float(cfa_fit['DE']['srmr']):.4f}"],
        ["DT092 Anh (UK)", "205", f"{float(cfa_fit['UK']['chi2']):.2f} ({cfa_fit['UK']['df']})", f"{float(cfa_fit['UK']['cfi']):.4f}", f"{float(cfa_fit['UK']['tli']):.4f}", f"{float(cfa_fit['UK']['rmsea']):.4f}", f"{float(cfa_fit['UK']['srmr']):.4f}"],
        ["DT092 Mỹ (US)", "506", f"{float(cfa_fit['US']['chi2']):.2f} ({cfa_fit['US']['df']})", f"{float(cfa_fit['US']['cfi']):.4f}", f"{float(cfa_fit['US']['tli']):.4f}", f"{float(cfa_fit['US']['rmsea']):.4f}", f"{float(cfa_fit['US']['srmr']):.4f}"],
        ["Bài báo gốc (WLSMV)", "1,017", "1493.20 (284)", "0.94", "—", "0.065", "—"],
    ]
    style_table(tbl_shape.table, [2.7, 1.0, 2.23, 1.55, 1.55, 1.55, 1.55], headers_cfa, rows_cfa, font_size=12.5)

    add_card(s6, 0.6, 5.05, 12.13, 1.75, fill=SOFT_AMBER, border=AMBER)
    add_text(s6, 0.85, 5.18, 11.6, 0.35, "Giải thích kỹ thuật: Vì sao RMSEA ≈ 0.000 và CFI ≈ 1.000 trên dữ liệu tổng hợp?", size=15, bold=True, color=AMBER)
    add_bullets(
        s6, 0.85, 5.56, 11.6, 1.15,
        [
            ("Khớp đúng quá trình sinh dữ liệu (DGP)", "Dữ liệu tổng hợp được sinh từ chính cấu trúc tuyến tính 6 nhân tố mà CFA ước lượng nên không có sai số mô hình ẩn (λ = 0)."),
            ("Cắt ngưỡng χ² ≤ df", "Trong mẫu hữu hạn, khi χ² = 231.34 ≤ df = 237, công thức RMSEA = √max((χ² − df)/(df·(N−G)), 0) cho kết quả 0.0000; khác với khảo sát thật luôn có nhiễu nhận thức (RMSEA = 0.065)."),
        ],
        font_size=13, space_after=6,
    )

    # =========================================================================
    # SLIDE 7: Độ tin cậy & Giá trị hội tụ thang đo
    # =========================================================================
    s7 = blank_slide(prs)
    add_header(s7, "5. Kết quả CFA", "Độ tin cậy (α, CR) & Giá trị hội tụ (AVE) của 6 nhân tố", 7)

    s7.shapes.add_picture(str(ASSETS / "fig_cfa_reliability.png"), Inches(0.55), Inches(1.45), width=Inches(8.1))

    add_card(s7, 8.85, 1.48, 3.88, 5.25, fill=LIGHT_BG, border=CARD_BORDER)
    add_text(s7, 9.05, 1.68, 3.48, 0.4, "Đánh giá trung thực thang đo", size=16.5, bold=True, color=NAVY)
    add_bullets(
        s7, 9.05, 2.18, 3.48, 4.35,
        [
            ("Độ tin cậy nội tại đạt 6/6", "Cronbach's α (0.758 – 0.856) và CR (0.758 – 0.856) đều vượt ngưỡng 0.70."),
            ("4/6 nhân tố đạt AVE ≥ 0.50", "ATT (0.598), RESP (0.582), NORM (0.528), AWARE (0.528) đạt giá trị hội tụ tốt."),
            ("2 nhân tố AVE dưới 0.50", "KNOW (0.440) và COMM (0.482) có AVE < 0.50 (hệ số tải ~0.65–0.70)."),
            ("Lý do chấp nhận (Fornell-Larcker)", "Vì CR của KNOW (0.758) và COMM (0.788) đều vượt xa 0.70, thang đo vẫn đủ điều kiện giữ lại để chạy SEM đối chiếu."),
        ],
        font_size=13, space_after=10,
    )

    # =========================================================================
    # SLIDE 8: Phân tích mở rộng - Bất biến đo lường
    # =========================================================================
    s8 = blank_slide(prs)
    add_header(s8, "6. Phân tích mở rộng", "Kiểm định Bất biến đo lường đa nhóm (Measurement Invariance)", 8)

    tbl_inv = s8.shapes.add_table(4, 7, Inches(0.6), Inches(1.55), Inches(12.13), Inches(2.45))
    headers_inv = ["Cấp độ bất biến", "Ràng buộc", "χ² (df)", "CFI", "ΔCFI", "SRMR", "ΔSRMR"]
    rows_inv = [
        ["Configural (Cấu hình)", "Cùng cấu trúc nhân tố", f"{float(inv_rows[0]['chi2']):.2f} ({inv_rows[0]['df']})", f"{float(inv_rows[0]['cfi']):.4f}", "—", f"{float(inv_rows[0]['srmr']):.4f}", "—"],
        ["Metric (Hệ số tải)", "Bằng nhau λ giữa 3 nước", f"{float(inv_rows[1]['chi2']):.2f} ({inv_rows[1]['df']})", f"{float(inv_rows[1]['cfi']):.4f}", f"{float(inv_rows[1]['delta_cfi']):.4f}", f"{float(inv_rows[1]['srmr']):.4f}", f"{float(inv_rows[1]['delta_srmr']):.4f}"],
        ["Scalar (Hệ số chặn)", "Bằng nhau λ và τ", f"{float(inv_rows[2]['chi2']):.2f} ({inv_rows[2]['df']})", f"{float(inv_rows[2]['cfi']):.4f}", f"{float(inv_rows[2]['delta_cfi']):.4f}", f"{float(inv_rows[2]['srmr']):.4f}", f"{float(inv_rows[2]['delta_srmr']):.4f}"],
    ]
    style_table(tbl_inv.table, [2.4, 2.3, 1.9, 1.35, 1.4, 1.35, 1.43], headers_inv, rows_inv, font_size=12.5)

    add_card(s8, 0.6, 4.25, 5.85, 2.45, fill=SOFT_GREEN, border=GREEN)
    add_text(s8, 0.85, 4.42, 5.35, 0.35, "Kết quả đạt chuẩn Chen (2007)", size=15.5, bold=True, color=GREEN)
    add_bullets(
        s8, 0.85, 4.82, 5.35, 1.75,
        [
            ("Metric & Scalar đều đạt", "|ΔCFI| = 0.0001 và 0.0008 (đều ≪ 0.010); ΔSRMR ≤ 0.0011 (≪ 0.015)."),
            ("Ý nghĩa thực tiễn", "Người trả lời ở Đức, Anh, Mỹ hiểu thang đo theo cùng một cách, cho phép so sánh công bằng hệ số SEM đa nhóm."),
        ],
        font_size=13.5, space_after=8,
    )

    add_card(s8, 6.75, 4.25, 5.98, 2.45, fill=SOFT_RED, border=RED)
    add_text(s8, 7.0, 4.42, 5.48, 0.35, "Lưu ý học thuật quan trọng", size=15.5, bold=True, color=RED)
    add_bullets(
        s8, 7.0, 4.82, 5.48, 1.75,
        [
            ("Không đồng nhất với Structural Equivalence", "Bất biến đo lường (Measurement Invariance) chỉ kiểm tra phần đo lường (λ, τ), KHÔNG chứng minh các đường dẫn cấu trúc (β) giống nhau giữa 3 nước."),
            ("Cập nhật so với bản cũ", "Khác với slide cũ, pipeline main hiện tại đã kiểm định và đạt cả 3 cấp độ bất biến."),
        ],
        font_size=13.5, space_after=8,
    )

    # =========================================================================
    # SLIDE 9: Kết quả SEM tổng thể (Pooled Model) - Clean Data Table
    # =========================================================================
    s9 = blank_slide(prs)
    add_header(s9, "7. Kết quả SEM gộp", "Bảng hệ số đường dẫn Mô hình cấu trúc tổng thể (N = 1,017)", 9)

    tbl_s9 = s9.shapes.add_table(16, 5, Inches(0.6), Inches(1.42), Inches(8.85), Inches(5.45))
    headers_s9 = ["Giả thuyết", "Đường dẫn", "β chuẩn hóa", "p-value", "Đánh giá"]
    rows_s9 = []
    hl_s9 = {}
    for idx, r in enumerate(pooled_sem, start=1):
        beta = float(r["std_beta"])
        pv = float(r["p_value"])
        p_txt = "< 0.001" if pv < 0.001 else f"{pv:.4f}"
        if pv >= 0.05:
            eval_txt = "Không có ý nghĩa (ns)"
            hl_s9[(idx, 2)] = MUTED
            hl_s9[(idx, 4)] = MUTED
        elif beta >= 0:
            eval_txt = "Tác động dương (+)"
            hl_s9[(idx, 2)] = GREEN
            hl_s9[(idx, 4)] = GREEN
        else:
            eval_txt = "Tác động âm (−)"
            hl_s9[(idx, 2)] = RED
            hl_s9[(idx, 4)] = RED
        rows_s9.append([
            r["path_label"],
            r["path"].replace("->", " → "),
            f"{beta:+.4f}",
            p_txt,
            eval_txt,
        ])
    style_table(tbl_s9.table, [1.15, 2.75, 1.45, 1.25, 2.25], headers_s9, rows_s9, font_size=10.2, highlight_cols=hl_s9)

    add_card(s9, 9.65, 1.42, 3.08, 5.45, fill=LIGHT_BG, border=CARD_BORDER)
    add_text(s9, 9.82, 1.60, 2.75, 0.35, "Tóm tắt Pooled SEM", size=16, bold=True, color=NAVY)
    add_bullets(
        s9, 9.82, 2.08, 2.75, 4.6,
        [
            ("Độ phù hợp", f"χ² = {float(sem_fit['chi2']):.2f} (df={sem_fit['df']}, p={float(sem_fit['p_value']):.4f}), CFI = 1.000, RMSEA = 0.000, SRMR = 0.0218."),
            ("Mức giải thích R²", "ATT: 37.04%\nRESP: 46.77%\nREPORT: 14.55%."),
            ("Động lực mạnh nhất", "TOOL (+0.1824***), COMM trực tiếp (+0.2126***) và AWARE (+0.1058*)."),
            ("Không có ý nghĩa (ns)", "H1c (p=0.7235), H4a (p=0.1143), H5 (p=0.1069), H6 (p=0.0571), H7b (p=0.5146)."),
        ],
        font_size=12.5, space_after=10,
    )

    # =========================================================================
    # SLIDE 10: Phát hiện chính & Hiệu ứng Boomerang của COMM
    # =========================================================================
    s10 = blank_slide(prs)
    add_header(s10, "7. Phân tích sâu SEM gộp", "Hiệu ứng \"Boomerang\" của Giao tiếp & Vai trò Công cụ báo cáo", 10)

    add_card(s10, 0.6, 1.55, 6.0, 5.15, fill=SOFT_RED, border=RED)
    add_text(s10, 0.85, 1.78, 5.5, 0.45, "Nghịch lý / Hiệu ứng \"Boomerang\" của COMM", size=17.5, bold=True, color=RED)
    add_bullets(
        s10, 0.85, 2.38, 5.5, 4.1,
        [
            ("Tác động âm lên biến trung gian", "COMM → ATT: β = −0.2228 (p < 0.001)\nCOMM → RESP: β = −0.1785 (p < 0.001)."),
            ("Nhưng tác động dương trực tiếp lên hành vi", "COMM → REPORT: β = +0.2126 (p < 0.001)."),
            ("Diễn giải từ bài báo & mô hình", "Truyền thông ATTT dày đặc hoặc mang tính áp đặt có thể gây mệt mỏi/phản kháng về mặt thái độ, nhưng vẫn tạo áp lực tuân thủ trực tiếp giúp tăng tần suất báo cáo."),
            ("Hệ quả trung gian", "Do hiệu ứng gián tiếp qua ATT/RESP không mạnh ở Pooled, đường truyền trực tiếp từ COMM lại là kênh nổi bật."),
        ],
        font_size=14, space_after=11,
    )

    add_card(s10, 6.85, 1.55, 5.88, 2.45, fill=SOFT_TEAL, border=TEAL)
    add_text(s10, 7.1, 1.75, 5.4, 0.4, "Công cụ báo cáo (TOOL) là đòn bẩy rõ nhất", size=16.5, bold=True, color=TEAL)
    add_bullets(
        s10, 7.1, 2.25, 5.4, 1.6,
        [
            ("H7a: TOOL → REPORT", "β = +0.1824 (p < 0.001) — chỉ cần có nút/quy trình báo cáo rõ ràng là tăng mạnh hành vi báo cáo."),
            ("H7b: COMM × TOOL", "Ở mẫu gộp không có ý nghĩa (β = +0.0190, p = 0.5146 ns)."),
        ],
        font_size=13.5, space_after=8,
    )

    add_card(s10, 6.85, 4.25, 5.88, 2.45, fill=LIGHT_BG, border=NAVY)
    add_text(s10, 7.1, 4.45, 5.4, 0.4, "Các biến trung gian ATT & RESP ở mẫu gộp", size=16.5, bold=True, color=NAVY)
    add_bullets(
        s10, 7.1, 4.95, 5.4, 1.6,
        [
            ("NORM & AWARE dẫn dắt tâm lý", "NORM → ATT (+0.403***), NORM → RESP (+0.469***); AWARE → ATT (+0.349***), RESP (+0.345***)."),
            ("Nhưng chưa đủ mạnh để kéo REPORT ở Pooled", "ATT → REPORT (p = 0.1069 ns) và RESP → REPORT (p = 0.0571 ns) chỉ tiệm cận/không đạt ngưỡng 0.05."),
        ],
        font_size=13.5, space_after=8,
    )

    # =========================================================================
    # SLIDE 11: Đối chiếu DT092 với Bài báo gốc - Clean Data Table
    # =========================================================================
    s11 = blank_slide(prs)
    add_header(s11, "8. Đối chiếu bài báo", "So sánh 15 hệ số đường dẫn & R²: DT092 vs Petrič & Just (2025)", 11)

    tbl_s11 = s11.shapes.add_table(16, 5, Inches(0.6), Inches(1.42), Inches(8.5), Inches(5.45))
    headers_s11 = ["Đường dẫn", "Bài báo β", "DT092 β", "|Δβ|", "Mức khớp"]
    rows_s11 = []
    hl_s11 = {}
    for idx, r in enumerate(comp_rows, start=1):
        diff = float(r["abs_diff_pooled"])
        tier = r["tier_pooled"]
        if diff <= 0.05:
            hl_s11[(idx, 3)] = GREEN
            hl_s11[(idx, 4)] = GREEN
            tier_txt = "Tốt (≤ 0.05)"
        else:
            hl_s11[(idx, 3)] = AMBER
            hl_s11[(idx, 4)] = AMBER
            tier_txt = "Trung bình (≤ 0.10)"
        rows_s11.append([
            f"{r['hypothesis']}: {r['relationship'].replace('->', ' → ')}",
            f"{float(r['paper_pooled']):+.3f}",
            f"{float(r['simulated_pooled']):+.3f}",
            f"{diff:.4f}",
            tier_txt,
        ])
    style_table(tbl_s11.table, [3.55, 1.15, 1.15, 1.05, 1.60], headers_s11, rows_s11, font_size=9.8, highlight_cols=hl_s11)

    stats_comp = [
        ("MAE = 0.0378", "Sai số tuyệt đối trung bình của β trên 15 đường dẫn gộp", NAVY),
        ("11 / 15 paths", "Có |Δβ| ≤ 0.05; 4/15 trong (0.05, 0.10]; 0/15 > 0.10", GREEN),
        ("R² REPORT: 14.55%", "Thấp hơn bài báo (37.6%) do MLW trên dữ liệu tổng hợp vs WLSMV ordinal", AMBER),
    ]
    for i, (val, desc, col) in enumerate(stats_comp):
        y = 1.48 + i * 1.82
        add_card(s11, 9.28, y, 3.45, 1.60, fill=LIGHT_BG, border=col)
        add_text(s11, 9.45, y + 0.18, 3.1, 0.42, val, size=20, bold=True, color=col)
        add_text(s11, 9.45, y + 0.68, 3.1, 0.78, desc, size=12, color=DARK_TEXT)

    # =========================================================================
    # SLIDE 12: Phân tích Đa nhóm & Kiểm định Wald
    # =========================================================================
    s12 = blank_slide(prs)
    add_header(s12, "9. Phân tích đa nhóm", "Khác biệt giữa Đức, Anh, Mỹ được kiểm chứng bằng Wald & Z-test", 12)

    s12.shapes.add_picture(str(ASSETS / "fig_multigroup_wald.png"), Inches(0.55), Inches(1.42), width=Inches(9.2))

    add_card(s12, 9.9, 1.48, 2.85, 5.25, fill=LIGHT_BG, border=NAVY)
    add_text(s12, 10.05, 1.65, 2.55, 0.45, "Nguyên tắc R4 (Chống ngộ nhận)", size=14.5, bold=True, color=NAVY)
    add_bullets(
        s12, 10.05, 2.18, 2.55, 4.4,
        [
            ("Không đoán theo cảm tính", "Không kết luận 2 nước khác nhau chỉ vì một nước p < 0.05 còn nước kia ns."),
            ("H5 (Wald p=0.0248)", "DE (+0.158) & US (+0.119) trái chiều với UK (−0.132); DE–UK p=0.0159, UK–US p=0.0160."),
            ("H6 (UK–US p=0.0167)", "Trách nhiệm thúc đẩy báo cáo rất mạnh ở Anh (+0.310, p=0.0043), gần như bằng 0 ở Mỹ (+0.006 ns)."),
            ("H7b (Wald p=0.0215)", "Tương tác COMM×TOOL chỉ có ý nghĩa ở Mỹ (+0.101, p=0.0127)."),
        ],
        font_size=11.8, space_after=8,
    )

    # =========================================================================
    # SLIDE 13: Tổng hợp Kiểm định 15 Giả thuyết
    # =========================================================================
    s13 = blank_slide(prs)
    add_header(s13, "10. Tổng hợp giả thuyết", "Bảng đối chiếu kết quả 15 giả thuyết (Pooled, Đa nhóm & Bài báo)", 13)

    tbl_h = s13.shapes.add_table(16, 6, Inches(0.6), Inches(1.42), Inches(12.13), Inches(5.45))
    headers_h = ["Giả thuyết & Đường dẫn", "Pooled β (p)", "Đức / Anh / Mỹ", "Kết luận DT092 (Pooled)", "Đa nhóm (DT092)", "Bài báo gốc"]
    rows_h = []
    hl = {}
    for idx, r in enumerate(hyp_rows, start=1):
        p_val = float(r["pooled_p"])
        p_txt = "<0.001" if p_val < 0.001 else f"{p_val:.4f}"
        de_s = "✓" if float(r["germany_p"]) < 0.05 else "ns"
        uk_s = "✓" if float(r["uk_p"]) < 0.05 else "ns"
        us_s = "✓" if float(r["usa_p"]) < 0.05 else "ns"
        dt_status = r["pooled_status"]
        rows_h.append([
            f"{r['hypothesis']}: {r['relationship'].replace('->', '→')}",
            f"{float(r['pooled_beta']):+.3f} ({p_txt})",
            f"{de_s} / {uk_s} / {us_s}",
            dt_status,
            r["overall_multigroup_status"],
            r["paper_overall_status"],
        ])
        if "Supported" in dt_status and "Not" not in dt_status:
            hl[(idx, 3)] = GREEN
        elif "Not" in dt_status:
            hl[(idx, 3)] = RED
        else:
            hl[(idx, 3)] = AMBER

    style_table(tbl_h.table, [3.15, 1.85, 1.45, 1.9, 1.9, 1.88], headers_h, rows_h, font_size=9.8, highlight_cols=hl)

    # =========================================================================
    # SLIDE 14: Kiểm định độ bền (OLS-HC3 & 5 Seeds) - Clean Data Table
    # =========================================================================
    s14 = blank_slide(prs)
    add_header(s14, "11. Kiểm định độ bền", "Bảng đối chiếu OLS-HC3 & Độ ổn định qua 5 hạt giống (20261029–20261102)", 14)

    tbl_s14 = s14.shapes.add_table(16, 6, Inches(0.6), Inches(1.42), Inches(8.55), Inches(5.45))
    headers_s14 = ["Đường dẫn", "SEM β", "OLS-HC3 β", "5-Seed Mean ± SD", "Sig (/5)", "Cùng dấu"]
    rows_s14 = []
    hl_s14 = {}
    for idx, r in enumerate(rob_rows, start=1):
        sr = r["sig_rate_5seeds"]
        if sr == "5/5":
            hl_s14[(idx, 4)] = GREEN
        elif sr == "0/5":
            hl_s14[(idx, 4)] = MUTED
        else:
            hl_s14[(idx, 4)] = AMBER
        hl_s14[(idx, 5)] = GREEN
        rows_s14.append([
            f"{r['path_label']}: {r['path'].replace('->', ' → ')}",
            f"{float(r['sem_std_beta']):+.3f}",
            f"{float(r['ols_hc3_std_beta']):+.3f}",
            f"{float(r['multiseed_mean_beta']):+.3f} ± {float(r['multiseed_sd_beta']):.3f}",
            sr,
            "✓" if r["sign_agreement"] == "True" else "✗",
        ])
    style_table(tbl_s14.table, [3.05, 1.0, 1.15, 1.65, 0.85, 0.85], headers_s14, rows_s14, font_size=9.5, highlight_cols=hl_s14)

    add_card(s14, 9.3, 1.42, 3.43, 5.45, fill=LIGHT_BG, border=CARD_BORDER)
    add_text(s14, 9.48, 1.62, 3.08, 0.4, "Kết quả Robustness Check", size=16, bold=True, color=NAVY)
    add_bullets(
        s14, 9.48, 2.12, 3.08, 4.5,
        [
            ("15/15 đồng thuận dấu", "Tất cả 15 đường dẫn đều giữ nguyên chiều tác động (+/-) giữa SEM và OLS-HC3 (bền với phương sai thay đổi)."),
            ("Ổn định cao (5/5 seeds)", "9 đường dẫn (H1a, H1b, H2a, H2b, H3a, H3b, H3c, H4b, H7a) đạt p < 0.05 trên cả 5/5 lần sinh dữ liệu."),
            ("Biến động ở ranh giới", "H4a đạt 3/5; H2c & H6 đạt 2/5; H1c & H5 đạt 1/5; riêng H7b đạt 0/5 ở mô hình gộp."),
            ("Chuẩn thống kê", "Báo cáo phân phối min–median–max p và tỷ lệ sig_rate (/5), KHÔNG lấy trung bình p-value."),
        ],
        font_size=12.3, space_after=9,
    )

    # =========================================================================
    # SLIDE 15: Hạn chế & Hướng phát triển tiếp theo
    # =========================================================================
    s15 = blank_slide(prs)
    add_header(s15, "12. Hạn chế & Hướng đi tiếp theo", "Nhìn nhận thẳng thắn các giới hạn hiện tại & Kế hoạch hoàn thiện", 15)

    add_card(s15, 0.6, 1.55, 5.9, 5.15, fill=SOFT_RED, border=RED)
    add_text(s15, 0.85, 1.78, 5.4, 0.4, "4 Hạn chế cốt lõi của nghiên cứu hiện tại", size=17, bold=True, color=RED)
    add_bullets(
        s15, 0.85, 2.30, 5.4, 4.2,
        [
            ("Dữ liệu tổng hợp (Synthetic)", "Mẫu N=1,017 sinh bằng Gaussian-copula từ tham số bài báo; dùng để tái lập và kiểm chứng pipeline, không thay thế khảo sát người dùng thật."),
            ("MLW vs WLSMV", "semopy dùng MLW (xem Likert là liên tục) thay vì WLSMV cho biến thứ bậc → làm suy giảm R² (14.55% vs 37.6%) và tạo hiện tượng RMSEA ≈ 0."),
            ("Cỡ mẫu UK nhỏ (n=205)", "Hạn chế lực thống kê (statistical power) trong các kiểm định đa nhóm liên quan đến Anh."),
            ("AVE dưới 0.50 ở KNOW & COMM", "KNOW (0.440) và COMM (0.482) chưa đạt chuẩn AVE ≥ 0.50 dù CR > 0.75."),
        ],
        font_size=13.5, space_after=11,
    )

    add_card(s15, 6.8, 1.55, 5.93, 5.15, fill=SOFT_TEAL, border=TEAL)
    add_text(s15, 7.05, 1.78, 5.4, 0.4, "Hướng phát triển cho giai đoạn cuối kỳ", size=17, bold=True, color=TEAL)
    add_bullets(
        s15, 7.05, 2.30, 5.4, 4.2,
        [
            ("Thay thế bằng dữ liệu thực tế", "Tìm kiếm bộ dữ liệu thực nghiệm sạch từ nguồn mở (như Kaggle / kho học thuật) để kiểm định lại khung ISCB mà không rò rỉ dữ liệu."),
            ("Tinh chỉnh & Cải thiện mô hình", "Xử lý các thang đo có AVE thấp, bổ sung ước lượng phù hợp cho biến thứ bậc hoặc kết hợp mô hình hiện đại."),
            ("Mở rộng bối cảnh văn hóa", "Không giới hạn ở 3 nước phương Tây (DE, UK, US), hướng tới so sánh đa vùng/đa tổ chức thực tế hơn."),
        ],
        font_size=13.8, space_after=14,
    )

    prs.save(str(OUT_PPTX))
    print(f"Saved {OUT_PPTX} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
