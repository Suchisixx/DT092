"""
================================================================================
TỆP: scripts/03_final_real_world_hybrid/05_verify_real_hybrid.py
MỤC ĐÍCH:
  - Cổng Kiểm toán Tự động (Automated Verification Gate) cho Khung Lai Thực nghiệm
    ISCB-XAI (Real-World Empirical Data + Zero-Leakage + Finetuned SEM + Hybrid ML/XAI).
================================================================================
"""

from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path
import sys

import pandas as pd

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

REPO_ROOT = Path(__file__).resolve().parents[2]
EMP_DIR = REPO_ROOT / "docs" / "02_datasets_and_provenance" / "raw_data"
OUT_DIR = REPO_ROOT / "results" / "real_world_hybrid"
REPORTS_DIR = REPO_ROOT / "reports"

REQUIRED_HYBRID_TABLES = [
    "table_data_cleaning_audit.csv",
    "table_real_descriptives.csv",
    "table_real_correlations_7x7.csv",
    "table_real_cfa_fit.csv",
    "table_real_cfa_measurement.csv",
    "table_real_construct_reliability.csv",
    "table_real_htmt.csv",
    "table_real_sem_fit_comparison.csv",
    "table_real_pooled_sem_paths.csv",
    "table_real_cohort_sem_fit.csv",
    "table_real_multigroup_sem_paths.csv",
    "table_real_mediation_effects.csv",
    "table_leakage_and_cleaning_ablation.csv",
    "table_hybrid_framework_benchmark.csv",
    "table_hybrid_cohort_performance.csv",
    "table_xai_shap_importance.csv",
    "table_xai_nonlinear_boomerang_curve.csv",
]


def compute_sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    print("================================================================================")
    print(" STAGE 5 (REAL DATA): AUTOMATED VERIFICATION OF HYBRID ISCB-XAI FRAMEWORK")
    print("================================================================================")
    checks = []

    def record(name: str, passed: bool, detail: str) -> None:
        checks.append((name, passed, detail))
        status = "PASS" if passed else "FAIL"
        print(f"  [{status}] {name} — {detail}")

    # 1. Xác minh 3 tệp dữ liệu thực nghiệm gốc từ Zenodo/Kaggle & Mendeley Data tồn tại
    raw_files = [
        "zenodo_15579213_Final_Dataset.csv",
        "mendeley_59tp8sdgr8_v2_Working from home during COVID-19 crisis - Analysis.xlsx",
        "mendeley_d85b23hvpw_v2_Dataset.xlsx",
    ]
    missing_raw = [f for f in raw_files if not (EMP_DIR / f).exists()]
    record("real_empirical_source_files_present", len(missing_raw) == 0, f"missing={missing_raw}")

    # 2. Xác minh tệp dữ liệu thực nghiệm đã làm sạch và manifest
    clean_csv = REPO_ROOT / "data" / "real_clean_NL_zenodo15579213_EU_mendeley59tp8sdgr8_IN_mendeleyd85b23hvpw.csv"
    manifest_json = REPO_ROOT / "data" / "real_data_manifest.json"
    record("clean_real_dataset_and_manifest_exist", clean_csv.exists() and manifest_json.exists(), str(clean_csv.name))

    manifest = json.loads(manifest_json.read_text(encoding="utf-8"))
    actual_sha = compute_sha256(clean_csv)
    record("clean_real_dataset_sha256_matches_manifest", actual_sha == manifest["clean_csv_sha256"], f"SHA256={actual_sha[:16]}...")

    # 3. Xác minh cấu trúc dữ liệu sạch (N=761: NL=131, EU=254, IN=376; 0 missing; Likert 1..5; TOOL {0,1})
    df_clean = pd.read_csv(clean_csv)
    counts = df_clean["country"].value_counts().to_dict()
    record("clean_real_sample_size_761_across_3_cohorts", len(df_clean) == 761 and counts == {"IN": 376, "EU": 254, "NL": 131}, f"counts={counts}")

    item_cols = [f"{c}{i}" for c in ["NORM", "AWARE", "KNOW", "COMM", "ATT", "RESP"] for i in range(1, 5)]
    zero_na = int(df_clean[item_cols + ["TOOL", "REPORT"]].isna().sum().sum()) == 0
    likert_ok = bool(df_clean[item_cols + ["REPORT"]].isin([1, 2, 3, 4, 5]).all().all())
    tool_ok = bool(df_clean["TOOL"].isin([0, 1]).all())
    record("clean_real_zero_missing_and_valid_domains", zero_na and likert_ok and tool_ok, f"zero_na={zero_na}, likert_ok={likert_ok}, tool_ok={tool_ok}")

    # 4. Xác minh Harman's Single-Factor Common Method Bias < 50%
    harman_pct = float(manifest["harman_single_factor_variance_pct_clean"])
    record("harman_common_method_bias_below_50pct", harman_pct < 50.0, f"harman_variance={harman_pct:.2f}%")

    TABLE_SUBDIR = {
        "table_data_cleaning_audit.csv": "01_data_cleaning",
        "table_real_descriptives.csv": "02_cfa_and_descriptives",
        "table_real_correlations_7x7.csv": "02_cfa_and_descriptives",
        "table_real_cfa_fit.csv": "02_cfa_and_descriptives",
        "table_real_cfa_measurement.csv": "02_cfa_and_descriptives",
        "table_real_construct_reliability.csv": "02_cfa_and_descriptives",
        "table_real_htmt.csv": "02_cfa_and_descriptives",
        "table_real_sem_fit_comparison.csv": "03_sem_and_leakage",
        "table_real_pooled_sem_paths.csv": "03_sem_and_leakage",
        "table_real_cohort_sem_fit.csv": "03_sem_and_leakage",
        "table_real_multigroup_sem_paths.csv": "03_sem_and_leakage",
        "table_real_mediation_effects.csv": "03_sem_and_leakage",
        "table_leakage_and_cleaning_ablation.csv": "03_sem_and_leakage",
        "table_hybrid_framework_benchmark.csv": "04_hybrid_and_xai",
        "table_hybrid_cohort_performance.csv": "04_hybrid_and_xai",
        "table_xai_shap_importance.csv": "04_hybrid_and_xai",
        "table_xai_nonlinear_boomerang_curve.csv": "04_hybrid_and_xai",
    }
    def tpath(name: str) -> Path:
        return OUT_DIR / TABLE_SUBDIR[name] / name

    # 5. Xác minh đủ 17 bảng kết quả CSV của Khung Lai Thực nghiệm trong các thư mục con
    missing_tables = [t for t in REQUIRED_HYBRID_TABLES if not tpath(t).exists()]
    record("all_17_real_hybrid_tables_present", len(missing_tables) == 0, f"found={17 - len(missing_tables)}/17")

    # 6. Xác minh hiệu quả Finetune CFA & SEM (Hướng 1): CFI tăng và RMSEA giảm so với Baseline
    df_cfa_fit = pd.read_csv(tpath("table_real_cfa_fit.csv"))
    cfi_base = float(df_cfa_fit.loc[df_cfa_fit["group"].str.contains("BASELINE_CLEAN"), "cfi"].values[0])
    cfi_fine = float(df_cfa_fit.loc[df_cfa_fit["group"].str.contains("FINETUNED_CLEAN"), "cfi"].values[0])
    rmsea_base = float(df_cfa_fit.loc[df_cfa_fit["group"].str.contains("BASELINE_CLEAN"), "rmsea"].values[0])
    rmsea_fine = float(df_cfa_fit.loc[df_cfa_fit["group"].str.contains("FINETUNED_CLEAN"), "rmsea"].values[0])
    record("finetuned_cfa_improves_fit_over_baseline", cfi_fine > cfi_base and rmsea_fine < rmsea_base, f"CFI: {cfi_base:.4f} -> {cfi_fine:.4f}, RMSEA: {rmsea_base:.4f} -> {rmsea_fine:.4f}")

    # 7. Xác minh Ablation Rò rỉ dữ liệu & Làm sạch dữ liệu (Hướng 2)
    df_abl = pd.read_csv(tpath("table_leakage_and_cleaning_ablation.csv"))
    gap_leaky = float(df_abl.iloc[0]["leakage_overoptimism_gap"])
    gap_clean = float(df_abl.iloc[2]["leakage_overoptimism_gap"])
    r2_c2 = float(df_abl.iloc[1]["true_out_of_sample_r2"])
    r2_c3 = float(df_abl.iloc[2]["true_out_of_sample_r2"])
    record("zero_leakage_eliminates_overoptimism_and_finetuning_boosts_oos_r2", gap_leaky > 0.15 and gap_clean < 0.03 and r2_c3 > r2_c2 + 0.15, f"gap: {gap_leaky:.4f} -> {gap_clean:.4f}, oos_R2: {r2_c2:.4f} -> {r2_c3:.4f}")

    # 8. Xác minh Khung Lai ISCB-XAI (M7 - Hướng 3) vượt trội cả Baseline SEM (M1), Finetuned SEM (M2) và Standalone ML (M3-M6)
    df_bench = pd.read_csv(tpath("table_hybrid_framework_benchmark.csv"))
    r2_map = dict(zip(df_bench["model_id"], df_bench["oos_r2"]))
    rmse_map = dict(zip(df_bench["model_id"], df_bench["oos_rmse"]))
    m7_best = all(r2_map["M7"] > r2_map[f"M{i}"] for i in range(1, 7)) and all(rmse_map["M7"] < rmse_map[f"M{i}"] for i in range(1, 7))
    record("hybrid_iscb_xai_m7_outperforms_all_baselines_and_standalone_ml", m7_best, f"M1_R2={r2_map['M1']:.4f}, M2_R2={r2_map['M2']:.4f}, M5_R2={r2_map['M5']:.4f}, M7_R2={r2_map['M7']:.4f}")

    # 9. Xác minh mọi trường số trong 17 bảng CSV đều hữu hạn (không có NaN/Inf)
    non_finite = 0
    for tname in REQUIRED_HYBRID_TABLES:
        dft = pd.read_csv(tpath(tname))
        for col in dft.select_dtypes(include=["float", "int"]).columns:
            if not dft[col].apply(math.isfinite).all():
                non_finite += 1
    record("all_hybrid_tables_finite_no_nan_or_inf", non_finite == 0, f"non_finite_cols={non_finite}")

    # 10. Xác minh đối chiếu 3 mô hình bài báo qua 5 seeds và 5 biểu đồ đầu ra
    lit_csv = OUT_DIR / "05_literature_baselines_5seeds" / "table_literature_models_benchmark.csv"
    seed_csv = OUT_DIR / "05_literature_baselines_5seeds" / "table_multiseed_stability.csv"
    lit_ok = False
    lit_detail = "missing"
    if lit_csv.exists() and seed_csv.exists():
        df_lit = pd.read_csv(lit_csv)
        l_map = dict(zip(df_lit["model_id"], df_lit["r2_mean"]))
        l_auc = dict(zip(df_lit["model_id"], df_lit["auc_mean"]))
        lit_ok = (
            l_map["L5_Proposed_Hybrid"] > max(l_map["L1_PetricJust2025"], l_map["L2_Gan2024_RAT_HSM"], l_map["L3_Jalali2020_TPB"], l_map["L4_Finetuned_SEM"])
            and l_auc["L5_Proposed_Hybrid"] > max(l_auc["L1_PetricJust2025"], l_auc["L2_Gan2024_RAT_HSM"], l_auc["L3_Jalali2020_TPB"])
        )
        lit_detail = f"L1={l_map['L1_PetricJust2025']:.4f}, L2={l_map['L2_Gan2024_RAT_HSM']:.4f}, L3={l_map['L3_Jalali2020_TPB']:.4f}, L5={l_map['L5_Proposed_Hybrid']:.4f}"
    record("literature_5seed_benchmark_outperforms_all_3_paper_baselines", lit_ok, lit_detail)

    fig_dir = OUT_DIR / "06_figures"
    req_figs = [
        "fig0_data_pipeline_diagram.png",
        "fig0b_model_architecture_diagram.png",
        "fig1_data_cleaning_audit.png",
        "fig1b_cleaning_breakdown_and_likert.png",
        "fig2_cohort_distributions.png",
        "fig3_correlation_heatmap.png",
        "fig4_literature_benchmark_5seeds.png",
        "fig5_shap_and_boomerang.png",
        "fig_eda1_outliers_boxplot_scatter.png",
        "fig_eda2_distribution_skew_density.png",
        "fig_eda3_missing_and_duplicates.png",
        "fig_eda4_labels_and_categoricals.png",
    ]
    missing_figs = [fn for fn in req_figs if not (fig_dir / fn).exists()]
    record("all_12_final_figures_present", len(missing_figs) == 0, f"missing={missing_figs}")

    all_passed = all(p for _, p, _ in checks)
    print("================================================================================")
    print(f" HYBRID VERIFICATION SUMMARY: {sum(p for _, p, _ in checks)} / {len(checks)} checks PASSED")
    print("================================================================================")
    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(main())
