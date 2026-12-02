"""Generate high-DPI analytical charts for DT092_Midterm_Presentation.pptx.

Reads exact values from results/tables/*.csv on main branch.
"""

from __future__ import annotations

import csv
from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
TABLES_DIR = ROOT / "results" / "tables"
OUT_DIR = ROOT / "scripts" / "02_midterm_slides" / "assets"
OUT_DIR.mkdir(parents=True, exist_ok=True)

NAVY = "#1B365D"
TEAL = "#0D7377"
BLUE = "#2B6CB0"
GREEN = "#1E7E34"
RED = "#C0392B"
GRAY = "#7F8C8D"
LIGHT_GRAY = "#E2E8F0"
DARK_TEXT = "#1A202C"

plt.rcParams.update(
    {
        "font.family": "sans-serif",
        "font.sans-serif": ["Segoe UI", "Calibri", "Arial", "DejaVu Sans"],
        "axes.edgecolor": "#CBD5E0",
        "axes.linewidth": 0.8,
        "text.color": DARK_TEXT,
        "axes.labelcolor": DARK_TEXT,
        "xtick.color": DARK_TEXT,
        "ytick.color": DARK_TEXT,
    }
)


def read_csv(name: str) -> list[dict[str, str]]:
    with open(TABLES_DIR / name, "r", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def fig1_sample_dist() -> None:
    """Slide 4: TOOL=1 and REPORT in {4,5} across groups vs Paper."""
    groups = ["Pooled\n(N=1,017)", "Đức - DE\n(n=306)", "Anh - UK\n(n=205)", "Mỹ - US\n(n=506)"]
    # Exact values from reports/results_summary.md & table1
    tool_pct = [75.32, 66.67, 76.59, 80.04]
    report_pct = [61.75, 58.17, 57.56, 65.61]

    # Read table1_descriptive_stats.csv if available to verify REPORT/TOOL means,
    # while keeping exact percentages from results_summary.md; let's check synthetic_PetricJust2025_multigroup.csv directly!
    data_path = ROOT / "data" / "synthetic_PetricJust2025_multigroup.csv"
    if data_path.exists():
        rows = list(csv.DictReader(open(data_path, "r", encoding="utf-8")))
        by_g = {"POOLED": rows}
        for g in ("DE", "UK", "US"):
            by_g[g] = [r for r in rows if r["country"] == g]
        tool_pct = [100.0 * sum(int(float(r["TOOL"])) == 1 for r in by_g[g]) / len(by_g[g]) for g in ("POOLED", "DE", "UK", "US")]
        report_pct = [100.0 * sum(int(float(r["REPORT"])) in (4, 5) for r in by_g[g]) / len(by_g[g]) for g in ("POOLED", "DE", "UK", "US")]

    x = np.arange(len(groups))
    w = 0.34

    fig, ax = plt.subplots(figsize=(7.2, 4.2), dpi=300)
    b1 = ax.bar(x - w / 2, tool_pct, w, label="Có công cụ báo cáo (TOOL = 1)", color=NAVY, edgecolor="none", zorder=3)
    b2 = ax.bar(x + w / 2, report_pct, w, label="Báo cáo thường xuyên (REPORT = 4–5)", color=TEAL, edgecolor="none", zorder=3)

    ax.axhline(75.5, color=NAVY, linestyle="--", linewidth=1.0, alpha=0.6, zorder=2, label="Bài báo gốc Pooled TOOL = 75.5%")
    ax.axhline(61.9, color=TEAL, linestyle=":", linewidth=1.2, alpha=0.8, zorder=2, label="Bài báo gốc Pooled REPORT = 61.9%")

    for bars in (b1, b2):
        for bar in bars:
            h = bar.get_height()
            ax.text(bar.get_x() + bar.get_width() / 2, h + 1.3, f"{h:.1f}%", ha="center", va="bottom", fontsize=9, fontweight="bold")

    ax.set_ylim(0, 98)
    ax.set_ylabel("Tỷ lệ (%)", fontsize=10, fontweight="bold")
    ax.set_xticks(x)
    ax.set_xticklabels(groups, fontsize=9.5, fontweight="bold")
    ax.grid(axis="y", linestyle="-", alpha=0.35, zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="upper left", frameon=True, facecolor="white", edgecolor=LIGHT_GRAY, fontsize=8.3, ncol=2)
    ax.set_title("Tỷ lệ sở hữu công cụ & báo cáo phishing (Dữ liệu tổng hợp vs Bài báo)", fontsize=11, fontweight="bold", color=NAVY, pad=10)

    fig.tight_layout()
    fig.savefig(OUT_DIR / "fig_sample_dist.png", dpi=300, facecolor="white")
    plt.close(fig)


def fig2_cfa_reliability() -> None:
    """Slide 7: Cronbach's alpha, CR, and AVE across 6 constructs."""
    rows = read_csv("table2_cfa_measurement.csv")
    seen = {}
    for r in rows:
        f = r["construct"]
        if f not in seen:
            seen[f] = {
                "alpha": float(r["cronbach_alpha"]),
                "cr": float(r["composite_reliability_CR"]),
                "ave": float(r["ave"]),
            }

    order = ["ATT", "RESP", "NORM", "AWARE", "COMM", "KNOW"]
    labels = [
        "ATT (Thái độ)",
        "RESP (Trách nhiệm)",
        "NORM (Chuẩn mực)",
        "AWARE (Nhận thức)",
        "COMM (Giao tiếp)",
        "KNOW (Kiến thức)",
    ]
    alphas = [seen[k]["alpha"] for k in order]
    crs = [seen[k]["cr"] for k in order]
    aves = [seen[k]["ave"] for k in order]

    y = np.arange(len(order))[::-1]
    h = 0.25

    fig, ax = plt.subplots(figsize=(8.2, 4.5), dpi=300)
    b1 = ax.barh(y + h, crs, h, label="Composite Reliability (CR)", color=NAVY, zorder=3)
    b2 = ax.barh(y, alphas, h, label="Cronbach's α", color=BLUE, zorder=3)
    ave_colors = [TEAL if v >= 0.50 else RED for v in aves]
    b3 = ax.barh(y - h, aves, h, label="AVE (Đỏ = dưới 0.50)", color=ave_colors, zorder=3)

    ax.axvline(0.70, color=NAVY, linestyle="--", linewidth=1.1, alpha=0.7, zorder=2)
    ax.text(0.705, 5.42, "Ngưỡng CR/α = 0.70", fontsize=8.5, color=NAVY, fontweight="bold")
    ax.axvline(0.50, color=RED, linestyle=":", linewidth=1.2, alpha=0.85, zorder=2)
    ax.text(0.505, 5.42, "Ngưỡng AVE = 0.50", fontsize=8.5, color=RED, fontweight="bold")

    for bars in (b1, b2, b3):
        for bar in bars:
            w = bar.get_width()
            ax.text(w + 0.012, bar.get_y() + bar.get_height() / 2, f"{w:.3f}", va="center", ha="left", fontsize=8.2, fontweight="bold")

    ax.set_xlim(0, 1.02)
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=9.5, fontweight="bold")
    ax.set_xlabel("Giá trị chỉ số", fontsize=10, fontweight="bold")
    ax.grid(axis="x", linestyle="-", alpha=0.35, zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.09), frameon=True, facecolor="white", edgecolor=LIGHT_GRAY, fontsize=8.5, ncol=3)
    ax.set_title("Độ tin cậy (CR, α) & Giá trị hội tụ (AVE) – Mô hình đo lường CFA", fontsize=11, fontweight="bold", color=NAVY, pad=26)

    fig.tight_layout()
    fig.savefig(OUT_DIR / "fig_cfa_reliability.png", dpi=300, facecolor="white")
    plt.close(fig)


def fig3_sem_pooled() -> None:
    """Slide 9: Pooled SEM path diagram with exact beta, p-sig, and R2."""
    rows = read_csv("table5_pooled_sem.csv")
    paths = {r["path_label"]: r for r in rows}

    fig, ax = plt.subplots(figsize=(9.5, 5.2), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 62)
    ax.axis("off")

    def draw_box(cx, cy, w, h, title, sub="", facecolor="#F8FAFC", edgecolor=NAVY, lw=1.6, title_color=NAVY):
        box = FancyBboxPatch(
            (cx - w / 2, cy - h / 2),
            w,
            h,
            boxstyle="round,pad=0.6,rounding_size=1.8",
            facecolor=facecolor,
            edgecolor=edgecolor,
            linewidth=lw,
            zorder=4,
        )
        ax.add_patch(box)
        if sub:
            ax.text(cx, cy + 1.3, title, ha="center", va="center", fontsize=10.5, fontweight="bold", color=title_color, zorder=5)
            ax.text(cx, cy - 1.9, sub, ha="center", va="center", fontsize=8.3, color=DARK_TEXT, zorder=5)
        else:
            ax.text(cx, cy, title, ha="center", va="center", fontsize=10.5, fontweight="bold", color=title_color, zorder=5)

    # Nodes
    draw_box(13, 52, 20, 7.5, "NORM", "Chuẩn mực ATTT")
    draw_box(13, 39, 20, 7.5, "AWARE", "Nhận thức chính sách")
    draw_box(13, 26, 20, 7.5, "COMM", "Chất lượng giao tiếp")
    draw_box(13, 13, 20, 7.5, "KNOW", "Kiến thức ATTT")

    draw_box(49, 43, 20, 9.0, "ATT (Thái độ)", "R² = 37.04%", facecolor="#EDF2F7", edgecolor=BLUE, lw=1.8)
    draw_box(49, 21, 20, 9.0, "RESP (Trách nhiệm)", "R² = 46.77%", facecolor="#EDF2F7", edgecolor=BLUE, lw=1.8)

    draw_box(85, 34, 21, 10.5, "REPORT", "Báo cáo Phishing\nR² = 14.55%", facecolor="#E6FFFA", edgecolor=TEAL, lw=2.2, title_color=TEAL)
    draw_box(85, 16, 21, 7.0, "TOOL", "Công cụ báo cáo", facecolor="#FFFBEB", edgecolor="#B7791F", lw=1.5, title_color="#975A16")
    draw_box(85, 5.5, 21, 6.5, "COMM × TOOL", "Biến tương tác", facecolor="#FFFBEB", edgecolor="#B7791F", lw=1.5, title_color="#975A16")

    def sig_stars(p: float) -> str:
        if p < 0.001:
            return "***"
        if p < 0.01:
            return "**"
        if p < 0.05:
            return "*"
        return " (ns)"

    def draw_edge(x1, y1, x2, y2, hyp, lx, ly, rad=0.0):
        r = paths[hyp]
        beta = float(r["std_beta"])
        p = float(r["p_value"])
        is_sig = p < 0.05
        if not is_sig:
            color, ls, lw = GRAY, "--", 1.2
        elif beta >= 0:
            color, ls, lw = GREEN, "-", 2.0
        else:
            color, ls, lw = RED, "-", 2.0

        arrow = FancyArrowPatch(
            (x1, y1),
            (x2, y2),
            connectionstyle=f"arc3,rad={rad}",
            arrowstyle="-|>,head_length=6,head_width=3.5",
            color=color,
            linestyle=ls,
            linewidth=lw,
            zorder=3,
        )
        ax.add_patch(arrow)
        lbl = f"{hyp}: {beta:+.3f}{sig_stars(p)}"
        ax.text(
            lx,
            ly,
            lbl,
            ha="center",
            va="center",
            fontsize=7.7,
            fontweight="bold" if is_sig else "normal",
            color=color,
            bbox=dict(boxstyle="round,pad=0.18", facecolor="white", edgecolor="none", alpha=0.92),
            zorder=6,
        )

    # IV -> ATT
    draw_edge(23.5, 52.5, 38.5, 45.5, "H1a", 30.8, 50.5)
    draw_edge(23.5, 39.8, 38.5, 43.2, "H2a", 31.0, 42.6)
    draw_edge(23.5, 27.5, 38.5, 40.5, "H3a", 29.2, 34.8)
    draw_edge(23.5, 15.0, 38.5, 38.8, "H4a", 27.5, 28.0)

    # IV -> RESP
    draw_edge(23.5, 50.0, 38.5, 24.5, "H1b", 35.0, 36.2)
    draw_edge(23.5, 37.5, 38.5, 22.8, "H2b", 33.8, 29.5)
    draw_edge(23.5, 25.0, 38.5, 20.8, "H3b", 31.2, 22.8)
    draw_edge(23.5, 12.8, 38.5, 18.8, "H4b", 31.0, 15.2)

    # Mediators -> REPORT
    draw_edge(59.5, 43.0, 74.0, 36.5, "H5", 66.8, 41.2)
    draw_edge(59.5, 21.5, 74.0, 31.5, "H6", 66.8, 25.2)

    # Direct IV -> REPORT (arced top/bottom to avoid overlap)
    draw_edge(23.5, 54.5, 74.0, 39.0, "H1c", 50.0, 56.2, rad=-0.22)
    draw_edge(23.5, 40.5, 74.0, 35.0, "H2c", 60.5, 50.2, rad=-0.18)
    draw_edge(23.5, 22.8, 74.0, 29.0, "H3c", 52.0, 8.2, rad=0.25)

    # TOOL & Interaction -> REPORT
    draw_edge(85.0, 20.0, 85.0, 28.2, "H7a", 85.0, 24.2)
    draw_edge(74.0, 5.5, 75.5, 28.5, "H7b", 70.2, 14.5, rad=-0.22)

    # Legend
    legend_items = [
        mpatches.Patch(color=GREEN, label="Tác động dương có ý nghĩa (p < 0.05)"),
        mpatches.Patch(color=RED, label="Tác động âm có ý nghĩa (p < 0.05)"),
        mpatches.Patch(color=GRAY, label="Không có ý nghĩa thống kê (ns, p ≥ 0.05)"),
    ]
    ax.legend(handles=legend_items, loc="upper right", bbox_to_anchor=(0.99, 1.02), frameon=True, facecolor="white", edgecolor=LIGHT_GRAY, fontsize=8.0)

    fig.tight_layout()
    fig.savefig(OUT_DIR / "fig_sem_pooled.png", dpi=300, facecolor="white")
    plt.close(fig)


def fig4_paper_comparison() -> None:
    """Slide 11: DT092 vs Paper standardized beta across 15 paths."""
    rows = read_csv("paper_comparison.csv")
    labels = [f"{r['hypothesis']} ({r['relationship'].replace('->', '→')})" for r in rows][::-1]
    dt = [float(r["simulated_pooled"]) for r in rows][::-1]
    pp = [float(r["paper_pooled"]) for r in rows][::-1]
    diffs = [float(r["abs_diff_pooled"]) for r in rows][::-1]

    y = np.arange(len(labels))
    fig, ax = plt.subplots(figsize=(8.6, 5.1), dpi=300)

    for i in range(len(y)):
        ax.plot([pp[i], dt[i]], [y[i], y[i]], color="#CBD5E0", linewidth=2.4, zorder=2)

    ax.scatter(pp, y, color=NAVY, s=55, label="Bài báo gốc (Petrič & Just, 2025)", zorder=4, marker="s")
    ax.scatter(dt, y, color=TEAL, s=60, label="DT092 (Dữ liệu tổng hợp, MLW)", zorder=5, marker="o")
    ax.axvline(0, color="#A0AEC0", linewidth=0.9, linestyle="-", zorder=1)

    for i in range(len(y)):
        xmax = max(pp[i], dt[i])
        tag = f"|Δ|={diffs[i]:.3f}"
        c = GREEN if diffs[i] <= 0.05 else "#B7791F"
        ax.text(xmax + 0.018, y[i], tag, va="center", ha="left", fontsize=7.8, fontweight="bold", color=c)

    ax.set_xlim(-0.34, 0.65)
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=8.5, fontweight="bold")
    ax.set_xlabel("Hệ số đường dẫn chuẩn hóa (β)", fontsize=9.8, fontweight="bold")
    ax.grid(axis="x", linestyle="--", alpha=0.35, zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="lower right", frameon=True, facecolor="white", edgecolor=LIGHT_GRAY, fontsize=8.5)
    ax.set_title("Đối chiếu 15 hệ số đường dẫn SEM gộp: DT092 vs Bài báo gốc", fontsize=11, fontweight="bold", color=NAVY, pad=10)

    fig.tight_layout()
    fig.savefig(OUT_DIR / "fig_paper_comparison.png", dpi=300, facecolor="white")
    plt.close(fig)


def fig5_multigroup_wald() -> None:
    """Slide 12: Cross-group differences (H5, H6, H7b) verified by Wald & pairwise Z-tests."""
    mg_rows = {r["path_label"]: r for r in read_csv("table6_multigroup_sem.csv")}
    cg_rows = {r["path_label"]: r for r in read_csv("table6_cross_group_tests.csv")}

    hyps = ["H5", "H6", "H7b"]
    titles = [
        "H5: ATT → REPORT\n(Wald p = 0.0248*)",
        "H6: RESP → REPORT\n(UK–US Z p = 0.0167*)",
        "H7b: COMM×TOOL → REPORT\n(Wald p = 0.0215*)",
    ]
    countries = [("germany", "Đức (n=306)", NAVY), ("uk", "Anh (n=205)", TEAL), ("usa", "Mỹ (n=506)", BLUE)]

    fig, axes = plt.subplots(1, 3, figsize=(9.4, 4.1), dpi=300, sharey=True)
    for ax, h, t in zip(axes, hyps, titles):
        r = mg_rows[h]
        vals = [float(r[f"{c}_beta"]) for c, _, _ in countries]
        ses = [float(r[f"{c}_se"]) for c, _, _ in countries]
        ps = [float(r[f"{c}_p"]) for c, _, _ in countries]
        colors = [col for _, _, col in countries]

        x = np.arange(3)
        bars = ax.bar(x, vals, width=0.55, color=colors, yerr=[1.96 * s for s in ses], capsize=4, error_kw={"elinewidth": 1.2, "ecolor": "#4A5568"}, zorder=3)
        ax.axhline(0, color="#718096", linewidth=0.9, zorder=2)

        for bar, v, s, p in zip(bars, vals, ses, ps):
            star = "*" if p < 0.05 else " (ns)"
            y_pos = v + 1.96 * s + 0.025 if v >= 0 else v - 1.96 * s - 0.035
            va = "bottom" if v >= 0 else "top"
            ax.text(bar.get_x() + bar.get_width() / 2, y_pos, f"{v:+.3f}{star}", ha="center", va=va, fontsize=8.0, fontweight="bold")

        ax.set_xticks(x)
        ax.set_xticklabels(["DE", "UK", "US"], fontsize=9.5, fontweight="bold")
        ax.set_title(t, fontsize=9.5, fontweight="bold", color=NAVY, pad=8)
        ax.grid(axis="y", linestyle="--", alpha=0.35, zorder=0)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

    axes[0].set_ylabel("Hệ số β chuẩn hóa (± 95% CI)", fontsize=9.5, fontweight="bold")
    axes[0].set_ylim(-0.56, 0.76)
    fig.suptitle("3 đường dẫn có khác biệt quốc gia được kiểm chứng thống kê (p < 0.05)", fontsize=11, fontweight="bold", color=NAVY, y=0.98)
    fig.tight_layout()
    fig.savefig(OUT_DIR / "fig_multigroup_wald.png", dpi=300, facecolor="white")
    plt.close(fig)


def fig6_robustness_seeds() -> None:
    """Slide 14: 5-Seed stability (mean +/- SD) & OLS-HC3 comparison."""
    rows = read_csv("table9_robustness_hc3.csv")
    labels = [f"{r['path_label']} ({r['path'].replace('->', '→')})  [{r['sig_rate_5seeds']}]" for r in rows][::-1]
    means = [float(r["multiseed_mean_beta"]) for r in rows][::-1]
    sds = [float(r["multiseed_sd_beta"]) for r in rows][::-1]
    hc3 = [float(r["ols_hc3_std_beta"]) for r in rows][::-1]
    sig_rates = [r["sig_rate_5seeds"] for r in rows][::-1]

    y = np.arange(len(labels))
    fig, ax = plt.subplots(figsize=(8.6, 5.1), dpi=300)

    ax.axvline(0, color="#A0AEC0", linewidth=0.9, zorder=1)
    for i in range(len(y)):
        c = GREEN if sig_rates[i] == "5/5" else ("#B7791F" if sig_rates[i] != "0/5" else GRAY)
        ax.errorbar(means[i], y[i], xerr=sds[i], fmt="o", color=c, ecolor=c, elinewidth=2.0, capsize=3.5, markersize=6, zorder=4, label="5-Seed Mean ± SD" if i == 0 else "")
    ax.scatter(hc3, y, color=NAVY, marker="x", s=45, linewidths=1.6, zorder=5, label="OLS-HC3 b (bền phương sai thay đổi)")

    ax.set_xlim(-0.32, 0.56)
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=8.3, fontweight="bold")
    ax.set_xlabel("Ước lượng hệ số (β / b) qua 5 hạt giống (20261029–20261102)", fontsize=9.5, fontweight="bold")
    ax.grid(axis="x", linestyle="--", alpha=0.35, zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    legend_items = [
        mpatches.Patch(color=GREEN, label="Ổn định có ý nghĩa 5/5 seeds"),
        mpatches.Patch(color="#B7791F", label="Có ý nghĩa một phần (1/5 – 4/5 seeds)"),
        mpatches.Patch(color=GRAY, label="Không có ý nghĩa (0/5 seeds)"),
        plt.Line2D([0], [0], marker="x", color=NAVY, linestyle="None", markersize=7, markeredgewidth=1.6, label="OLS-HC3 b"),
    ]
    ax.legend(handles=legend_items, loc="lower right", frameon=True, facecolor="white", edgecolor=LIGHT_GRAY, fontsize=8.2)
    ax.set_title("Độ bền ước lượng qua 5 hạt giống & đối chiếu OLS-HC3 (15/15 giữ nguyên dấu)", fontsize=10.8, fontweight="bold", color=NAVY, pad=10)

    fig.tight_layout()
    fig.savefig(OUT_DIR / "fig_robustness_seeds.png", dpi=300, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    fig1_sample_dist()
    fig2_cfa_reliability()
    fig3_sem_pooled()
    fig4_paper_comparison()
    fig5_multigroup_wald()
    fig6_robustness_seeds()
    print("Generated 6 charts in", OUT_DIR)
