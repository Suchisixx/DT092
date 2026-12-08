"""Synchronize DT092 documentation and reports into Obsidian vault cleanly.

Target vault folder: D:\\Obsidian\\vault\\Technology\\DT092 Phishing Culture
Preserves existing midterm notes in '04. Lưu trữ Giai đoạn Giữa kỳ/'.
"""

from __future__ import annotations

import shutil
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
VAULT_DIR = Path(r"D:\BaoMat\DoAnHocPhan\Technology\DT092 Phishing Culture")


def read_repo_text(rel_path: str) -> str:
    return (REPO_ROOT / rel_path).read_text(encoding="utf-8")


def write_note(rel_path: str, content: str) -> None:
    target = VAULT_DIR / rel_path
    target.parent.mkdir(parents=True, exist_ok=True)
    text = content.strip() + "\n"
    if "04. Lưu trữ" not in rel_path and text.startswith("---\n") and "cssclasses:" not in text[:300]:
        text = text.replace("---\n", "---\ncssclasses: [dt092-wide]\n", 1)
    target.write_text(text, encoding="utf-8")


def main() -> None:
    VAULT_DIR.mkdir(parents=True, exist_ok=True)

    # Clean up old '&'-named folders/files from previous sync so no duplicates remain
    for old_name in (
        "00. Tổng quan & Bản đồ DT092.md",
        "01. Giới thiệu & Khảo sát",
        "02. Khoảng trống & Hạn chế",
        "03. Bài làm cuối kỳ/03.2 Dữ liệu sạch & Quy trình xử lý (NL-EU-IN).md",
        "03. Bài làm cuối kỳ/03.4 Phương pháp thực hiện & Kỹ thuật CFA-SEM.md",
        "01. Giới thiệu và Khảo sát/01.1 Khảo sát 7+2 bài báo liên quan.md",
        "02. Khoảng trống và Hạn chế/02.1 Khoảng trống nghiên cứu và tập dữ liệu.md",
        "03. Bài làm cuối kỳ/03.3 Kiến trúc mô hình Hybrid ISCB-XAI.md",
    ):
        old_p = VAULT_DIR / old_name
        if old_p.exists():
            if old_p.is_dir():
                shutil.rmtree(old_p)
            else:
                old_p.unlink()

    f_intro = "01. Giới thiệu và Khảo sát"
    f_gaps = "02. Khoảng trống và Hạn chế"
    f_final = "03. Bài làm cuối kỳ"
    f_archive = "04. Lưu trữ Giai đoạn Giữa kỳ"

    for d in (f_intro, f_gaps, f_final, f_archive):
        (VAULT_DIR / d).mkdir(parents=True, exist_ok=True)

    # 1. Preserve any other loose files in VAULT_DIR root into 04. Lưu trữ Giai đoạn Giữa kỳ
    keep_names = {"00. Tổng quan và Bản đồ DT092.md", f_intro, f_gaps, f_final, f_archive}
    moved_old = []
    for item in list(VAULT_DIR.iterdir()):
        if item.name in keep_names:
            continue
        dest = VAULT_DIR / f_archive / item.name
        if dest.exists():
            if dest.is_dir():
                shutil.rmtree(dest)
            else:
                dest.unlink()
        shutil.move(str(item), str(dest))
        moved_old.append(item.name)

    # 2. Archive midterm reports and paper comparison notes
    write_note(
        f"{f_archive}/results_summary_midterm.md",
        "---\ntags: [DT092, midterm, synthetic-replication]\n---\n\n" + read_repo_text("reports/results_summary.md"),
    )
    pc_src = REPO_ROOT / "docs" / "04_midterm_archive" / "paper_comparison_notes"
    if pc_src.exists():
        pc_dst = VAULT_DIR / f_archive / "paper_comparison_notes"
        pc_dst.mkdir(parents=True, exist_ok=True)
        for f in pc_src.glob("*.md"):
            shutil.copy2(str(f), str(pc_dst / f.name))

    # 3. 01. Giới thiệu và Khảo sát
    lit_text = read_repo_text("docs/01_literature_review/LITERATURE_SURVEY_AND_GAPS.md")
    write_note(
        f"{f_intro}/01.1 Khảo sát 5 bài báo trọng tâm.md",
        "---\ntags: [DT092, literature-review, phishing]\n---\n\n"
        "> [!info] Nguồn đồng bộ\n"
        "> Đồng bộ từ `docs/01_literature_review/LITERATURE_SURVEY_AND_GAPS.md`\n\n"
        + lit_text,
    )

    ds_text = read_repo_text("docs/02_datasets_and_provenance/DATASET_SURVEY_AND_SELECTION.md")
    write_note(
        f"{f_intro}/01.2 Bảng khảo sát các bộ dữ liệu.md",
        "---\ntags: [DT092, dataset-survey, empirical-data]\n---\n\n"
        "> [!info] Nguồn đồng bộ\n"
        "> Đồng bộ từ `docs/02_datasets_and_provenance/DATASET_SURVEY_AND_SELECTION.md`\n\n"
        + ds_text,
    )

    inh_text = read_repo_text("docs/01_literature_review/PAPER_INHERITANCE_GUIDE.md")
    write_note(
        f"{f_intro}/01.3 Lựa chọn và Kế thừa mô hình.md",
        "---\ntags: [DT092, model-inheritance, baseline-design]\n---\n\n"
        "> [!info] Nguồn đồng bộ\n"
        "> Đồng bộ từ `docs/01_literature_review/PAPER_INHERITANCE_GUIDE.md`\n\n"
        + inh_text,
    )

    # 4. 02. Khoảng trống và Hạn chế
    write_note(
        f"{f_gaps}/02.1 Khoảng trống trong các nghiên cứu trước.md",
        """---
tags: [DT092, research-gaps]
---

# Khoảng Trống Trong Các Nghiên Cứu Trước

> [!abstract] Tóm tắt nhanh
> Dựa trên tổng hợp từ [[01.1 Khảo sát 5 bài báo trọng tâm]].

## 1. Thiên lệch về hành vi click thay vì chủ động báo cáo
Phần lớn nghiên cứu (Jalali và cộng sự, 2020; Gan và cộng sự, 2024; Spicer và Nurse, 2026) tập trung lý giải vì sao nhân viên bấm nhầm link lừa đảo, trong khi hành vi **chủ động báo cáo** (Petrič và Just, 2025; Burda và cộng sự, 2026) còn ít được kiểm chứng đồng thời trên nhiều nguồn dữ liệu mở độc lập.

## 2. Thiếu cầu nối giữa SEM tuyến tính và Học máy giải thích được (XAI)
Các mô hình SEM truyền thống không bắt được quan hệ phi tuyến, ít đánh giá khả năng tổng quát hóa ngoài mẫu (Out-of-Sample CV) với quy trình chống rò rỉ dữ liệu, và chưa cung cấp giải thích cục bộ cho từng ngưỡng tác động.
""",
    )

    lim_text = read_repo_text("docs/03_methodology_and_models/limitations.md")
    write_note(
        f"{f_gaps}/02.2 Hạn chế mô hình và phương pháp gốc.md",
        "---\ntags: [DT092, limitations, methodology-gaps]\n---\n\n"
        "# Hạn Chế Mô Hình và Phương Pháp Của Bài Báo Gốc (Petrič và Just, 2025)\n\n"
        "## 1. Các hạn chế cốt lõi từ bài báo gốc\n"
        "1. **Giả định tuyến tính cứng nhắc của SEM:** Mô hình chỉ ước lượng quan hệ tuyến tính tham số, không bắt được đường cong phi tuyến (như hiệu ứng Boomerang chữ U ngược của `COMM`) và các tương tác bậc cao ngoài cặp `COMM x TOOL`.\n"
        "2. **Đánh giá nội mẫu (In-Sample) thiếu kiểm chứng Out-of-Sample:** Bài báo gốc chỉ báo cáo độ phù hợp nội mẫu (`CFI`, `RMSEA`, `R²` nội mẫu) trên một tập dữ liệu cắt ngang, chưa kiểm chứng chéo ngoài mẫu (5-Fold CV) qua nhiều hạt giống (multi-seed) và chưa có quy trình chuẩn hóa fold-safe chống rò rỉ dữ liệu.\n"
        "3. **Thiếu giải thích cục bộ (Local XAI):** Hệ số `β` toàn cục trong SEM chưa chỉ ra được ngưỡng quá tải cảnh báo hay mức đóng góp riêng của từng yếu tố trên từng nhóm nhân viên/khu vực như SHAP.\n"
        "4. **Hạn chế thiết kế khảo sát gốc:** Dữ liệu tự báo cáo cắt ngang tại một thời điểm, mẫu thiên lệch người lao động thâm niên cao và chất lượng giao tiếp (`COMM`) chưa tách bạch chiều quá tải thông tin.\n\n"
        "## 2. Đóng góp từ 4 bài báo tham khảo để nâng cấp thành mô hình chính\n\n"
        "| Bài báo tham khảo | Góc nhìn kế thừa để nâng cấp mô hình chính | Vai trò trong thực nghiệm |\n"
        "| :--- | :--- | :--- |\n"
        "| **Burda và cộng sự (2026)** | Làm rõ vai trò giảm ma sát thao tác của công cụ báo cáo (`TOOL`) khi kết hợp giao tiếp (`COMM`) | Củng cố thiết kế biến tương tác `COMM x TOOL` và đường cong bù đắp công cụ trong tầng phi tuyến |\n"
        "| **Jalali và cộng sự (2020)** | Cơ chế khoảng cách ý định – hành vi và tác động của tải nhận thức lên thái độ (`ATT`) | Lý giải vì sao cần kết hợp `ATT` với `RESP` và `TOOL`, đồng thời làm **Baseline 3 (TPB cốt lõi)** |\n"
        "| **Gan, Lee và Liew (2024)** | Phân tách xử lý cảm tính (Heuristic) và hệ thống (Systematic) qua `AWARE` và `KNOW` | Làm **Baseline 2 (Cyber-RAT và HSM)** để chứng minh giá trị gia tăng của văn hóa tổ chức |\n"
        "| **Spicer và Nurse (2026)** | Chỉ ra sự phân mảnh thang đo và thiếu chuẩn hóa giữa các nghiên cứu trước | Cơ sở thiết kế quy trình làm sạch, quy đổi Likert đồng nhất và kiểm định trên 3 nguồn thực tế (`NL`, `EU`, `IN`) |\n\n"
        "---\n\n"
        "## 3. Chi tiết giới hạn kỹ thuật từ giai đoạn tái lập trước\n\n"
        + lim_text,
    )

    # 5. 03. Bài làm cuối kỳ
    write_note(
        f"{f_final}/03.1 Mục tiêu nghiên cứu.md",
        """---
tags: [DT092, research-objectives]
---

# Mục Tiêu Nghiên Cứu Bài Cuối Kỳ

Xuất phát từ [[02.1 Khoảng trống trong các nghiên cứu trước]] và [[02.2 Hạn chế mô hình và phương pháp gốc]], bài cuối kỳ xác định 3 mục tiêu cốt lõi:

1. **Xây dựng bộ dữ liệu thực tế sạch, chống rò rỉ (842 mẫu thô lọc còn 761 mẫu sạch):** Hợp nhất 3 nguồn mở quốc tế (`NL` Zenodo `15579213`, `EU` Mendeley `59tp8sdgr8`, `IN` Mendeley `d85b23hvpw`), chuẩn hóa thang đo đồng nhất và chuẩn hóa fold-safe.
2. **Đi từ hạn chế đến kiến trúc lai ([[03.3a Từ Hạn chế đến Giải pháp]] -> [[03.3b Từ Giải pháp đến Thiết kế Kiến trúc Mô hình]]):** Kế thừa biến tiềm ẩn từ Petrič và Just (2025), tinh chỉnh SEM (Modification Indices) và kết hợp Spline-GAM, GBDT Stacking cùng SHAP.
3. **Chứng minh vượt trội và ổn định:** So sánh trực tiếp với bài báo gốc và **3 mô hình lý thuyết từ các bài báo khảo sát** trên cùng dữ liệu sạch qua **5-Fold CV và 5 Seeds**.
""",
    )

    sq_text = read_repo_text("docs/02_datasets_and_provenance/Survey_Question.md")
    dd_text = read_repo_text("docs/02_datasets_and_provenance/DATASET_DECLARATION.md")
    write_note(
        f"{f_final}/03.2 Dữ liệu sạch và Quy trình xử lý (NL-EU-IN).md",
        "---\ntags: [DT092, clean-data, survey-items]\n---\n\n"
        "# Dữ Liệu Thực Tế Sạch và Quy Trình Xử Lý\n\n"
        "> [!success] Tập dữ liệu chuẩn hóa\n"
        "> File: `data/real_clean_NL_zenodo15579213_EU_mendeley59tp8sdgr8_IN_mendeleyd85b23hvpw.csv` (N = 761: `NL=131`, `EU=254`, `IN=376`).\n\n"
        + ds_text
        + "\n\n---\n\n"
        + sq_text
        + "\n\n---\n\n"
        + dd_text,
    )

    lim_sol_text = read_repo_text("docs/03_methodology_and_models/LIMITATIONS_TO_SOLUTIONS.md")
    write_note(
        f"{f_final}/03.3a Từ Hạn chế đến Giải pháp.md",
        "---\ntags: [DT092, limitations-to-solutions, research-design]\n---\n\n" + lim_sol_text,
    )

    arch_text = read_repo_text("docs/03_methodology_and_models/RESEARCH_MODEL_ARCHITECTURE.md")
    write_note(
        f"{f_final}/03.3b Từ Giải pháp đến Thiết kế Kiến trúc Mô hình.md",
        "---\ntags: [DT092, hybrid-architecture, xai]\n---\n\n" + arch_text,
    )

    meth_text = read_repo_text("docs/03_methodology_and_models/methodology_and_assumptions.md")
    write_note(
        f"{f_final}/03.4 Phương pháp thực hiện và Kỹ thuật CFA-SEM.md",
        "---\ntags: [DT092, methodology, cfa-sem]\n---\n\n" + meth_text,
    )

    final_vi = read_repo_text("reports/Final_Project_DT092_Complete_VI.md")
    write_note(
        f"{f_final}/03.5 Báo cáo thực nghiệm hiện có (Hybrid VI).md",
        "---\ntags: [DT092, final-report, hybrid-results]\n---\n\n"
        "> [!note] Trạng thái\n"
        "> Bản báo cáo cuối kỳ hoàn chỉnh 12 mục (đã tích hợp đối chiếu 3 mô hình từ 5 bài báo trọng tâm qua 5 seeds và biểu đồ dữ liệu sạch).\n\n"
        + final_vi,
    )

    # 6. 00. Tổng quan và Bản đồ DT092.md (MOC)
    write_note(
        "00. Tổng quan và Bản đồ DT092.md",
        """---
tags: [DT092, MOC, phishing-reporting, cybersecurity-culture]
---

# DT092: Văn Hóa An Toàn Thông Tin và Báo Cáo Phishing

> [!abstract] Bản đồ điều hướng (Map of Content)
> Toàn bộ tài liệu đã được đồng bộ từ repository `d:\\Download\\DT092_Phishing_Culture` và sắp xếp theo đúng cấu trúc **Bài cuối kỳ**.

## 1. Giới thiệu và Khảo sát
- [[01.1 Khảo sát 5 bài báo trọng tâm]] — Bảng thống kê tóm tắt 5 bài báo trọng tâm (1 bài gốc và 4 bài tham khảo chính) kèm danh sách tham khảo thêm.
- [[01.2 Bảng khảo sát các bộ dữ liệu]] — So sánh toàn bộ các bộ dữ liệu mở đã tham khảo và lý do chọn `NL, EU, IN`.
- [[01.3 Lựa chọn và Kế thừa mô hình]] — Giải thích chọn Petrič và Just (2025) làm khung xương và kế thừa từ 4 bài báo còn lại.

## 2. Khoảng trống và Hạn chế
- [[02.1 Khoảng trống trong các nghiên cứu trước]] — Thiên lệch click với reporting, thiếu kiểm chứng đa nguồn và chống rò rỉ dữ liệu.
- [[02.2 Hạn chế mô hình và phương pháp gốc]] — Giới hạn tuyến tính của SEM, thiếu đánh giá Out-of-Sample và XAI.

## 3. Bài làm cuối kỳ (Đề xuất và Thực nghiệm)
- [[03.1 Mục tiêu nghiên cứu]] — 3 mục tiêu gắn trực tiếp với khoảng trống và hạn chế.
- [[03.2 Dữ liệu sạch và Quy trình xử lý (NL-EU-IN)]] — Quy trình làm sạch 842 lọc còn 761, chống rò rỉ và kiểm định Harman 27,17%.
- [[03.3a Từ Hạn chế đến Giải pháp]] — Mạch logic từ 4 nút thắt thực tế (đa quốc gia, tuyến tính, nội mẫu, thiếu XAI) sang 4 giải pháp tương ứng.
- [[03.3b Từ Giải pháp đến Thiết kế Kiến trúc Mô hình]] — Lắp ghép thành kiến trúc lai 2 tầng (Finetuned SEM, Meta Stack 5 mô hình, SHAP) và đối chứng 5 seeds.
- [[03.4 Phương pháp thực hiện và Kỹ thuật CFA-SEM]] — Chi tiết kỹ thuật CFA, Measurement Invariance, MLW với WLSMV, HC3.
- [[03.5 Báo cáo thực nghiệm hiện có (Hybrid VI)]] — Kết quả thực nghiệm trên dữ liệu thực tế sạch (`OOS R² = 0.6602`).

## 4. Lưu trữ Giai đoạn Giữa kỳ
- Thư mục `04. Lưu trữ Giai đoạn Giữa kỳ/` chứa toàn bộ ghi chú giai đoạn 1 đến 6 cũ, [[results_summary_midterm]] và đối chiếu giữa kỳ.
""",
    )

    print(f"Synced DT092 docs to Obsidian: {VAULT_DIR}")
    print(f"Archived {len(moved_old)} existing root items into '{f_archive}'.")


if __name__ == "__main__":
    main()
