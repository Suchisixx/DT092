# DT092: Văn hóa An toàn thông tin & Mô hình Báo cáo Phishing

Kế thừa và mở rộng từ bài báo gốc:
> Petrič, G., & Just, J. N. (2025). *Information security culture and phishing-reporting model: structural equivalence across Germany, UK, and USA.* Journal of Cybersecurity, 11(1), tyaf011. DOI: `10.1093/cybsec/tyaf011`

---

## Cấu trúc thư mục

```text
DT092_Phishing_Culture/
├── docs/                                  # Tài liệu, khảo sát bài báo, data gốc & giải thích mô hình
│   ├── 01_literature_review/              # Khảo sát 9 bài báo, khoảng trống & hướng dẫn kế thừa
│   ├── 02_datasets_and_provenance/        # Bảng khảo sát dữ liệu, mô tả biến & thư mục raw_data/
│   ├── 03_methodology_and_models/         # Kiến trúc Hybrid ISCB-XAI, giả định & hạn chế
│   └── 04_midterm_archive/                # Slide PPTX/PDF giữa kỳ & ghi chú đối chiếu
│
├── data/                                  # Dữ liệu sạch sẵn sàng đưa vào mô hình
│   ├── synthetic_PetricJust2025_multigroup.csv
│   └── real_clean_NL_zenodo15579213_EU_mendeley59tp8sdgr8_IN_mendeleyd85b23hvpw.csv
│
├── scripts/                               # Mã nguồn chia theo 3 giai đoạn đánh số rõ ràng
│   ├── 01_midterm_replication/            # Pipeline 00..05 tái lập mô hình trên dữ liệu tổng hợp
│   ├── 02_midterm_slides/                 # Sinh biểu đồ & xuất slide PPTX/PDF giữa kỳ
│   └── 03_final_real_world_hybrid/        # Pipeline 00..05 (+ 06, 07) trên dữ liệu thực tế sạch
│
├── results/                               # Bảng CSV, log & biểu đồ đầu ra
├── reports/                               # Báo cáo tổng hợp cuối cùng
└── tests/                                 # Bộ 120 bài kiểm thử E2E cho pipeline tái lập
```

---

## Hướng dẫn chạy nhanh (Quick Start)

1. **Tái lập giữa kỳ & Kiểm thử E2E (120/120 tests):**
   ```powershell
   .\.venv\Scripts\python.exe scripts/01_midterm_replication/00_run_pipeline.py
   .\.venv\Scripts\python.exe tests/run_e2e_tests.py
   ```

2. **Pipeline dữ liệu thực tế & Mô hình Hybrid ISCB-XAI (Cuối kỳ):**
   ```powershell
   .\.venv\Scripts\python.exe scripts/03_final_real_world_hybrid/00_run_hybrid_pipeline.py
   .\.venv\Scripts\python.exe scripts/03_final_real_world_hybrid/05_verify_real_hybrid.py
   ```
