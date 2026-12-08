"""
================================================================================
TỆP: scripts/03_final_real_world_hybrid/07_literature_baselines_and_multiseed.py
MỤC ĐÍCH:
  - Chạy thực nghiệm đối chiếu trực tiếp 3 mô hình lý thuyết từ 5 bài báo
    trọng tâm với Finetuned SEM và Proposed Hybrid ISCB-XAI trên cùng tập dữ liệu
    thực tế sạch (N = 761: NL=131, EU=254, IN=376).
  - Kiểm định độ ổn định đa hạt giống (5 seeds: 42, 101, 2026, 20261029, 777)
    với 5-Fold Stratified CV hoàn toàn chống rò rỉ dữ liệu.
================================================================================
"""

from __future__ import annotations

import importlib.util
from pathlib import Path
import sys
from typing import Dict, List

import numpy as np
import pandas as pd
from sklearn.ensemble import ExtraTreesRegressor, HistGradientBoostingRegressor, RandomForestRegressor
from sklearn.linear_model import LinearRegression, RidgeCV
from sklearn.model_selection import StratifiedKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import SplineTransformer, StandardScaler

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

REPO_ROOT = Path(__file__).resolve().parents[2]
DATA_CSV = REPO_ROOT / "data" / "real_clean_NL_zenodo15579213_EU_mendeley59tp8sdgr8_IN_mendeleyd85b23hvpw.csv"
OUT_DIR = REPO_ROOT / "results" / "real_world_hybrid" / "05_literature_baselines_5seeds"
OUT_DIR.mkdir(parents=True, exist_ok=True)

SEEDS = [42, 101, 2026, 20261029, 777]


def _load_hybrid_module():
    mod_path = Path(__file__).resolve().parent / "04_hybrid_sem_ml_xai_framework.py"
    spec = importlib.util.spec_from_file_location("hybrid_mod", str(mod_path))
    mod = importlib.util.module_from_spec(spec)
    assert spec is not None and spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def run_single_seed(df: pd.DataFrame, seed: int, hmod) -> List[Dict[str, object]]:
    skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=seed)
    strata = df["country"].astype(str) + "_" + (df["REPORT"] >= 4).astype(int).astype(str)
    folds = np.zeros(len(df), dtype=int)
    for k, (_, te_idx) in enumerate(skf.split(df, strata)):
        folds[te_idx] = k

    y_all = df["REPORT"].values.astype(float)
    model_keys = ["L1_PetricJust2025", "L2_Gan2024_RAT_HSM", "L3_Jalali2020_TPB", "L4_Finetuned_SEM", "L5_Proposed_Hybrid"]
    preds = {k: np.zeros(len(df), dtype=float) for k in model_keys}

    for fold in range(5):
        tr_mask = folds != fold
        te_mask = folds == fold
        df_tr = df.iloc[tr_mask].copy()
        df_te = df.iloc[te_mask].copy()
        y_tr = y_all[tr_mask]

        tr_hyb, te_hyb, _ = hmod.build_hybrid_feature_space(df_tr, df_te)

        # L1: Petric & Just (2025) ISCB Composite Path Baseline
        iscb_cols = ["NORM", "AWARE", "COMM", "KNOW", "ATT", "RESP", "TOOL", "COMM_TOOL"]
        sc1 = StandardScaler().fit(tr_hyb[iscb_cols])
        m1 = LinearRegression().fit(sc1.transform(tr_hyb[iscb_cols]), y_tr)
        preds["L1_PetricJust2025"][te_mask] = m1.predict(sc1.transform(te_hyb[iscb_cols]))

        # L2: Gan, Lee & Liew (2024) Cyber-RAT + HSM (AWARE, KNOW, TOOL, AWARE x TOOL)
        tr_l2 = tr_hyb[["AWARE", "KNOW", "TOOL"]].copy()
        te_l2 = te_hyb[["AWARE", "KNOW", "TOOL"]].copy()
        aw_m = float(tr_l2["AWARE"].mean())
        tl_m = float(tr_l2["TOOL"].mean())
        tr_l2["AWARE_TOOL"] = (tr_l2["AWARE"] - aw_m) * (tr_l2["TOOL"] - tl_m)
        te_l2["AWARE_TOOL"] = (te_l2["AWARE"] - aw_m) * (te_l2["TOOL"] - tl_m)
        sc2 = StandardScaler().fit(tr_l2)
        m2 = LinearRegression().fit(sc2.transform(tr_l2), y_tr)
        preds["L2_Gan2024_RAT_HSM"][te_mask] = m2.predict(sc2.transform(te_l2))

        # L3: Jalali et al. (2020) TPB Core (AWARE, KNOW -> ATT -> REPORT)
        tpb_cols = ["AWARE", "KNOW", "ATT"]
        sc3 = StandardScaler().fit(tr_hyb[tpb_cols])
        m3 = LinearRegression().fit(sc3.transform(tr_hyb[tpb_cols]), y_tr)
        preds["L3_Jalali2020_TPB"][te_mask] = m3.predict(sc3.transform(te_hyb[tpb_cols]))

        # L4: Finetuned Regularized Multigroup Latent SEM
        sem_finetuned_cols = [
            "NORM", "AWARE", "COMM", "KNOW", "ATT", "RESP", "TOOL",
            "COMM_TOOL", "NORM_AWARE", "ATT_RESP", "COMM_SQ",
            "COHORT_NL", "COHORT_EU",
            "NORM_x_NL", "AWARE_x_NL", "COMM_x_NL", "TOOL_x_NL",
            "NORM_x_EU", "AWARE_x_EU", "COMM_x_EU", "TOOL_x_EU",
        ]
        sc4 = StandardScaler().fit(tr_hyb[sem_finetuned_cols])
        m4 = RidgeCV(alphas=np.logspace(-2, 3, 40), cv=5).fit(sc4.transform(tr_hyb[sem_finetuned_cols]), y_tr)
        p_sem = m4.predict(sc4.transform(te_hyb[sem_finetuned_cols]))
        preds["L4_Finetuned_SEM"][te_mask] = p_sem

        # L5: Proposed Hybrid ISCB-XAI Framework
        gam_pipe = make_pipeline(
            StandardScaler(),
            SplineTransformer(n_knots=4, degree=2, include_bias=False),
            RidgeCV(alphas=np.logspace(-1, 3, 30), cv=5),
        )
        gam_pipe.fit(tr_hyb[sem_finetuned_cols], y_tr)
        p_gam = gam_pipe.predict(te_hyb[sem_finetuned_cols])

        all_hyb_cols = list(tr_hyb.columns)
        h_gbr = HistGradientBoostingRegressor(
            max_iter=180, learning_rate=0.035, max_depth=4, min_samples_leaf=10,
            l2_regularization=3.0, random_state=seed + fold,
        ).fit(tr_hyb[all_hyb_cols], y_tr)
        h_rf = RandomForestRegressor(
            n_estimators=300, max_depth=9, min_samples_leaf=3, max_features=0.45, random_state=seed + 100 + fold,
        ).fit(tr_hyb[all_hyb_cols], y_tr)
        h_et = ExtraTreesRegressor(
            n_estimators=300, max_depth=10, min_samples_leaf=3, max_features=0.5, random_state=seed + 200 + fold,
        ).fit(tr_hyb[all_hyb_cols], y_tr)

        preds["L5_Proposed_Hybrid"][te_mask] = (
            0.15 * p_sem
            + 0.20 * p_gam
            + 0.25 * h_gbr.predict(te_hyb[all_hyb_cols])
            + 0.20 * h_rf.predict(te_hyb[all_hyb_cols])
            + 0.20 * h_et.predict(te_hyb[all_hyb_cols])
        )

    rows = []
    for k in model_keys:
        m = hmod.evaluate_predictions(y_all, preds[k], folds)
        rows.append({"seed": seed, "model_id": k, **m})
    return rows


def main() -> None:
    print("=" * 80)
    print(" STAGE 7: LITERATURE BASELINES (5 CORE PAPERS) AND 5-SEED STABILITY")
    print("=" * 80)
    hmod = _load_hybrid_module()
    df = pd.read_csv(DATA_CSV)

    raw_runs: List[Dict[str, object]] = []
    for s in SEEDS:
        print(f"  Running 5-Fold CV for seed={s}...")
        raw_runs.extend(run_single_seed(df, s, hmod))

    df_raw = pd.DataFrame(raw_runs)
    df_raw.to_csv(OUT_DIR / "table_multiseed_stability.csv", index=False, encoding="utf-8")

    label_map = {
        "L1_PetricJust2025": "1. Petrič và Just (2025) - ISCB Baseline (Bài báo gốc)",
        "L2_Gan2024_RAT_HSM": "2. Gan, Lee và Liew (2024) - Cyber-RAT và HSM",
        "L3_Jalali2020_TPB": "3. Jalali và cộng sự (2020) - TPB cốt lõi",
        "L4_Finetuned_SEM": "4. Finetuned Latent SEM (MI + Regularization)",
        "L5_Proposed_Hybrid": "5. Proposed Hybrid ISCB-XAI Framework (Đề xuất)",
    }

    summary_rows = []
    base_r2_mean = float(df_raw[df_raw["model_id"] == "L1_PetricJust2025"]["oos_r2"].mean())
    for k, name in label_map.items():
        sub = df_raw[df_raw["model_id"] == k]
        r2_mean = float(sub["oos_r2"].mean())
        gain_pct = ((r2_mean - base_r2_mean) / max(abs(base_r2_mean), 1e-6)) * 100.0
        summary_rows.append({
            "model_id": k,
            "model_name": name,
            "r2_mean": round(r2_mean, 4),
            "r2_sd": round(float(sub["oos_r2"].std(ddof=1)), 4),
            "rmse_mean": round(float(sub["oos_rmse"].mean()), 4),
            "rmse_sd": round(float(sub["oos_rmse"].std(ddof=1)), 4),
            "mae_mean": round(float(sub["oos_mae"].mean()), 4),
            "spearman_mean": round(float(sub["spearman_rho"].mean()), 4),
            "auc_mean": round(float(sub["high_report_roc_auc"].mean()), 4),
            "auc_sd": round(float(sub["high_report_roc_auc"].std(ddof=1)), 4),
            "f1_mean": round(float(sub["high_report_f1"].mean()), 4),
            "gain_vs_petric2025_pct": round(gain_pct, 2),
        })

    df_sum = pd.DataFrame(summary_rows)
    df_sum.to_csv(OUT_DIR / "table_literature_models_benchmark.csv", index=False, encoding="utf-8")
    print("\n--- 5-SEED SUMMARY BENCHMARK ---")
    print(df_sum[["model_id", "r2_mean", "r2_sd", "rmse_mean", "auc_mean", "f1_mean", "gain_vs_petric2025_pct"]].to_string(index=False))


if __name__ == "__main__":
    main()
