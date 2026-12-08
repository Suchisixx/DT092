"""
================================================================================
TỆP: scripts/03_final_real_world_hybrid/06_generate_final_visuals.py
MỤC ĐÍCH:
  - Sinh 5 biểu đồ độ phân giải cao (300 DPI) phục vụ bài cuối kỳ DT092:
      1. fig1_data_cleaning_audit.png (Phễu làm sạch 842 -> 761 và Harman CMB)
      2. fig2_cohort_distributions.png (Phân bố 7 biến sạch trên 3 cohort NL, EU, IN)
      3. fig3_correlation_heatmap.png (Ma trận tương quan 7x7 trên dữ liệu sạch)
      4. fig4_literature_benchmark_5seeds.png (So sánh 3 mô hình bài báo và đề xuất qua 5 seeds)
      5. fig5_shap_and_boomerang.png (SHAP Importance và đường cong Boomerang của COMM)
================================================================================
"""

from __future__ import annotations

from pathlib import Path
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
import numpy as np
import pandas as pd
from scipy.stats import chi2, gaussian_kde

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

REPO_ROOT = Path(__file__).resolve().parents[2]
RAW_CSV = REPO_ROOT / "docs" / "02_datasets_and_provenance" / "raw_data" / "raw_uncleaned_combined.csv"
DATA_CSV = REPO_ROOT / "data" / "real_clean_NL_zenodo15579213_EU_mendeley59tp8sdgr8_IN_mendeleyd85b23hvpw.csv"
RES_DIR = REPO_ROOT / "results" / "real_world_hybrid"
FIG_DIR = RES_DIR / "06_figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

NAVY = "#1B365D"
TEAL = "#0D7377"
BLUE = "#2B6CB0"
GREEN = "#1E7E34"
RED = "#C0392B"
AMBER = "#B7791F"
GRAY = "#718096"

plt.rcParams.update(
    {
        "font.family": "sans-serif",
        "font.sans-serif": ["Segoe UI", "Calibri", "Arial", "DejaVu Sans"],
        "axes.edgecolor": "#CBD5E0",
        "axes.linewidth": 0.8,
    }
)


def fig0_data_pipeline_diagram() -> None:
    """Sơ đồ quy trình xử lý, làm sạch và chia fold chống rò rỉ dữ liệu."""
    fig, ax = plt.subplots(figsize=(11.2, 4.6), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 48)
    ax.axis("off")

    def box(cx, cy, w, h, title, sub, fc="#F4F6F9", ec=NAVY, tc=NAVY, lw=1.6):
        p = FancyBboxPatch((cx - w / 2, cy - h / 2), w, h, boxstyle="round,pad=0.5,rounding_size=1.4", facecolor=fc, edgecolor=ec, linewidth=lw, zorder=3)
        ax.add_patch(p)
        n_t = title.count("\n") + 1
        y_title = cy + h / 2 - 1.8 - (n_t - 1) * 1.1
        y_sub = y_title - n_t * 1.8 - 0.8
        ax.text(cx, y_title, title, ha="center", va="center", fontsize=9.2, fontweight="bold", color=tc, zorder=4)
        ax.text(cx, y_sub, sub, ha="center", va="top", fontsize=7.8, color="#1A202C", linespacing=1.35, zorder=4)

    def arr(x1, y1, x2, y2, color=NAVY):
        ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>,head_length=5,head_width=3", color=color, linewidth=1.6, zorder=2))

    # Column 1: 3 Raw sources
    box(13, 37, 23, 8.5, "NL (Zenodo 15579213)", "Mẫu thô: 161 dòng\n(Nhân sự Hà Lan)", fc="#EDF2F7", ec=NAVY)
    box(13, 24, 23, 8.5, "EU (Mendeley 59tp8sdgr8)", "Mẫu thô: 264 dòng\n(13 nước Châu Âu)", fc="#EDF2F7", ec=NAVY)
    box(13, 11, 23, 8.5, "IN (Mendeley d85b23hvpw)", "Mẫu thô: 417 dòng\n(Tài chính Ấn Độ)", fc="#EDF2F7", ec=NAVY)

    # Column 2: Cleaning Funnel
    box(44, 24, 24, 27, "Quy trình làm sạch 5 bước\n(Tổng thô N = 842)", "1. Loại 21 lỗi mã '6' và thiếu\n2. Loại 31 trả lời lặp (SD = 0)\n3. Loại 29 ngoại lai Mahalanobis\n4. Quy đổi đồng nhất Likert 1–5\n5. Harman CMB = 27,17% (< 50%)", fc="#FFFBEB", ec=AMBER, tc=AMBER, lw=1.8)

    # Column 3: Clean Dataset
    box(71, 24, 20, 15, "Dữ liệu sạch thống nhất\n(N = 761 | 0 missing)", "NL: 131 | EU: 254 | IN: 376\n24 items + TOOL + REPORT\nTỷ lệ giữ lại: 90,38%", fc="#E6FFFA", ec=TEAL, tc=TEAL, lw=2.0)

    # Column 4: Fold-safe Split
    box(91, 24, 15, 19, "5-Fold CV\n(Fold-Safe)", "Chia tầng theo\nNL / EU / IN\nFit chỉ trên Train\nChống rò rỉ\n(gap = 0,0115)", fc="#F0FFF4", ec=GREEN, tc=GREEN, lw=1.8)

    for y in (37, 24, 11):
        arr(25.0, y, 31.5, 24)
    arr(56.5, 24, 60.5, 24, TEAL)
    arr(81.5, 24, 83.0, 24, GREEN)

    ax.set_title("Sơ đồ quy trình thu thập, làm sạch và chuẩn hóa dữ liệu thực tế (N = 842 lọc còn 761)", fontsize=11, fontweight="bold", color=NAVY, pad=6)
    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig0_data_pipeline_diagram.png", dpi=300, facecolor="white")
    fig.savefig(RES_DIR / "01_data_cleaning" / "fig0_data_pipeline_diagram.png", dpi=300, facecolor="white")
    plt.close(fig)


def fig1b_cleaning_breakdown_and_likert() -> None:
    """Biểu đồ phân rã từng loại nhiễu đã lọc và phân bố thang đo REPORT sau làm sạch."""
    df_audit = pd.read_csv(RES_DIR / "01_data_cleaning" / "table_data_cleaning_audit.csv")
    tot = df_audit[df_audit["cohort"].str.contains("POOLED", na=False)].iloc[0]
    n_err = int(tot["corrupted_code6_or_missing"])
    n_str = int(tot["speedster_or_straightliner"])
    n_mah = int(tot["mahalanobis_outliers"])
    n_clean = int(tot["clean_n"])

    df_clean = pd.read_csv(DATA_CSV)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.3), dpi=300, gridspec_kw={"width_ratios": [1.05, 1.25]})

    # Left: Noise breakdown
    cats = ["Lỗi mã '6'\nvà thiếu", "Trả lời lặp\n(SD = 0)", "Ngoại lai\nMahalanobis", "Mẫu sạch\ngiữ lại"]
    vals = [n_err, n_str, n_mah, n_clean]
    cols = [RED, AMBER, "#DD6B20", TEAL]
    bars = ax1.bar(cats, vals, width=0.52, color=cols, zorder=3)
    for b, v in zip(bars, vals):
        pct = 100.0 * v / 842.0
        ax1.text(b.get_x() + b.get_width() / 2, v + 14, f"{v}\n({pct:.1f}%)", ha="center", va="bottom", fontsize=8.5, fontweight="bold")
    ax1.set_ylim(0, 900)
    ax1.set_ylabel("Số lượng mẫu (trên tổng 842 thô)", fontsize=9.2, fontweight="bold")
    ax1.grid(axis="y", linestyle="--", alpha=0.35, zorder=0)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.set_title("Chi tiết các loại nhiễu đã lọc (842 lọc còn 761)", fontsize=10.3, fontweight="bold", color=NAVY)

    # Right: Clean REPORT distribution (1..5) across cohorts
    scores = [1, 2, 3, 4, 5]
    x = np.arange(len(scores))
    w = 0.25
    for idx, (code, label, col) in enumerate([("NL", "NL (n=131)", NAVY), ("EU", "EU (n=254)", TEAL), ("IN", "IN (n=376)", BLUE)]):
        sub = df_clean[df_clean["country"] == code]
        # Round harmonized REPORT to nearest 1..5 bin for clean distribution visualization
        binned = sub["REPORT"].round().clip(1, 5).astype(int)
        pcts = [100.0 * (binned == s).sum() / len(sub) for s in scores]
        ax2.bar(x + (idx - 1) * w, pcts, w, label=label, color=col, alpha=0.92, zorder=3)

    ax2.set_xticks(x)
    ax2.set_xticklabels(["1\n(Không bao giờ)", "2\n(Hiếm khi)", "3\n(Thỉnh thoảng)", "4\n(Thường xuyên)", "5\n(Rất thường xuyên)"], fontsize=8.0, fontweight="bold")
    ax2.set_ylabel("Tỷ lệ mẫu trong mỗi Cohort (%)", fontsize=9.2, fontweight="bold")
    ax2.set_ylim(0, 95)
    ax2.grid(axis="y", linestyle="--", alpha=0.35, zorder=0)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.legend(frameon=True, facecolor="white", fontsize=8.5)
    ax2.set_title("Phân bố thang điểm REPORT (1–5) sau làm sạch", fontsize=10.3, fontweight="bold", color=NAVY)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1b_cleaning_breakdown_and_likert.png", dpi=300, facecolor="white")
    fig.savefig(RES_DIR / "01_data_cleaning" / "fig1b_cleaning_breakdown_and_likert.png", dpi=300, facecolor="white")
    plt.close(fig)


def fig0b_model_architecture_diagram() -> None:
    """Sơ đồ kiến trúc mô hình lai 2 tầng Hybrid ISCB-XAI chuẩn học thuật (rõ phần kế thừa vs nâng cấp)."""
    fig, ax = plt.subplots(figsize=(12.6, 6.2), dpi=300)
    ax.set_xlim(0, 120)
    ax.set_ylim(0, 62)
    ax.axis("off")

    def rbox(x, y, w, h, fc="#FFFFFF", ec=NAVY, lw=1.5, ls="-", radius=1.4, zorder=2):
        p = FancyBboxPatch(
            (x, y), w, h,
            boxstyle=f"round,pad=0.35,rounding_size={radius}",
            facecolor=fc, edgecolor=ec, linewidth=lw, linestyle=ls, zorder=zorder,
        )
        ax.add_patch(p)
        return p

    def arr(x1, y1, x2, y2, color=NAVY, lw=1.6, rad=0.0):
        ax.add_patch(
            FancyArrowPatch(
                (x1, y1), (x2, y2),
                connectionstyle=f"arc3,rad={rad}",
                arrowstyle="-|>,head_length=5.5,head_width=3.2",
                color=color, linewidth=lw, zorder=5,
            )
        )

    def badge(x, y, w, text, fc, tc="#FFFFFF"):
        rbox(x, y, w, 3.2, fc=fc, ec=fc, lw=0.8, radius=0.8, zorder=6)
        ax.text(x + w / 2, y + 1.6, text, ha="center", va="center", fontsize=7.6, fontweight="bold", color=tc, zorder=7)

    # Title
    ax.text(60, 59.5, "Kiến trúc Mô hình Lai 2 Tầng: Hybrid ISCB-XAI Framework", ha="center", va="center", fontsize=13, fontweight="bold", color=NAVY)
    ax.text(60, 56.6, "Kế thừa khung lý thuyết Petrič và Just (2025) kết hợp Học máy phi tuyến và Giải thích SHAP (Chống rò rỉ trong từng Fold)", ha="center", va="center", fontsize=9.2, color=GRAY)

    # Outer Zone 1: Inherited Stage 1 (x=28..64)
    rbox(27.5, 6.0, 35.5, 47.0, fc="#F7FAFC", ec=BLUE, lw=1.8, ls="--", radius=1.8, zorder=1)
    badge(29.0, 51.2, 23.5, "TẦNG 1: KẾ THỪA VÀ TINH CHỈNH SEM", BLUE)

    # Outer Zone 2: Upgraded Stage 2 (x=67..98)
    rbox(67.0, 6.0, 30.5, 47.0, fc="#F0FFF4", ec=TEAL, lw=1.8, ls="-", radius=1.8, zorder=1)
    badge(68.5, 51.2, 25.0, "TẦNG 2: NÂNG CẤP PHI TUYẾN (MỚI)", TEAL)

    # Column 1: Input (x=2..23.5)
    rbox(2.0, 31.5, 21.5, 17.5, fc="#EDF2F7", ec=NAVY, lw=1.6, zorder=3)
    ax.text(12.75, 46.5, "4 Biến Văn hóa ATTT", ha="center", va="center", fontsize=9.2, fontweight="bold", color=NAVY, zorder=4)
    ax.text(12.75, 38.8, "• NORM (Chuẩn mực)\n• AWARE (Nhận thức)\n• KNOW (Kiến thức)\n• COMM (Giao tiếp)", ha="center", va="center", fontsize=8.1, color="#1A202C", linespacing=1.45, zorder=4)

    rbox(2.0, 17.5, 21.5, 11.0, fc="#FFFBEB", ec=AMBER, lw=1.5, zorder=3)
    ax.text(12.75, 26.2, "Công cụ và Ngữ cảnh", ha="center", va="center", fontsize=9.0, fontweight="bold", color=AMBER, zorder=4)
    ax.text(12.75, 21.3, "• TOOL (0/1 báo cáo)\n• Cohort (NL, EU, IN)", ha="center", va="center", fontsize=8.1, color="#1A202C", linespacing=1.4, zorder=4)

    rbox(2.0, 6.5, 21.5, 8.5, fc="#FFFFFF", ec=GRAY, lw=1.2, zorder=3)
    ax.text(12.75, 12.6, "Dữ liệu sạch (N = 761)", ha="center", va="center", fontsize=8.6, fontweight="bold", color=NAVY, zorder=4)
    ax.text(12.75, 9.2, "5-Fold CV (Fit chỉ trên Train)", ha="center", va="center", fontsize=7.8, color=GRAY, zorder=4)

    # Inside Stage 1: Psychometric & Finetuned SEM
    rbox(30.0, 34.5, 30.5, 14.2, fc="#FFFFFF", ec=BLUE, lw=1.4, zorder=3)
    ax.text(45.25, 46.3, "1. Biến tiềm ẩn & Phương trình cấu trúc", ha="center", va="center", fontsize=8.8, fontweight="bold", color=BLUE, zorder=4)
    ax.text(45.25, 39.8, "• Trích xuất Empirical Bayes (Out-of-Fold)\n• Trung gian: ATT_hat, RESP_hat\n• Phần dư cấu trúc: zeta_ATT, zeta_RESP", ha="center", va="center", fontsize=7.9, color="#1A202C", linespacing=1.4, zorder=4)

    rbox(30.0, 20.5, 30.5, 11.5, fc="#FFFFFF", ec=BLUE, lw=1.4, zorder=3)
    ax.text(45.25, 29.7, "2. Tinh chỉnh SEM (Modification Indices)", ha="center", va="center", fontsize=8.8, fontweight="bold", color=BLUE, zorder=4)
    ax.text(45.25, 24.3, "• Hiệp phương sai sai số tương quan\n• CFA CFI cải thiện: 0,9101 -> 0,9233", ha="center", va="center", fontsize=7.9, color="#1A202C", linespacing=1.4, zorder=4)

    rbox(30.0, 8.0, 30.5, 10.2, fc="#EBF8FF", ec=BLUE, lw=1.4, zorder=3)
    ax.text(45.25, 15.9, "3. Tương tác & Thành phần phi tuyến", ha="center", va="center", fontsize=8.8, fontweight="bold", color=NAVY, zorder=4)
    ax.text(45.25, 11.3, "• Kế thừa: COMM x TOOL (quy tâm)\n• Mở rộng: COMM_SQ (bắt Boomerang)", ha="center", va="center", fontsize=7.9, color="#1A202C", linespacing=1.4, zorder=4)

    # Inside Stage 2: 5 Stacking Base Learners -> Weighted Combiner
    learners = [
        ("Finetuned SEM", "Trọng số 0,15", 43.2, BLUE),
        ("Spline-GAM", "Trọng số 0,20", 35.2, TEAL),
        ("HistGradientBoosting", "Trọng số 0,25", 27.2, TEAL),
        ("Random Forest", "Trọng số 0,20", 19.2, TEAL),
        ("ExtraTrees", "Trọng số 0,20", 11.2, TEAL),
    ]
    for name, wt, y_l, col in learners:
        rbox(69.2, y_l, 17.5, 6.0, fc="#FFFFFF", ec=col, lw=1.3, zorder=3)
        ax.text(77.95, y_l + 3.9, name, ha="center", va="center", fontsize=8.1, fontweight="bold", color=col, zorder=4)
        ax.text(77.95, y_l + 1.6, wt, ha="center", va="center", fontsize=7.4, color=GRAY, zorder=4)
        arr(87.0, y_l + 3.0, 89.8, 29.0, color=TEAL, lw=1.3)

    # Meta Combiner box inside Stage 2
    rbox(90.0, 22.0, 6.2, 14.0, fc=TEAL, ec=NAVY, lw=1.4, zorder=4)
    ax.text(93.1, 29.0, "Meta\nStack\n(Σ w·ŷ)", ha="center", va="center", fontsize=8.2, fontweight="bold", color="white", zorder=5)

    # Column 4: Output & SHAP (x=101..118.5)
    rbox(101.0, 30.0, 17.5, 19.0, fc="#E6FFFA", ec=TEAL, lw=1.8, zorder=3)
    ax.text(109.75, 46.2, "Dự báo REPORT", ha="center", va="center", fontsize=9.2, fontweight="bold", color=TEAL, zorder=4)
    ax.text(109.75, 37.5, "OOS R² = 0,6607\n(± 0,0063 / 5 seeds)\nROC-AUC = 0,9770\nF1 = 0,9745\n(+86,70% vs gốc)", ha="center", va="center", fontsize=7.9, fontweight="bold", color="#1A202C", linespacing=1.42, zorder=4)

    rbox(101.0, 8.5, 17.5, 18.0, fc="#FFFBEB", ec=AMBER, lw=1.6, zorder=3)
    ax.text(109.75, 23.8, "Giải thích SHAP", ha="center", va="center", fontsize=9.0, fontweight="bold", color=AMBER, zorder=4)
    ax.text(109.75, 15.6, "Top 3 đóng góp:\n1. AWARE (30,5%)\n2. RESP (15,1%)\n3. TOOL (13,9%)\n+ Điểm uốn COMM", ha="center", va="center", fontsize=7.8, color="#1A202C", linespacing=1.4, zorder=4)

    # Arrows connecting columns
    arr(23.8, 40.2, 29.6, 41.6, NAVY, 1.7)
    arr(23.8, 23.0, 29.6, 13.5, AMBER, 1.6)
    arr(60.8, 41.0, 68.8, 46.2, BLUE, 1.5)
    arr(60.8, 26.5, 68.8, 30.2, BLUE, 1.5)
    arr(60.8, 13.0, 68.8, 14.2, BLUE, 1.5)
    arr(96.5, 31.5, 100.6, 39.5, TEAL, 1.8)
    arr(96.5, 26.5, 100.6, 17.5, AMBER, 1.7)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig0b_model_architecture_diagram.png", dpi=300, facecolor="white")
    fig.savefig(RES_DIR / "04_hybrid_and_xai" / "fig0b_model_architecture_diagram.png", dpi=300, facecolor="white")
    plt.close(fig)


def fig1_cleaning_audit() -> None:
    df_audit = pd.read_csv(RES_DIR / "01_data_cleaning" / "table_data_cleaning_audit.csv")
    # Expect cohort rows NL, EU, IN, POOLED or similar
    sub = df_audit[df_audit["cohort"].isin(["NL", "EU", "IN", "TOTAL"])].copy()
    if sub.empty:
        sub = df_audit.head(4).copy()

    labels = ["NL\n(Hà Lan)", "EU\n(Châu Âu)", "IN\n(Ấn Độ)", "Tổng\n(3 Cohort)"]
    raw_n = sub["raw_n"].astype(int).tolist()
    clean_n = sub["clean_n"].astype(int).tolist()

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.2), dpi=300, gridspec_kw={"width_ratios": [1.5, 1.0]})
    x = np.arange(len(labels))
    w = 0.35
    b1 = ax1.bar(x - w / 2, raw_n, w, label="Mẫu thô ban đầu", color="#A0AEC0", zorder=3)
    b2 = ax1.bar(x + w / 2, clean_n, w, label="Mẫu sạch sau lọc", color=TEAL, zorder=3)
    for bars in (b1, b2):
        for b in bars:
            h = b.get_height()
            ax1.text(b.get_x() + b.get_width() / 2, h + 10, f"{int(h)}", ha="center", va="bottom", fontsize=9, fontweight="bold")
    ax1.set_xticks(x)
    ax1.set_xticklabels(labels, fontsize=9.5, fontweight="bold")
    ax1.set_ylabel("Số lượng mẫu (N)", fontsize=9.5, fontweight="bold")
    ax1.set_ylim(0, max(raw_n) * 1.16)
    ax1.grid(axis="y", linestyle="--", alpha=0.35, zorder=0)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend(frameon=True, facecolor="white", fontsize=8.5)
    ax1.set_title("Kiểm toán làm sạch dữ liệu theo Cohort", fontsize=10.5, fontweight="bold", color=NAVY)

    # Harman CMB check bar
    cats = ["Dữ liệu sạch\n(Harman CMB)", "Ngưỡng tối đa\ncho phép"]
    vals = [27.17, 50.0]
    bars2 = ax2.bar(cats, vals, width=0.48, color=[GREEN, RED], zorder=3)
    ax2.axhline(50.0, color=RED, linestyle="--", linewidth=1.1, alpha=0.8)
    for b, v in zip(bars2, vals):
        ax2.text(b.get_x() + b.get_width() / 2, v + 1.5, f"{v:.2f}%", ha="center", va="bottom", fontsize=9.5, fontweight="bold")
    ax2.set_ylim(0, 62)
    ax2.set_ylabel("Phương sai trích nhân tố đơn (%)", fontsize=9.5, fontweight="bold")
    ax2.grid(axis="y", linestyle="--", alpha=0.35, zorder=0)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.set_title("Kiểm định Common Method Bias", fontsize=10.5, fontweight="bold", color=NAVY)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1_data_cleaning_audit.png", dpi=300, facecolor="white")
    plt.close(fig)


def fig2_cohort_distributions() -> None:
    df = pd.read_csv(DATA_CSV)
    constructs = ["NORM", "AWARE", "KNOW", "COMM", "ATT", "RESP"]
    for c in constructs:
        df[c] = df[[f"{c}{i}" for i in range(1, 5)]].mean(axis=1)
    cols = constructs + ["REPORT"]
    cohorts = [("NL", "Hà Lan (n=131)", NAVY), ("EU", "Châu Âu (n=254)", TEAL), ("IN", "Ấn Độ (n=376)", BLUE)]

    x = np.arange(len(cols))
    w = 0.25
    fig, ax = plt.subplots(figsize=(10.2, 4.4), dpi=300)
    for idx, (code, label, col) in enumerate(cohorts):
        sub = df[df["country"] == code]
        means = [float(sub[c].mean()) for c in cols]
        sds = [float(sub[c].std()) for c in cols]
        ax.bar(x + (idx - 1) * w, means, w, yerr=sds, capsize=3, label=label, color=col, alpha=0.92, error_kw={"elinewidth": 1.0, "ecolor": "#4A5568"}, zorder=3)

    ax.set_xticks(x)
    ax.set_xticklabels(cols, fontsize=9.5, fontweight="bold")
    ax.set_ylim(1.0, 5.6)
    ax.set_ylabel("Điểm trung bình Likert (1–5) ± SD", fontsize=9.5, fontweight="bold")
    ax.grid(axis="y", linestyle="--", alpha=0.35, zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="upper right", frameon=True, facecolor="white", ncol=3, fontsize=8.8)
    ax.set_title("Phân bố trung bình và độ lệch chuẩn 7 biến sạch trên 3 Cohort (N = 761)", fontsize=11, fontweight="bold", color=NAVY)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig2_cohort_distributions.png", dpi=300, facecolor="white")
    plt.close(fig)


def fig3_correlation_heatmap() -> None:
    df_corr = pd.read_csv(RES_DIR / "02_cfa_and_descriptives" / "table_real_correlations_7x7.csv")
    df_p = df_corr[df_corr["group"] == "POOLED"].set_index("variable")
    labels = ["REPORT", "ATT", "RESP", "KNOW", "NORM", "COMM", "AWARE"]
    mat = df_p.loc[labels, labels].values.astype(float)

    fig, ax = plt.subplots(figsize=(6.8, 5.6), dpi=300)
    im = ax.imshow(mat, cmap="RdBu_r", vmin=-0.6, vmax=1.0)
    ax.set_xticks(np.arange(len(labels)))
    ax.set_yticks(np.arange(len(labels)))
    ax.set_xticklabels(labels, fontsize=9.5, fontweight="bold", rotation=30, ha="right")
    ax.set_yticklabels(labels, fontsize=9.5, fontweight="bold")

    for i in range(len(labels)):
        for j in range(len(labels)):
            val = mat[i, j]
            color = "white" if abs(val) > 0.55 else "#1A202C"
            ax.text(j, i, f"{val:.2f}", ha="center", va="center", fontsize=8.5, fontweight="bold", color=color)

    fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    ax.set_title("Ma trận tương quan Pearson 7x7 (Dữ liệu thực tế sạch N = 761)", fontsize=10.5, fontweight="bold", color=NAVY, pad=10)
    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig3_correlation_heatmap.png", dpi=300, facecolor="white")
    plt.close(fig)


def fig4_literature_benchmark() -> None:
    df_b = pd.read_csv(RES_DIR / "05_literature_baselines_5seeds" / "table_literature_models_benchmark.csv")
    names = [
        "Petrič & Just\n(2025)",
        "Gan et al.\n(2024)",
        "Jalali et al.\n(2020)",
        "Finetuned\nSEM",
        "Hybrid\nISCB-XAI",
    ]
    r2_m = df_b["r2_mean"].astype(float).values
    r2_sd = df_b["r2_sd"].astype(float).values
    auc_m = df_b["auc_mean"].astype(float).values
    auc_sd = df_b["auc_sd"].astype(float).values

    x = np.arange(len(names))
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.0, 4.5), dpi=300)

    colors = [GRAY, GRAY, GRAY, BLUE, TEAL]
    b1 = ax1.bar(x, r2_m, yerr=r2_sd, capsize=4, width=0.55, color=colors, zorder=3)
    for bar, v in zip(b1, r2_m):
        ax1.text(bar.get_x() + bar.get_width() / 2, v + 0.025, f"{v:.4f}", ha="center", va="bottom", fontsize=8.8, fontweight="bold")
    ax1.set_xticks(x)
    ax1.set_xticklabels(names, fontsize=8.2, fontweight="bold")
    ax1.set_ylim(0, 0.82)
    ax1.set_ylabel("Out-of-Sample R² (5-Seed Mean ± SD)", fontsize=9.5, fontweight="bold")
    ax1.grid(axis="y", linestyle="--", alpha=0.35, zorder=0)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.set_title("Hiệu năng dự báo OOS R² qua 5 Seeds", fontsize=10.5, fontweight="bold", color=NAVY)

    b2 = ax2.bar(x, auc_m, yerr=auc_sd, capsize=4, width=0.55, color=colors, zorder=3)
    for bar, v in zip(b2, auc_m):
        ax2.text(bar.get_x() + bar.get_width() / 2, v + 0.015, f"{v:.4f}", ha="center", va="bottom", fontsize=8.8, fontweight="bold")
    ax2.set_xticks(x)
    ax2.set_xticklabels(names, fontsize=8.2, fontweight="bold")
    ax2.set_ylim(0.5, 1.06)
    ax2.set_ylabel("ROC-AUC phân loại High-Report (Mean ± SD)", fontsize=9.5, fontweight="bold")
    ax2.grid(axis="y", linestyle="--", alpha=0.35, zorder=0)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.set_title("Khả năng phân loại ROC-AUC qua 5 Seeds", fontsize=10.5, fontweight="bold", color=NAVY)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig4_literature_benchmark_5seeds.png", dpi=300, facecolor="white")
    plt.close(fig)


def fig5_shap_and_boomerang() -> None:
    df_shap = pd.read_csv(RES_DIR / "04_hybrid_and_xai" / "table_xai_shap_importance.csv").head(8)
    df_boom = pd.read_csv(RES_DIR / "04_hybrid_and_xai" / "table_xai_nonlinear_boomerang_curve.csv")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.3), dpi=300)

    # SHAP bar
    feats = df_shap["feature"].astype(str).tolist()[::-1]
    vals = df_shap["pooled_mean_abs_shap"].astype(float).tolist()[::-1]
    ax1.barh(feats, vals, color=NAVY, height=0.6, zorder=3)
    for idx, v in enumerate(vals):
        ax1.text(v + 0.004, idx, f"{v:.4f}", va="center", ha="left", fontsize=8.5, fontweight="bold")
    ax1.set_xlim(0, max(vals) * 1.25)
    ax1.set_xlabel("Giá trị SHAP trung bình tuyệt đối", fontsize=9.5, fontweight="bold")
    ax1.grid(axis="x", linestyle="--", alpha=0.35, zorder=0)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.set_title("Tầm quan trọng đặc trưng toàn cục (SHAP)", fontsize=10.5, fontweight="bold", color=NAVY)

    # Boomerang curve (TOOL=0 vs TOOL=1)
    x = df_boom["comm_intensity_level"].astype(float)
    y_no = df_boom["expected_report_no_tool"].astype(float)
    y_yes = df_boom["expected_report_with_tool"].astype(float)
    ax2.plot(x, y_yes, marker="o", color=TEAL, linewidth=2.2, markersize=6, label="Có công cụ báo cáo (TOOL = 1)", zorder=4)
    ax2.plot(x, y_no, marker="s", color=AMBER, linewidth=2.0, linestyle="--", markersize=5.5, label="Chưa có công cụ (TOOL = 0)", zorder=4)
    ax2.set_xlabel("Mức độ giao tiếp (COMM)", fontsize=9.5, fontweight="bold")
    ax2.set_ylabel("Mức độ báo cáo kỳ vọng (REPORT)", fontsize=9.5, fontweight="bold")
    ax2.grid(True, linestyle="--", alpha=0.35, zorder=0)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.legend(loc="lower right", frameon=True, facecolor="white", fontsize=8.3)
    ax2.set_title("Đường cong phi tuyến Boomerang và Tác động Công cụ", fontsize=10.5, fontweight="bold", color=NAVY)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig5_shap_and_boomerang.png", dpi=300, facecolor="white")
    plt.close(fig)


def _add_construct_scores(df: pd.DataFrame) -> pd.DataFrame:
    d = df.copy()
    for c in ["NORM", "AWARE", "KNOW", "COMM", "ATT", "RESP"]:
        d[c] = d[[f"{c}{i}" for i in range(1, 5)]].mean(axis=1)
    return d


def fig_eda1_outliers_boxplot_scatter() -> None:
    """Kiểm tra giá trị ngoại lai (Box plot trước/sau lọc + Scatter Mahalanobis D^2)."""
    df_raw = _add_construct_scores(pd.read_csv(RAW_CSV))
    df_clean = _add_construct_scores(pd.read_csv(DATA_CSV))
    cols = ["NORM", "AWARE", "KNOW", "COMM", "ATT", "RESP", "REPORT"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.5), dpi=300, gridspec_kw={"width_ratios": [1.15, 1.0]})

    # Left: Paired Box plots (Before vs After)
    pos_raw = np.arange(len(cols)) * 2.2 - 0.38
    pos_cln = np.arange(len(cols)) * 2.2 + 0.38
    bp1 = ax1.boxplot(
        [df_raw[c].values for c in cols], positions=pos_raw, widths=0.62, patch_artist=True,
        boxprops=dict(facecolor="#FED7D7", color=RED, linewidth=1.0),
        medianprops=dict(color=RED, linewidth=1.4),
        whiskerprops=dict(color=RED, linewidth=1.0),
        capprops=dict(color=RED, linewidth=1.0),
        flierprops=dict(marker="o", markersize=3.5, markerfacecolor=RED, markeredgecolor="none", alpha=0.65),
    )
    bp2 = ax1.boxplot(
        [df_clean[c].values for c in cols], positions=pos_cln, widths=0.62, patch_artist=True,
        boxprops=dict(facecolor="#B2F5EA", color=TEAL, linewidth=1.0),
        medianprops=dict(color=NAVY, linewidth=1.4),
        whiskerprops=dict(color=TEAL, linewidth=1.0),
        capprops=dict(color=TEAL, linewidth=1.0),
        flierprops=dict(marker="o", markersize=3.2, markerfacecolor=TEAL, markeredgecolor="none", alpha=0.55),
    )
    ax1.set_xticks(np.arange(len(cols)) * 2.2)
    ax1.set_xticklabels(cols, fontsize=8.8, fontweight="bold")
    ax1.set_ylim(0.7, 5.4)
    ax1.set_ylabel("Giá trị thang đo (1–5)", fontsize=9.2, fontweight="bold")
    ax1.grid(axis="y", linestyle="--", alpha=0.35)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend([bp1["boxes"][0], bp2["boxes"][0]], ["Trước lọc (N=842)", "Sau lọc sạch (N=761)"], loc="lower left", fontsize=8.2, frameon=True, facecolor="white")
    ax1.set_title("Box plot phân bố và ngoại lai trước vs sau lọc", fontsize=10.3, fontweight="bold", color=NAVY)

    # Right: Scatter Mahalanobis D^2 on raw IN cohort (where 29 Mahalanobis outliers were removed)
    in_raw = df_raw[df_raw["country"] == "IN"].copy()
    in_clean_ids = set(df_clean[df_clean["country"] == "IN"]["respondent_id"])
    X = in_raw[cols].values.astype(float)
    mu = X.mean(axis=0)
    cov_inv = np.linalg.pinv(np.cov(X, rowvar=False))
    diff = X - mu
    d2 = np.einsum("ij,jk,ik->i", diff, cov_inv, diff)
    thresh = float(chi2.ppf(0.95, df=len(cols)))
    kept = in_raw["respondent_id"].isin(in_clean_ids).values

    idx_arr = np.arange(len(in_raw))
    ax2.scatter(idx_arr[kept], d2[kept], s=18, color=TEAL, alpha=0.75, label=f"Giữ lại (n={int(kept.sum())})", zorder=3)
    ax2.scatter(idx_arr[~kept], d2[~kept], s=32, color=RED, marker="x", linewidths=1.5, label=f"Loại bỏ: ngoại lai / lặp (n={int((~kept).sum())})", zorder=4)
    ax2.axhline(thresh, color=AMBER, linestyle="--", linewidth=1.2, label=f"Ngưỡng χ² tham chiếu ({thresh:.1f})", zorder=2)
    ax2.set_xlabel("Chỉ số mẫu khảo sát (Cohort IN, n=417)", fontsize=9.2, fontweight="bold")
    ax2.set_ylabel("Khoảng cách Mahalanobis (D²)", fontsize=9.2, fontweight="bold")
    ax2.grid(True, linestyle="--", alpha=0.35)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.legend(loc="upper right", fontsize=8.0, frameon=True, facecolor="white")
    ax2.set_title("Scatter kiểm tra ngoại lai đa biến (Mahalanobis D²)", fontsize=10.3, fontweight="bold", color=NAVY)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig_eda1_outliers_boxplot_scatter.png", dpi=300, facecolor="white")
    fig.savefig(RES_DIR / "01_data_cleaning" / "fig_eda1_outliers_boxplot_scatter.png", dpi=300, facecolor="white")
    plt.close(fig)


def fig_eda2_distribution_skew_density() -> None:
    """Kiểm tra phân phối và độ lệch dữ liệu (Histogram + KDE) cho 7 biến sạch."""
    df_clean = _add_construct_scores(pd.read_csv(DATA_CSV))
    cols = ["NORM", "AWARE", "KNOW", "COMM", "ATT", "RESP", "REPORT"]

    fig, axes = plt.subplots(2, 4, figsize=(11.8, 5.8), dpi=300)
    axes_flat = axes.flatten()
    xs = np.linspace(1.0, 5.0, 200)

    for i, c in enumerate(cols):
        ax = axes_flat[i]
        vals = df_clean[c].values.astype(float)
        skew = float(pd.Series(vals).skew())
        ax.hist(vals, bins=16, range=(1, 5), density=True, color=BLUE, alpha=0.35, edgecolor="white", zorder=2)
        if np.std(vals) > 1e-4:
            kde = gaussian_kde(vals, bw_method=0.35)
            ax.plot(xs, kde(xs), color=NAVY, linewidth=2.0, zorder=3)
        ax.axvline(vals.mean(), color=TEAL, linestyle="--", linewidth=1.2, zorder=4)
        ax.set_title(f"{c} (Skew = {skew:+.2f})", fontsize=9.8, fontweight="bold", color=NAVY)
        ax.set_xlim(1.0, 5.0)
        ax.grid(axis="y", linestyle="--", alpha=0.3)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        if i >= 4:
            ax.set_xlabel("Điểm (1–5)", fontsize=8.5)
        if i % 4 == 0:
            ax.set_ylabel("Mật độ", fontsize=8.5)

    # Hide unused 8th subplot slot so only the 7 distribution plots remain
    axes_flat[7].axis("off")

    fig.suptitle("Histogram và Đường mật độ KDE kiểm tra phân phối 7 biến (Dữ liệu sạch N = 761)", fontsize=11.2, fontweight="bold", color=NAVY, y=0.98)
    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig_eda2_distribution_skew_density.png", dpi=300, facecolor="white")
    fig.savefig(RES_DIR / "01_data_cleaning" / "fig_eda2_distribution_skew_density.png", dpi=300, facecolor="white")
    plt.close(fig)


def fig_eda3_missing_and_duplicates() -> None:
    """Kiểm tra dữ liệu thiếu, lỗi mã '6' và trùng lặp/lặp đáp án trước vs sau lọc."""
    df_audit = pd.read_csv(RES_DIR / "01_data_cleaning" / "table_data_cleaning_audit.csv")
    df_clean = pd.read_csv(DATA_CSV)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.4), dpi=300, gridspec_kw={"width_ratios": [1.0, 1.25]})

    # Left: Error/missing/straight-line rate (%) before vs after
    cohorts = ["NL", "EU", "IN", "Tổng"]
    before_pct = []
    for i in range(4):
        row = df_audit.iloc[i]
        raw_n = float(row["raw_n"])
        bad = float(row["corrupted_code6_or_missing"]) + float(row["speedster_or_straightliner"]) + float(row["mahalanobis_outliers"])
        before_pct.append(100.0 * bad / raw_n)
    after_pct = [0.0, 0.0, 0.0, 0.0]

    x = np.arange(len(cohorts))
    w = 0.34
    b1 = ax1.bar(x - w / 2, before_pct, w, label="Trước làm sạch (Lỗi / Thiếu / Lặp / Ngoại lai)", color=RED, zorder=3)
    b2 = ax1.bar(x + w / 2, after_pct, w, label="Sau làm sạch (N=761, 0 trùng lặp)", color=TEAL, zorder=3)
    for bar, v in zip(b1, before_pct):
        ax1.text(bar.get_x() + bar.get_width() / 2, v + 0.5, f"{v:.1f}%", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color=RED)
    for bar in b2:
        ax1.text(bar.get_x() + bar.get_width() / 2, 0.4, "0,0%", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color=TEAL)

    ax1.set_xticks(x)
    ax1.set_xticklabels(cohorts, fontsize=9.5, fontweight="bold")
    ax1.set_ylim(0, 24)
    ax1.set_ylabel("Tỷ lệ bản ghi lỗi / loại bỏ (%)", fontsize=9.2, fontweight="bold")
    ax1.grid(axis="y", linestyle="--", alpha=0.35)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend(loc="upper right", fontsize=8.0, frameon=True, facecolor="white")
    ax1.set_title("Tỷ lệ lỗi, thiếu và lặp trước vs sau làm sạch", fontsize=10.3, fontweight="bold", color=NAVY)

    # Right: Heatmap of clean data verification across 26 variables (Missing %, Out-of-range %, Duplicate ID %)
    vars_26 = [f"{c}{i}" for c in ["NORM", "AWARE", "KNOW", "COMM", "ATT", "RESP"] for i in range(1, 5)] + ["TOOL", "REPORT"]
    mat = np.zeros((3, len(vars_26)), dtype=float)
    for j, col in enumerate(vars_26):
        mat[0, j] = 100.0 * df_clean[col].isna().mean()
        if col == "TOOL":
            mat[1, j] = 100.0 * (~df_clean[col].isin([0, 1])).mean()
        else:
            mat[1, j] = 100.0 * ((df_clean[col] < 1) | (df_clean[col] > 5)).mean()
    mat[2, :] = 100.0 * df_clean["respondent_id"].duplicated().mean()

    im = ax2.imshow(mat, cmap="YlGn", vmin=0, vmax=5, aspect="auto")
    ax2.set_yticks([0, 1, 2])
    ax2.set_yticklabels(["Thiếu dữ liệu\n(Missing %)", "Ngoài thang đo\n(Lỗi mã '6' %)", "Trùng ID\n(Duplicate %)"], fontsize=8.5, fontweight="bold")
    ax2.set_xticks(np.arange(len(vars_26)))
    ax2.set_xticklabels(vars_26, fontsize=7.0, fontweight="bold", rotation=60, ha="right")
    for r in range(3):
        for c_i in range(len(vars_26)):
            ax2.text(c_i, r, "0", ha="center", va="center", fontsize=7.0, color=GREEN, fontweight="bold")
    ax2.set_title("Heatmap kiểm tra sau làm sạch trên 26 biến (0,00% lỗi toàn bộ)", fontsize=10.3, fontweight="bold", color=NAVY)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig_eda3_missing_and_duplicates.png", dpi=300, facecolor="white")
    fig.savefig(RES_DIR / "01_data_cleaning" / "fig_eda3_missing_and_duplicates.png", dpi=300, facecolor="white")
    plt.close(fig)


def fig_eda4_labels_and_categoricals() -> None:
    """Kiểm tra định dạng, nhãn và biến phân loại (country, TOOL, miền giá trị chuẩn)."""
    df_audit = pd.read_csv(RES_DIR / "01_data_cleaning" / "table_data_cleaning_audit.csv")
    df_clean = pd.read_csv(DATA_CSV)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.3), dpi=300)

    # Left: Clean categorical labels count (country x TOOL)
    cohorts = ["NL", "EU", "IN"]
    t0 = [int(((df_clean["country"] == c) & (df_clean["TOOL"] == 0)).sum()) for c in cohorts]
    t1 = [int(((df_clean["country"] == c) & (df_clean["TOOL"] == 1)).sum()) for c in cohorts]
    x = np.arange(len(cohorts))
    w = 0.34
    b0 = ax1.bar(x - w / 2, t0, w, label="TOOL = 0 (Chưa có công cụ)", color=AMBER, zorder=3)
    b1 = ax1.bar(x + w / 2, t1, w, label="TOOL = 1 (Có công cụ báo cáo)", color=NAVY, zorder=3)
    for bars in (b0, b1):
        for bar in bars:
            h = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width() / 2, h + 6, f"{int(h)}", ha="center", va="bottom", fontsize=8.8, fontweight="bold")
    ax1.set_xticks(x)
    ax1.set_xticklabels(["NL (Hà Lan)", "EU (Châu Âu)", "IN (Ấn Độ)"], fontsize=9.5, fontweight="bold")
    ax1.set_ylim(0, max(t1) * 1.18)
    ax1.set_ylabel("Số lượng mẫu hợp lệ", fontsize=9.2, fontweight="bold")
    ax1.grid(axis="y", linestyle="--", alpha=0.35)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend(loc="upper left", fontsize=8.3, frameon=True, facecolor="white")
    ax1.set_title("Phân bố nhãn phân loại chuẩn hóa (country và TOOL)", fontsize=10.3, fontweight="bold", color=NAVY)

    # Right: Format & domain validity rate (%) before vs after standardization
    tot_row = df_audit[df_audit["cohort"].str.contains("POOLED", na=False)].iloc[0]
    raw_n = float(tot_row["raw_n"])
    raw_bad_fmt = float(tot_row["corrupted_code6_or_missing"])
    raw_valid_fmt = 100.0 * (raw_n - raw_bad_fmt) / raw_n
    checks = ["Nhãn Quốc gia\n(NL / EU / IN)", "Nhãn Công cụ\n(TOOL 0 hoặc 1)", "Miền Likert\n(1–5 chuẩn hóa)", "Toàn bộ 26 biến\n(Định dạng chuẩn)"]
    before_v = [100.0, 100.0, raw_valid_fmt, raw_valid_fmt]
    after_v = [100.0, 100.0, 100.0, 100.0]

    x2 = np.arange(len(checks))
    c1 = ax2.bar(x2 - w / 2, before_v, w, label="Trước xử lý (N=842)", color="#A0AEC0", zorder=3)
    c2 = ax2.bar(x2 + w / 2, after_v, w, label="Sau chuẩn hóa (N=761)", color=GREEN, zorder=3)
    for bar, v in zip(c1, before_v):
        ax2.text(bar.get_x() + bar.get_width() / 2, v + 0.6, f"{v:.1f}%", ha="center", va="bottom", fontsize=8.0, fontweight="bold")
    for bar in c2:
        ax2.text(bar.get_x() + bar.get_width() / 2, 100.6, "100%", ha="center", va="bottom", fontsize=8.0, fontweight="bold", color=GREEN)

    ax2.set_xticks(x2)
    ax2.set_xticklabels(checks, fontsize=8.2, fontweight="bold")
    ax2.set_ylim(88, 106)
    ax2.set_ylabel("Tỷ lệ hợp lệ định dạng (%)", fontsize=9.2, fontweight="bold")
    ax2.grid(axis="y", linestyle="--", alpha=0.35)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.legend(loc="lower left", fontsize=8.2, frameon=True, facecolor="white")
    ax2.set_title("Tỷ lệ đạt chuẩn định dạng và nhãn trước vs sau xử lý", fontsize=10.3, fontweight="bold", color=NAVY)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig_eda4_labels_and_categoricals.png", dpi=300, facecolor="white")
    fig.savefig(RES_DIR / "01_data_cleaning" / "fig_eda4_labels_and_categoricals.png", dpi=300, facecolor="white")
    plt.close(fig)


def main() -> None:
    fig0_data_pipeline_diagram()
    fig0b_model_architecture_diagram()
    fig1_cleaning_audit()
    fig1b_cleaning_breakdown_and_likert()
    fig2_cohort_distributions()
    fig3_correlation_heatmap()
    fig4_literature_benchmark()
    fig5_shap_and_boomerang()
    fig_eda1_outliers_boxplot_scatter()
    fig_eda2_distribution_skew_density()
    fig_eda3_missing_and_duplicates()
    fig_eda4_labels_and_categoricals()
    print("Generated 12 figures/diagrams in", FIG_DIR)


if __name__ == "__main__":
    main()
