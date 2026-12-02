"""Export a matching 16:9 PDF (DT092_Midterm_Presentation.pdf) from the same verified data & charts."""

from __future__ import annotations

import csv
import html
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TABLES = ROOT / "results" / "tables"
ASSETS = ROOT / "scripts" / "02_midterm_slides" / "assets"
HTML_PATH = ROOT / "scripts" / "02_midterm_slides" / "assets" / "midterm_print.html"
OUT_PDF = ROOT / "docs" / "04_midterm_archive" / "DT092_Midterm_Presentation.pdf"
EDGE = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")


def read_csv(name: str) -> list[dict[str, str]]:
    with open(TABLES / name, "r", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def esc(s: str) -> str:
    return html.escape(str(s))


def slide_shell(num: int, section: str, title: str, body: str) -> str:
    return f"""
    <section class="slide">
      <div class="top-bar"></div>
      <div class="header">
        <span class="pill">{esc(section.upper())}</span>
        <h1>{esc(title)}</h1>
      </div>
      <div class="content">{body}</div>
      <div class="footer">
        <span>DT092 – Văn hóa ATTT &amp; Hành vi Báo cáo Phishing  |  Tái lập có chọn lọc &amp; mở rộng trên dữ liệu tổng hợp</span>
        <span class="pg">Slide {num} / 15</span>
      </div>
    </section>
    """


def main() -> None:
    cfa_fit = {r["group"]: r for r in read_csv("table2_cfa_fit_indices.csv")}
    pooled_sem = read_csv("table5_pooled_sem.csv")
    sem_fit = read_csv("table5_sem_fit_indices.csv")[0]
    inv_rows = read_csv("table7_measurement_invariance.csv")
    hyp_rows = read_csv("table8_hypothesis_testing.csv")
    comp_rows = read_csv("paper_comparison.csv")
    rob_rows = read_csv("table9_robustness_hc3.csv")
    with open(ROOT / "results" / "verification_report.json", "r", encoding="utf-8") as f:
        verif = json.load(f)
    passed_checks = sum(1 for c in verif.get("checks", []) if c.get("passed"))
    total_checks = len(verif.get("checks", []))

    def img_uri(name: str) -> str:
        return (ASSETS / name).resolve().as_uri()

    slides = []

    # Slide 1
    slides.append(f"""
    <section class="slide cover">
      <div class="cover-navy"></div>
      <div class="cover-teal"></div>
      <div class="cover-body">
        <div class="cover-badge">BÁO CÁO GIỮA KỲ  •  ĐỀ TÀI DT092</div>
        <h1 class="cover-title">Văn hóa An toàn thông tin &amp; Mô hình<br>Báo cáo Phishing Đa quốc gia (DE, UK, US)</h1>
        <p class="cover-sub">Tái lập có chọn lọc và mở rộng kiểm định thống kê trên dữ liệu tổng hợp (N = 1,017)</p>
        <div class="ref-box">
          <strong>Cơ sở nghiên cứu gốc:</strong><br>
          Petrič, G., &amp; Just, J. N. (2025). Information security culture and phishing-reporting model: structural equivalence across Germany, UK, and USA. <em>Journal of Cybersecurity</em>, 11(1), tyaf011. DOI: 10.1093/cybsec/tyaf011
        </div>
        <div class="cover-meta">
          <span>Phương pháp: CFA • Measurement Invariance • Multigroup SEM • OLS-HC3</span>
          <span>Pipeline: Python + semopy (MLW)  |  Seed: 20261029</span>
        </div>
      </div>
    </section>
    """)

    # Slide 2
    slides.append(slide_shell(2, "1. Giới thiệu & Đặt vấn đề", "Bối cảnh Phishing & Hai câu hỏi nghiên cứu cốt lõi", """
      <div class="grid-2">
        <div class="card gray">
          <h3>Vì sao nghiên cứu hành vi báo cáo Phishing?</h3>
          <ul>
            <li><strong>Mối đe dọa hàng đầu:</strong> Phishing và lừa đảo email doanh nghiệp (BEC) vẫn là vector tấn công phổ biến nhất nhắm vào con người.</li>
            <li><strong>Khoảng trống nghiên cứu:</strong> Nhiều nghiên cứu trước chỉ tập trung vào "vì sao nhân viên bị lừa", ít phân tích động lực "chủ động báo cáo email đáng ngờ".</li>
            <li><strong>Chuyển dịch Human Firewall:</strong> Khi bộ lọc kỹ thuật lọt lưới, hành vi báo cáo của nhân viên là tuyến phòng thủ cuối cùng giúp IT phản ứng sớm.</li>
            <li><strong>Góc nhìn văn hóa ATTT:</strong> Chuẩn mực hỗ trợ, nhận thức chính sách, kiến thức và giao tiếp có thực sự chuyển hóa thành thái độ, trách nhiệm và hành động?</li>
          </ul>
        </div>
        <div class="stack-2">
          <div class="card white b-blue">
            <h3 class="c-blue">RQ1 – Mô hình nhân quả tổng thể</h3>
            <p>Những yếu tố nào của văn hóa an toàn thông tin (Chuẩn mực, Nhận thức, Kiến thức, Giao tiếp, Thái độ, Trách nhiệm) và Công cụ báo cáo tác động đến tần suất báo cáo email phishing?</p>
          </div>
          <div class="card white b-teal">
            <h3 class="c-teal">RQ2 – Khác biệt đa quốc gia (DE, UK, US)</h3>
            <p>Cấu trúc quan hệ này có đồng nhất giữa 3 quốc gia Đức (n=306), Anh (n=205) và Mỹ (n=506) không? Trong DT092, điều này được kiểm chứng bằng kiểm định Wald và Z-test.</p>
          </div>
        </div>
      </div>
    """))

    # Slide 3
    slides.append(slide_shell(3, "2. Khung lý thuyết", "Mô hình cấu trúc ISCB & 15 giả thuyết nghiên cứu (H1a – H7b)", """
      <div class="iscb-grid">
        <div class="col-ivs">
          <div class="node"><strong>NORM</strong><span>Chuẩn mực hỗ trợ ATTT (H1a, H1b, H1c)</span></div>
          <div class="node"><strong>AWARE</strong><span>Nhận thức chính sách ISP (H2a, H2b, H2c)</span></div>
          <div class="node"><strong>COMM</strong><span>Chất lượng giao tiếp (H3a, H3b, H3c)</span></div>
          <div class="node"><strong>KNOW</strong><span>Kiến thức ATTT (H4a, H4b)</span></div>
        </div>
        <div class="arrow-col">➔<br>➔<br>➔<br>➔</div>
        <div class="col-meds">
          <div class="node med"><strong>ATT – Thái độ với ATTT</strong><span>Biến trung gian (H5 → REPORT)</span></div>
          <div class="node med"><strong>RESP – Ý thức trách nhiệm</strong><span>Biến trung gian (H6 → REPORT)</span></div>
        </div>
        <div class="arrow-col">➔<br><br>➔</div>
        <div class="col-out">
          <div class="node out"><strong>REPORT</strong><span>Tần suất báo cáo email phishing (Biến phụ thuộc chính)</span></div>
          <div class="node mod"><strong>TOOL (H7a)</strong><span>Có nút/công cụ báo cáo (0/1)</span></div>
          <div class="node mod"><strong>COMM × TOOL (H7b)</strong><span>Tác động điều tiết (Mean-centered)</span></div>
        </div>
      </div>
      <p class="note-bottom">Nền tảng lý thuyết: Văn hóa tổ chức (Schein) + Mô hình KAB + Thuyết hành vi có kế hoạch (TRA/TPB) + Chuẩn mực xã hội.</p>
    """))

    # Slide 4
    slides.append(slide_shell(4, "3. Dữ liệu & Đo lường", "Dữ liệu tổng hợp đa nhóm (N = 1,017) & Đặc tả biến số", f"""
      <div class="grid-asym-l">
        <div>
          <div class="hero-row">
            <div class="hero"><div class="hv">1,017</div><div class="hd">Tổng mẫu tổng hợp<br>DE: 306 | UK: 205 | US: 506</div></div>
            <div class="hero b-teal"><div class="hv c-teal">28 cột</div><div class="hd">24 items (6 × 4)<br>+ TOOL + REPORT + ID/Country</div></div>
            <div class="hero b-blue"><div class="hv c-blue">20261029</div><div class="hd">Seed cố định (Copula)<br>Tái lập chuẩn xác 100%</div></div>
          </div>
          <div class="card white" style="margin-top:12px;">
            <h3 class="c-red">Minh bạch nguồn gốc dữ liệu (DATASET_DECLARATION.md)</h3>
            <ul>
              <li><strong>Không phải khảo sát thật:</strong> Đây là dữ liệu tổng hợp (synthetic) sinh theo tham số công bố của Petrič &amp; Just (2025).</li>
              <li><strong>Xử lý biến đảo chiều:</strong> 5 câu hỏi ngược chiều {{KNOW3, AWARE3, NORM3, ATT2, ATT3}} được mã hóa ngược trước khi chạy CFA/SEM.</li>
              <li><strong>Biến đầu ra &amp; công cụ:</strong> TOOL nhị phân (0/1); REPORT thang Likert 1–5.</li>
              <li><strong>Khác biệt số item:</strong> DT092 dùng 24 items (4/nhân tố) trên 28 cột, gọn hơn bộ gốc 36/40 biến.</li>
            </ul>
          </div>
        </div>
        <div class="chart-wrap"><img src="{img_uri('fig_sample_dist.png')}" alt="Sample Distribution"></div>
      </div>
    """))

    # Slide 5
    slides.append(slide_shell(5, "4. Quy trình thực nghiệm", "Pipeline phân tích 4 bước & Hệ thống kiểm chứng tự động", f"""
      <div class="steps-4">
        <div class="card gray"><span class="step-tag">Bước 1</span><h3>Sinh dữ liệu &amp; Mô tả</h3><p>Sinh N=1,017 mẫu theo quốc gia (seed=20261029), đảo chiều 5 items, kiểm tra phân bố &amp; tương quan.</p></div>
        <div class="card gray"><span class="step-tag">Bước 2</span><h3>CFA &amp; Bất biến đo lường</h3><p>Kiểm định cấu trúc 6 nhân tố (MLW), tính α, CR, AVE; kiểm tra Configural → Metric → Scalar.</p></div>
        <div class="card gray"><span class="step-tag">Bước 3</span><h3>SEM Gộp &amp; Đa nhóm</h3><p>Ước lượng 15 đường dẫn trên Pooled &amp; DE/UK/US; kiểm định khác biệt quốc gia bằng Wald χ²(2) &amp; Z-test.</p></div>
        <div class="card gray"><span class="step-tag">Bước 4</span><h3>Kiểm định độ bền</h3><p>Đối chiếu với OLS-HC3 (bền phương sai thay đổi) và lặp lại trên 5 seeds (20261029–20261102).</p></div>
      </div>
      <div class="card soft-green b-green" style="margin-top:16px;">
        <h3 class="c-green">Kiểm chứng tự động &amp; Khác biệt phương pháp ước lượng</h3>
        <ul>
          <li><strong>Kiểm chứng hệ thống:</strong> {passed_checks}/{total_checks} verification checks PASS (verification_report.json) và 120/120 E2E tests đạt chuẩn tái lập.</li>
          <li><strong>Lưu ý kỹ thuật (MLW vs WLSMV):</strong> Bài báo dùng R/lavaan với WLSMV (biến thứ bậc); DT092 dùng Python/semopy với MLW (xem thang Likert như liên tục).</li>
        </ul>
      </div>
    """))

    # Slide 6
    slides.append(slide_shell(6, "5. Kết quả CFA", "Độ phù hợp mô hình đo lường (Model Fit Indices)", f"""
      <table>
        <thead><tr><th>Nhóm / Nguồn</th><th>N</th><th>χ² (df)</th><th>CFI</th><th>TLI</th><th>RMSEA</th><th>SRMR</th></tr></thead>
        <tbody>
          <tr><td>DT092 Pooled</td><td>1,017</td><td>{float(cfa_fit['POOLED']['chi2']):.2f} ({cfa_fit['POOLED']['df']})</td><td>{float(cfa_fit['POOLED']['cfi']):.4f}</td><td>{float(cfa_fit['POOLED']['tli']):.4f}</td><td>{float(cfa_fit['POOLED']['rmsea']):.4f}</td><td>{float(cfa_fit['POOLED']['srmr']):.4f}</td></tr>
          <tr><td>DT092 Đức (DE)</td><td>306</td><td>{float(cfa_fit['DE']['chi2']):.2f} ({cfa_fit['DE']['df']})</td><td>{float(cfa_fit['DE']['cfi']):.4f}</td><td>{float(cfa_fit['DE']['tli']):.4f}</td><td>{float(cfa_fit['DE']['rmsea']):.4f}</td><td>{float(cfa_fit['DE']['srmr']):.4f}</td></tr>
          <tr><td>DT092 Anh (UK)</td><td>205</td><td>{float(cfa_fit['UK']['chi2']):.2f} ({cfa_fit['UK']['df']})</td><td>{float(cfa_fit['UK']['cfi']):.4f}</td><td>{float(cfa_fit['UK']['tli']):.4f}</td><td>{float(cfa_fit['UK']['rmsea']):.4f}</td><td>{float(cfa_fit['UK']['srmr']):.4f}</td></tr>
          <tr><td>DT092 Mỹ (US)</td><td>506</td><td>{float(cfa_fit['US']['chi2']):.2f} ({cfa_fit['US']['df']})</td><td>{float(cfa_fit['US']['cfi']):.4f}</td><td>{float(cfa_fit['US']['tli']):.4f}</td><td>{float(cfa_fit['US']['rmsea']):.4f}</td><td>{float(cfa_fit['US']['srmr']):.4f}</td></tr>
          <tr><td>Bài báo gốc (WLSMV)</td><td>1,017</td><td>1493.20 (284)</td><td>0.94</td><td>—</td><td>0.065</td><td>—</td></tr>
        </tbody>
      </table>
      <div class="card soft-amber b-amber" style="margin-top:16px;">
        <h3 class="c-amber">Giải thích kỹ thuật: Vì sao RMSEA ≈ 0.000 và CFI ≈ 1.000 trên dữ liệu tổng hợp?</h3>
        <ul>
          <li><strong>Khớp đúng quá trình sinh dữ liệu (DGP):</strong> Dữ liệu tổng hợp được sinh từ chính cấu trúc tuyến tính 6 nhân tố mà CFA ước lượng nên không có sai số mô hình ẩn (λ = 0).</li>
          <li><strong>Cắt ngưỡng χ² ≤ df:</strong> Trong mẫu hữu hạn, khi χ² = 231.34 ≤ df = 237, công thức RMSEA = √max((χ² − df)/(df·(N−G)), 0) cho kết quả 0.0000; khác với khảo sát thật luôn có nhiễu nhận thức (RMSEA = 0.065).</li>
        </ul>
      </div>
    """))

    # Slide 7
    slides.append(slide_shell(7, "5. Kết quả CFA", "Độ tin cậy (α, CR) & Giá trị hội tụ (AVE) của 6 nhân tố", f"""
      <div class="grid-asym-r">
        <div class="chart-wrap"><img src="{img_uri('fig_cfa_reliability.png')}" alt="CFA Reliability"></div>
        <div class="card gray">
          <h3>Đánh giá trung thực thang đo</h3>
          <ul>
            <li><strong>Độ tin cậy nội tại đạt 6/6:</strong> Cronbach's α (0.758 – 0.856) và CR (0.758 – 0.856) đều vượt ngưỡng 0.70.</li>
            <li><strong>4/6 nhân tố đạt AVE ≥ 0.50:</strong> ATT (0.598), RESP (0.582), NORM (0.528), AWARE (0.528) đạt giá trị hội tụ tốt.</li>
            <li><strong>2 nhân tố AVE dưới 0.50:</strong> KNOW (0.440) và COMM (0.482) có AVE &lt; 0.50 (hệ số tải ~0.65–0.70).</li>
            <li><strong>Lý do chấp nhận (Fornell-Larcker):</strong> Vì CR của KNOW (0.758) và COMM (0.788) đều vượt xa 0.70, thang đo vẫn đủ điều kiện giữ lại để chạy SEM đối chiếu.</li>
          </ul>
        </div>
      </div>
    """))

    # Slide 8
    slides.append(slide_shell(8, "6. Phân tích mở rộng", "Kiểm định Bất biến đo lường đa nhóm (Measurement Invariance)", f"""
      <table>
        <thead><tr><th>Cấp độ bất biến</th><th>Ràng buộc</th><th>χ² (df)</th><th>CFI</th><th>ΔCFI</th><th>SRMR</th><th>ΔSRMR</th></tr></thead>
        <tbody>
          <tr><td>Configural (Cấu hình)</td><td>Cùng cấu trúc nhân tố</td><td>{float(inv_rows[0]['chi2']):.2f} ({inv_rows[0]['df']})</td><td>{float(inv_rows[0]['cfi']):.4f}</td><td>—</td><td>{float(inv_rows[0]['srmr']):.4f}</td><td>—</td></tr>
          <tr><td>Metric (Hệ số tải)</td><td>Bằng nhau λ giữa 3 nước</td><td>{float(inv_rows[1]['chi2']):.2f} ({inv_rows[1]['df']})</td><td>{float(inv_rows[1]['cfi']):.4f}</td><td>{float(inv_rows[1]['delta_cfi']):.4f}</td><td>{float(inv_rows[1]['srmr']):.4f}</td><td>{float(inv_rows[1]['delta_srmr']):.4f}</td></tr>
          <tr><td>Scalar (Hệ số chặn)</td><td>Bằng nhau λ và τ</td><td>{float(inv_rows[2]['chi2']):.2f} ({inv_rows[2]['df']})</td><td>{float(inv_rows[2]['cfi']):.4f}</td><td>{float(inv_rows[2]['delta_cfi']):.4f}</td><td>{float(inv_rows[2]['srmr']):.4f}</td><td>{float(inv_rows[2]['delta_srmr']):.4f}</td></tr>
        </tbody>
      </table>
      <div class="grid-2" style="margin-top:16px;">
        <div class="card soft-green b-green">
          <h3 class="c-green">Kết quả đạt chuẩn Chen (2007)</h3>
          <ul>
            <li><strong>Metric &amp; Scalar đều đạt:</strong> |ΔCFI| = 0.0001 và 0.0008 (đều ≪ 0.010); ΔSRMR ≤ 0.0011 (≪ 0.015).</li>
            <li><strong>Ý nghĩa thực tiễn:</strong> Người trả lời ở Đức, Anh, Mỹ hiểu thang đo theo cùng một cách, cho phép so sánh công bằng hệ số SEM đa nhóm.</li>
          </ul>
        </div>
        <div class="card soft-red b-red">
          <h3 class="c-red">Lưu ý học thuật quan trọng</h3>
          <ul>
            <li><strong>Không đồng nhất với Structural Equivalence:</strong> Bất biến đo lường chỉ kiểm tra phần đo lường (λ, τ), KHÔNG chứng minh các đường dẫn cấu trúc (β) giống nhau giữa 3 nước.</li>
            <li><strong>Cập nhật so với bản cũ:</strong> Khác với slide cũ, pipeline main hiện tại đã kiểm định và đạt cả 3 cấp độ bất biến.</li>
          </ul>
        </div>
      </div>
    """))

    # Slide 9
    s9_rows = []
    for r in pooled_sem:
        beta = float(r["std_beta"])
        pv = float(r["p_value"])
        pt = "&lt; 0.001" if pv < 0.001 else f"{pv:.4f}"
        if pv >= 0.05:
            cls, ev = "c-muted", "Không có ý nghĩa (ns)"
        elif beta >= 0:
            cls, ev = "c-green", "Tác động dương (+)"
        else:
            cls, ev = "c-red", "Tác động âm (−)"
        s9_rows.append(
            f"<tr><td>{esc(r['path_label'])}</td><td>{esc(r['path'].replace('->', ' → '))}</td>"
            f"<td class='{cls}'><strong>{beta:+.4f}</strong></td><td>{pt}</td>"
            f"<td class='{cls}'><strong>{ev}</strong></td></tr>"
        )
    slides.append(slide_shell(9, "7. Kết quả SEM gộp", "Bảng hệ số đường dẫn Mô hình cấu trúc tổng thể (N = 1,017)", f"""
      <div class="grid-asym-sem">
        <table class="compact">
          <thead><tr><th>Giả thuyết</th><th>Đường dẫn</th><th>β chuẩn hóa</th><th>p-value</th><th>Đánh giá</th></tr></thead>
          <tbody>{''.join(s9_rows)}</tbody>
        </table>
        <div class="card gray">
          <h3>Tóm tắt Pooled SEM</h3>
          <ul>
            <li><strong>Độ phù hợp:</strong> χ² = {float(sem_fit['chi2']):.2f} (df={sem_fit['df']}, p={float(sem_fit['p_value']):.4f}), CFI = 1.000, RMSEA = 0.000, SRMR = 0.0218.</li>
            <li><strong>Mức giải thích R²:</strong> ATT: 37.04% | RESP: 46.77% | REPORT: 14.55%.</li>
            <li><strong>Động lực mạnh nhất:</strong> TOOL (+0.1824***), COMM trực tiếp (+0.2126***) và AWARE (+0.1058*).</li>
            <li><strong>Không có ý nghĩa (ns):</strong> H1c (p=0.7235), H4a (p=0.1143), H5 (p=0.1069), H6 (p=0.0571), H7b (p=0.5146).</li>
          </ul>
        </div>
      </div>
    """))

    # Slide 10
    slides.append(slide_shell(10, "7. Phân tích sâu SEM gộp", "Hiệu ứng \"Boomerang\" của Giao tiếp & Vai trò Công cụ báo cáo", """
      <div class="grid-2">
        <div class="card soft-red b-red">
          <h3 class="c-red">Nghịch lý / Hiệu ứng "Boomerang" của COMM</h3>
          <ul>
            <li><strong>Tác động âm lên biến trung gian:</strong> COMM → ATT: β = −0.2228 (p &lt; 0.001); COMM → RESP: β = −0.1785 (p &lt; 0.001).</li>
            <li><strong>Nhưng tác động dương trực tiếp lên hành vi:</strong> COMM → REPORT: β = +0.2126 (p &lt; 0.001).</li>
            <li><strong>Diễn giải từ bài báo &amp; mô hình:</strong> Truyền thông ATTT dày đặc hoặc mang tính áp đặt có thể gây mệt mỏi về thái độ, nhưng vẫn tạo áp lực tuân thủ trực tiếp giúp tăng tần suất báo cáo.</li>
            <li><strong>Hệ quả trung gian:</strong> Do hiệu ứng gián tiếp qua ATT/RESP không mạnh ở Pooled, đường truyền trực tiếp từ COMM lại là kênh nổi bật.</li>
          </ul>
        </div>
        <div class="stack-2">
          <div class="card soft-teal b-teal">
            <h3 class="c-teal">Công cụ báo cáo (TOOL) là đòn bẩy rõ nhất</h3>
            <ul>
              <li><strong>H7a: TOOL → REPORT:</strong> β = +0.1824 (p &lt; 0.001) — chỉ cần có nút/quy trình báo cáo rõ ràng là tăng mạnh hành vi báo cáo.</li>
              <li><strong>H7b: COMM × TOOL:</strong> Ở mẫu gộp không có ý nghĩa (β = +0.0190, p = 0.5146 ns).</li>
            </ul>
          </div>
          <div class="card gray b-navy">
            <h3>Các biến trung gian ATT &amp; RESP ở mẫu gộp</h3>
            <ul>
              <li><strong>NORM &amp; AWARE dẫn dắt tâm lý:</strong> NORM → ATT (+0.403***), RESP (+0.469***); AWARE → ATT (+0.349***), RESP (+0.345***).</li>
              <li><strong>Chưa đủ mạnh để kéo REPORT ở Pooled:</strong> ATT → REPORT (p = 0.1069 ns) và RESP → REPORT (p = 0.0571 ns).</li>
            </ul>
          </div>
        </div>
      </div>
    """))

    # Slide 11
    s11_rows = []
    for r in comp_rows:
        diff = float(r["abs_diff_pooled"])
        cls = "c-green" if diff <= 0.05 else "c-amber"
        tier_txt = "Tốt (≤ 0.05)" if diff <= 0.05 else "Trung bình (≤ 0.10)"
        s11_rows.append(
            f"<tr><td>{esc(r['hypothesis'])}: {esc(r['relationship'].replace('->', ' → '))}</td>"
            f"<td>{float(r['paper_pooled']):+.3f}</td><td>{float(r['simulated_pooled']):+.3f}</td>"
            f"<td class='{cls}'><strong>{diff:.4f}</strong></td>"
            f"<td class='{cls}'><strong>{tier_txt}</strong></td></tr>"
        )
    slides.append(slide_shell(11, "8. Đối chiếu bài báo", "So sánh 15 hệ số đường dẫn & R²: DT092 vs Petrič & Just (2025)", f"""
      <div class="grid-asym-r">
        <table class="compact">
          <thead><tr><th>Đường dẫn</th><th>Bài báo β</th><th>DT092 β</th><th>|Δβ|</th><th>Mức khớp</th></tr></thead>
          <tbody>{''.join(s11_rows)}</tbody>
        </table>
        <div class="stack-3">
          <div class="card gray b-navy"><div class="hv">MAE = 0.0378</div><p>Sai số tuyệt đối trung bình của β trên 15 đường dẫn gộp.</p></div>
          <div class="card gray b-green"><div class="hv c-green">11 / 15 paths</div><p>Có |Δβ| ≤ 0.05; 4/15 trong (0.05, 0.10]; 0/15 &gt; 0.10.</p></div>
          <div class="card gray b-amber"><div class="hv c-amber">R² REPORT: 14.55%</div><p>Thấp hơn bài báo (37.6%) do MLW trên dữ liệu tổng hợp vs WLSMV ordinal.</p></div>
        </div>
      </div>
    """))

    # Slide 12
    slides.append(slide_shell(12, "9. Phân tích đa nhóm", "Khác biệt giữa Đức, Anh, Mỹ được kiểm chứng bằng Wald & Z-test", f"""
      <div class="grid-asym-sem">
        <div class="chart-wrap"><img src="{img_uri('fig_multigroup_wald.png')}" alt="Multigroup Wald"></div>
        <div class="card gray b-navy">
          <h3>Nguyên tắc R4 (Chống ngộ nhận)</h3>
          <ul>
            <li><strong>Không đoán theo cảm tính:</strong> Không kết luận 2 nước khác nhau chỉ vì một nước p &lt; 0.05 còn nước kia ns.</li>
            <li><strong>H5 (Wald p=0.0248):</strong> DE (+0.158) &amp; US (+0.119) trái chiều với UK (−0.132); DE–UK p=0.0159, UK–US p=0.0160.</li>
            <li><strong>H6 (UK–US p=0.0167):</strong> Trách nhiệm thúc đẩy báo cáo rất mạnh ở Anh (+0.310, p=0.0043), gần như bằng 0 ở Mỹ (+0.006 ns).</li>
            <li><strong>H7b (Wald p=0.0215):</strong> Tương tác COMM×TOOL chỉ có ý nghĩa ở Mỹ (+0.101, p=0.0127).</li>
          </ul>
        </div>
      </div>
    """))

    # Slide 13
    t_rows = []
    for r in hyp_rows:
        pv = float(r["pooled_p"])
        pt = "&lt;0.001" if pv < 0.001 else f"{pv:.4f}"
        de_s = "✓" if float(r["germany_p"]) < 0.05 else "ns"
        uk_s = "✓" if float(r["uk_p"]) < 0.05 else "ns"
        us_s = "✓" if float(r["usa_p"]) < 0.05 else "ns"
        st = r["pooled_status"]
        cls = "c-green" if ("Supported" in st and "Not" not in st) else ("c-red" if "Not" in st else "c-amber")
        t_rows.append(
            f"<tr><td>{esc(r['hypothesis'])}: {esc(r['relationship'].replace('->', '→'))}</td>"
            f"<td>{float(r['pooled_beta']):+.3f} ({pt})</td>"
            f"<td>{de_s} / {uk_s} / {us_s}</td>"
            f"<td class='{cls}'><strong>{esc(st)}</strong></td>"
            f"<td>{esc(r['overall_multigroup_status'])}</td>"
            f"<td>{esc(r['paper_overall_status'])}</td></tr>"
        )
    slides.append(slide_shell(13, "10. Tổng hợp giả thuyết", "Bảng đối chiếu kết quả 15 giả thuyết (Pooled, Đa nhóm & Bài báo)", f"""
      <table class="compact">
        <thead><tr><th>Giả thuyết &amp; Đường dẫn</th><th>Pooled β (p)</th><th>Đức / Anh / Mỹ</th><th>Kết luận DT092 (Pooled)</th><th>Đa nhóm (DT092)</th><th>Bài báo gốc</th></tr></thead>
        <tbody>{''.join(t_rows)}</tbody>
      </table>
    """))

    # Slide 14
    s14_rows = []
    for r in rob_rows:
        sr = r["sig_rate_5seeds"]
        cls = "c-green" if sr == "5/5" else ("c-muted" if sr == "0/5" else "c-amber")
        chk = "✓" if r["sign_agreement"] == "True" else "✗"
        s14_rows.append(
            f"<tr><td>{esc(r['path_label'])}: {esc(r['path'].replace('->', ' → '))}</td>"
            f"<td>{float(r['sem_std_beta']):+.3f}</td><td>{float(r['ols_hc3_std_beta']):+.3f}</td>"
            f"<td>{float(r['multiseed_mean_beta']):+.3f} ± {float(r['multiseed_sd_beta']):.3f}</td>"
            f"<td class='{cls}'><strong>{esc(sr)}</strong></td>"
            f"<td class='c-green'><strong>{chk}</strong></td></tr>"
        )
    slides.append(slide_shell(14, "11. Kiểm định độ bền", "Bảng đối chiếu OLS-HC3 & Độ ổn định qua 5 hạt giống (20261029–20261102)", f"""
      <div class="grid-asym-r">
        <table class="compact">
          <thead><tr><th>Đường dẫn</th><th>SEM β</th><th>OLS-HC3 β</th><th>5-Seed Mean ± SD</th><th>Sig (/5)</th><th>Cùng dấu</th></tr></thead>
          <tbody>{''.join(s14_rows)}</tbody>
        </table>
        <div class="card gray">
          <h3>Kết quả Robustness Check</h3>
          <ul>
            <li><strong>15/15 đồng thuận dấu:</strong> Tất cả 15 đường dẫn đều giữ nguyên chiều tác động (+/-) giữa SEM và OLS-HC3.</li>
            <li><strong>Ổn định cao (5/5 seeds):</strong> 9 đường dẫn (H1a, H1b, H2a, H2b, H3a, H3b, H3c, H4b, H7a) đạt p &lt; 0.05 trên cả 5/5 lần sinh dữ liệu.</li>
            <li><strong>Biến động ở ranh giới:</strong> H4a đạt 3/5; H2c &amp; H6 đạt 2/5; H1c &amp; H5 đạt 1/5; riêng H7b đạt 0/5 ở mô hình gộp.</li>
            <li><strong>Chuẩn thống kê:</strong> Báo cáo phân phối min–median–max p và tỷ lệ sig_rate (/5), KHÔNG lấy trung bình p-value.</li>
          </ul>
        </div>
      </div>
    """))

    # Slide 15
    slides.append(slide_shell(15, "12. Hạn chế & Hướng đi tiếp theo", "Nhìn nhận thẳng thắn các giới hạn hiện tại & Kế hoạch hoàn thiện", """
      <div class="grid-2">
        <div class="card soft-red b-red">
          <h3 class="c-red">4 Hạn chế cốt lõi của nghiên cứu hiện tại</h3>
          <ul>
            <li><strong>Dữ liệu tổng hợp (Synthetic):</strong> Mẫu N=1,017 sinh bằng Gaussian-copula từ tham số bài báo; dùng để tái lập và kiểm chứng pipeline, không thay thế khảo sát người dùng thật.</li>
            <li><strong>MLW vs WLSMV:</strong> semopy dùng MLW (xem Likert là liên tục) thay vì WLSMV cho biến thứ bậc → làm suy giảm R² (14.55% vs 37.6%) và tạo hiện tượng RMSEA ≈ 0.</li>
            <li><strong>Cỡ mẫu UK nhỏ (n=205):</strong> Hạn chế lực thống kê (statistical power) trong các kiểm định đa nhóm liên quan đến Anh.</li>
            <li><strong>AVE dưới 0.50 ở KNOW &amp; COMM:</strong> KNOW (0.440) và COMM (0.482) chưa đạt chuẩn AVE ≥ 0.50 dù CR &gt; 0.75.</li>
          </ul>
        </div>
        <div class="card soft-teal b-teal">
          <h3 class="c-teal">Hướng phát triển cho giai đoạn cuối kỳ</h3>
          <ul>
            <li><strong>Thay thế bằng dữ liệu thực tế:</strong> Tìm kiếm bộ dữ liệu thực nghiệm sạch từ nguồn mở (như Kaggle / kho học thuật) để kiểm định lại khung ISCB mà không rò rỉ dữ liệu.</li>
            <li><strong>Tinh chỉnh &amp; Cải thiện mô hình:</strong> Xử lý các thang đo có AVE thấp, bổ sung ước lượng phù hợp cho biến thứ bậc hoặc kết hợp mô hình hiện đại.</li>
            <li><strong>Mở rộng bối cảnh văn hóa:</strong> Không giới hạn ở 3 nước phương Tây (DE, UK, US), hướng tới so sánh đa vùng/đa tổ chức thực tế hơn.</li>
          </ul>
        </div>
      </div>
    """))

    doc = f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<title>DT092 Midterm Presentation</title>
<style>
  @page {{ size: 13.333in 7.5in; margin: 0; }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{ font-family: 'Segoe UI', Calibri, Arial, sans-serif; color: #1A202C; background: #fff; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
  .slide {{ width: 13.333in; height: 7.5in; position: relative; overflow: hidden; page-break-after: always; background: #fff; padding: 0.24in 0.6in 0.45in; }}
  .top-bar {{ position: absolute; top: 0; left: 0; right: 0; height: 0.08in; background: #1B365D; }}
  .header {{ border-bottom: 1.5px solid #CBD5E0; padding-bottom: 0.1in; margin-bottom: 0.22in; }}
  .pill {{ display: inline-block; background: #E6FFFA; color: #0D7377; border: 1px solid #0D7377; border-radius: 6px; padding: 2px 12px; font-size: 10.5pt; font-weight: 700; margin-bottom: 6px; }}
  .header h1 {{ font-size: 24pt; color: #1B365D; font-weight: 700; line-height: 1.15; }}
  .footer {{ position: absolute; bottom: 0.16in; left: 0.6in; right: 0.6in; display: flex; justify-content: space-between; font-size: 10pt; color: #4A5568; }}
  .footer .pg {{ font-weight: 700; color: #1B365D; }}
  .cover {{ padding: 0; }}
  .cover-navy {{ position: absolute; left: 0; top: 0; bottom: 0; width: 0.45in; background: #1B365D; }}
  .cover-teal {{ position: absolute; left: 0.45in; top: 0; bottom: 0; width: 0.12in; background: #0D7377; }}
  .cover-body {{ padding: 1.1in 1.0in 0.6in 1.1in; }}
  .cover-badge {{ display: inline-block; background: #E6FFFA; color: #0D7377; border: 1px solid #0D7377; border-radius: 6px; padding: 6px 16px; font-size: 12.5pt; font-weight: 700; margin-bottom: 24px; }}
  .cover-title {{ font-size: 33pt; color: #1B365D; font-weight: 700; line-height: 1.22; margin-bottom: 16px; }}
  .cover-sub {{ font-size: 18pt; color: #0D7377; margin-bottom: 34px; }}
  .ref-box {{ background: #F4F6F9; border: 1px solid #CBD5E0; border-radius: 8px; padding: 16px 20px; font-size: 13pt; line-height: 1.45; margin-bottom: 42px; }}
  .cover-meta {{ display: flex; justify-content: space-between; font-size: 12.5pt; color: #4A5568; font-weight: 600; }}
  .grid-2 {{ display: grid; grid-template-columns: 1fr 1fr; gap: 18px; }}
  .stack-2 {{ display: grid; grid-template-rows: 1fr 1fr; gap: 16px; }}
  .stack-3 {{ display: grid; grid-template-rows: 1fr 1fr 1fr; gap: 14px; }}
  .grid-asym-l {{ display: grid; grid-template-columns: 1.05fr 1.15fr; gap: 18px; align-items: start; }}
  .grid-asym-r {{ display: grid; grid-template-columns: 1.8fr 0.9fr; gap: 18px; align-items: start; }}
  .grid-asym-sem {{ display: grid; grid-template-columns: 2.15fr 0.85fr; gap: 16px; align-items: start; }}
  .steps-4 {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px; }}
  .step-tag {{ display: inline-block; background: #1B365D; color: #fff; font-weight: 700; font-size: 11pt; padding: 2px 10px; border-radius: 5px; margin-bottom: 10px; }}
  .card {{ border: 1px solid #CBD5E0; border-radius: 8px; padding: 14px 16px; }}
  .card h3 {{ font-size: 15.5pt; color: #1B365D; margin-bottom: 8px; }}
  .card p, .card li {{ font-size: 12.8pt; line-height: 1.4; }}
  .card ul {{ padding-left: 18px; }}
  .card li {{ margin-bottom: 7px; }}
  .gray {{ background: #F4F6F9; }}
  .white {{ background: #fff; }}
  .soft-green {{ background: #F0FFF4; }}
  .soft-red {{ background: #FFF5F5; }}
  .soft-amber {{ background: #FFFBEB; }}
  .soft-teal {{ background: #E6FFFA; }}
  .b-navy {{ border-color: #1B365D; border-width: 1.5px; }}
  .b-teal {{ border-color: #0D7377; border-width: 1.5px; }}
  .b-blue {{ border-color: #2B6CB0; border-width: 1.5px; }}
  .b-green {{ border-color: #1E7E34; border-width: 1.5px; }}
  .b-red {{ border-color: #C0392B; border-width: 1.5px; }}
  .b-amber {{ border-color: #B7791F; border-width: 1.5px; }}
  .c-teal {{ color: #0D7377 !important; }}
  .c-blue {{ color: #2B6CB0 !important; }}
  .c-green {{ color: #1E7E34 !important; }}
  .c-red {{ color: #C0392B !important; }}
  .c-amber {{ color: #B7791F !important; }}
  .c-muted {{ color: #4A5568 !important; }}
  .hero-row {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; }}
  .hero {{ background: #F4F6F9; border: 1.5px solid #1B365D; border-radius: 8px; padding: 10px 8px; text-align: center; }}
  .hv {{ font-size: 20pt; font-weight: 700; color: #1B365D; }}
  .hd {{ font-size: 10pt; color: #1A202C; margin-top: 4px; }}
  .chart-wrap img {{ width: 100%; height: auto; display: block; border-radius: 6px; }}
  table {{ width: 100%; border-collapse: collapse; font-size: 12pt; }}
  th {{ background: #1B365D; color: #fff; padding: 8px 10px; text-align: center; font-weight: 700; }}
  th:first-child {{ text-align: left; }}
  td {{ padding: 7px 10px; border-bottom: 1px solid #E2E8F0; text-align: center; }}
  td:first-child {{ text-align: left; font-weight: 700; }}
  tr:nth-child(even) td {{ background: #F4F6F9; }}
  table.compact {{ font-size: 9.8pt; }}
  table.compact th, table.compact td {{ padding: 4px 7px; }}
  .iscb-grid {{ display: grid; grid-template-columns: 1.1fr 0.2fr 1.1fr 0.2fr 1.15fr; align-items: center; gap: 10px; margin-top: 12px; }}
  .col-ivs, .col-meds, .col-out {{ display: flex; flex-direction: column; gap: 14px; }}
  .arrow-col {{ text-align: center; font-size: 24pt; color: #2B6CB0; line-height: 2.1; }}
  .node {{ background: #F4F6F9; border: 1.5px solid #1B365D; border-radius: 8px; padding: 11px 14px; }}
  .node strong {{ display: block; font-size: 14pt; color: #1B365D; }}
  .node span {{ font-size: 11pt; color: #1A202C; }}
  .node.med {{ background: #EDF2F7; border-color: #2B6CB0; text-align: center; padding: 22px 14px; }}
  .node.out {{ background: #E6FFFA; border-color: #0D7377; text-align: center; padding: 22px 14px; }}
  .node.out strong {{ color: #0D7377; font-size: 17pt; }}
  .node.mod {{ background: #FFFBEB; border-color: #B7791F; text-align: center; }}
  .node.mod strong {{ color: #B7791F; }}
  .note-bottom {{ margin-top: 18px; font-size: 11.5pt; color: #4A5568; font-weight: 600; }}
</style>
</head>
<body>
{''.join(slides)}
</body>
</html>"""

    HTML_PATH.write_text(doc, encoding="utf-8")
    subprocess.run(
        [
            str(EDGE),
            "--headless",
            "--disable-gpu",
            "--no-sandbox",
            f"--print-to-pdf={OUT_PDF}",
            "--no-pdf-header-footer",
            HTML_PATH.resolve().as_uri(),
        ],
        check=True,
    )
    print(f"Exported {OUT_PDF}")


if __name__ == "__main__":
    main()
