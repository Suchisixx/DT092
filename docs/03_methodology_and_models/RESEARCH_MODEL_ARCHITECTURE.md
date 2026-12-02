# Kiến Trúc Mô Hình Nghiên Cứu & Cải Tiến (Hybrid ISCB-XAI Framework)

Tài liệu này giải thích thiết kế kiến trúc mô hình cho bài cuối kỳ, làm rõ **những gì được giữ lại từ bài báo gốc**, **những cải tiến kỹ thuật mới**, và **lý do kiến trúc này khắc phục được các hạn chế đã khảo sát**.

---

## 1. Tổng Quan Kiến Trúc 2 Tầng (Two-Stage Psychometric-ML Architecture)

```text
[Dữ liệu sạch N=761: 24 items + TOOL + Cohort (NL, EU, IN)]
        │
        ▼ (Chia 5-Fold Cross-Validation phân tầng theo Cohort)
┌──────────────────────────────────────────────────────────────────────┐
│ TẦNG 1: PSYCHOMETRIC LATENT & FINETUNED SEM (Fit trên Train Fold)   │
│  • Chuẩn hóa fold-safe & trích xuất điểm nhân tố tiềm ẩn:           │
│    NORM, AWARE, COMM, KNOW, ATT, RESP                                │
│  • Hiệu chỉnh SEM bằng Modification Indices (MI) & Correlated        │
│    Disturbances (CFI cải thiện từ 0.8658 → 0.8785)                   │
└──────────────────────────────────────────────────────────────────────┘
        │ (Latent Scores + TOOL + COMM×TOOL + Cohort — Out-of-Fold)
        ▼
┌──────────────────────────────────────────────────────────────────────┐
│ TẦNG 2: NON-LINEAR HYBRID ENSEMBLE & XAI (Spline-GAM + GBDT + SHAP) │
│  • Explainable Spline-GAM: Bắt đường cong phi tuyến (Boomerang COMM)│
│  • GBDT Stacking (HistGB / Random Forest): Bắt tương tác bậc cao    │
│  • Meta-Learner Ridge/Stacking → Dự báo REPORT & Phân loại High-Risk│
│  • SHAP Explainability: Giải thích đóng góp cục bộ từng biến        │
└──────────────────────────────────────────────────────────────────────┘
```

---

## 2. So Sánh Trực Tiếp Với Bài Báo Gốc (*Petrič & Just, 2025*)

| Tiêu chí | Bài báo gốc (*Petrič & Just, 2025*) | Mô hình đề xuất (Hybrid ISCB-XAI) | Giá trị cải tiến |
| :--- | :--- | :--- | :--- |
| **Bản chất quan hệ** | Chỉ tuyến tính ($\beta \cdot X$) | Tuyến tính tiềm ẩn + Phi tuyến Spline-GAM + Cây tăng cường | Bắt được hiệu ứng bão hòa & đường cong *Boomerang* của `COMM` |
| **Tương tác biến** | Chỉ xét 1 cặp thủ công (`COMM × TOOL`) | Tự động học tương tác đa chiều giữa văn hóa, thái độ, trách nhiệm & công cụ | Không bỏ sót hiệu ứng cộng hưởng giữa `TOOL` và nhận thức |
| **Đánh giá & Chống rò rỉ** | In-sample trên toàn bộ mẫu | **5-Fold Cross-Validation × 5 Seeds** (fit hoàn toàn trong fold) | Đánh giá trung thực khả năng tổng quát hóa ngoài mẫu |
| **Hiệu năng dự báo (`OOS R²`)** | `0.3517` (M1 Baseline trên dữ liệu sạch) | `0.6602` (**+87.71%** cải thiện tương đối) | Vượt trội cả bài báo gốc lẫn các mô hình ML đứng riêng lẻ |
| **Khả năng giải thích** | Chỉ có $\beta$ toàn cục | Kết hợp ý nghĩa lý thuyết SEM + **SHAP Importance & Dependence Curves** | Vừa giữ được tính giải thích học thuật, vừa giải thích chi tiết từng ngưỡng |

---

## 3. Lộ Trình Thực Nghiệm Tiếp Theo Cho Bài Cuối Kỳ

Sau khi hoàn tất sắp xếp codebase này, bước triển khai bài cuối kỳ sẽ chạy thêm 2 module mới trong `scripts/03_final_real_world_hybrid/`:
1. `06_generate_final_visuals.py`: Tạo bộ biểu đồ chứng minh dữ liệu sạch (Missing/Outlier audit, phân bố 3 cohort, ma trận tương quan) và biểu đồ kết quả.
2. `07_literature_baselines_and_multiseed.py`: Chạy đối chiếu **3 mô hình lý thuyết từ các bài báo tham khảo** (*Petrič & Just 2025*, *Gan et al. 2024 RAT+HSM*, *Permadi & Ramli 2024 / Jalali et al. 2020 KAP-TPB*) với **Finetuned SEM** & **Hybrid ISCB-XAI** trên **5 seeds** để chứng minh độ ổn định và sự vượt trội tuyệt đối.
