"""
MỤC ĐÍCH:
  - Trình điều phối thực thi 5 giai đoạn của Khung Lai Thực nghiệm
    ISCB-XAI (Real-World Empirical Data + Zero-Leakage + Finetuned SEM + Hybrid ML/XAI).
"""

from __future__ import annotations

import os
from pathlib import Path
import subprocess
import sys
import time

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

REPO_ROOT = Path(__file__).resolve().parents[2]
VENV_SITE = REPO_ROOT / ".venv" / "Lib" / "site-packages"

STEPS = [
    ("Stage 1: Real Data Harmonization & Sanitization (Kaggle/Zenodo/Mendeley)", ["scripts/03_final_real_world_hybrid/01_clean_and_harmonize_real_data.py"]),
    ("Stage 2: Real Data CFA, Reliability, HTMT & Descriptives", ["scripts/03_final_real_world_hybrid/02_real_cfa_and_invariance.py"]),
    ("Stage 3: Finetuned SEM, Multigroup Wald & Data Leakage Ablation", ["scripts/03_final_real_world_hybrid/03_finetuned_sem_and_leakage_ablation.py"]),
    ("Stage 4: Hybrid ISCB-XAI Framework Benchmark & Exact SHAP Explainability", ["scripts/03_final_real_world_hybrid/04_hybrid_sem_ml_xai_framework.py"]),
    ("Stage 5: 3 Literature Baselines (5 Core Papers) & 5-Seed Stability", ["scripts/03_final_real_world_hybrid/07_literature_baselines_and_multiseed.py"]),
    ("Stage 6: Generate Clean Data & Benchmark Figures (300 DPI)", ["scripts/03_final_real_world_hybrid/06_generate_final_visuals.py"]),
    ("Stage 7: Automated Verification of Real-World Hybrid Framework", ["scripts/03_final_real_world_hybrid/05_verify_real_hybrid.py"]),
]


def main() -> int:
    env = os.environ.copy()
    if VENV_SITE.exists():
        existing = env.get("PYTHONPATH", "")
        env["PYTHONPATH"] = f"{VENV_SITE}{os.pathsep}{existing}" if existing else str(VENV_SITE)
    env["PYTHONIOENCODING"] = "utf-8"

    print("================================================================================")
    print(" DT092 REAL-WORLD EMPIRICAL HYBRID ISCB-XAI FRAMEWORK — FULL EXECUTION")
    print("================================================================================")
    t0 = time.perf_counter()
    for label, cmd in STEPS:
        st0 = time.perf_counter()
        print(f"\n>>> Running {label}...")
        res = subprocess.run([sys.executable, *cmd], cwd=str(REPO_ROOT), env=env, text=True)
        dt = time.perf_counter() - st0
        if res.returncode != 0:
            print(f"[FAIL] {label} exited with code {res.returncode} after {dt:.2f}s")
            return res.returncode
        print(f"[OK] {label} completed in {dt:.2f}s")

    total_dt = time.perf_counter() - t0
    print("\n================================================================================")
    print(f" ALL 5 REAL-WORLD HYBRID PIPELINE STAGES SUCCEEDED IN {total_dt:.2f}s")
    print("================================================================================")
    return 0


if __name__ == "__main__":
    sys.exit(main())
