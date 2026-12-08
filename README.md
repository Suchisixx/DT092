# DT092: Văn hóa An toàn thông tin và Mô hình Báo cáo Phishing

Repository nghiên cứu và thực nghiệm cho đề tài **DT092**, kế thừa và mở rộng từ bài báo gốc:
> Petrič, G., và Just, J. N. (2025). Information security culture and phishing-reporting model: structural equivalence across Germany, UK, and USA. Journal of Cybersecurity, 11(1), tyaf011. DOI: `10.1093/cybsec/tyaf011`

---

## Cấu trúc thư mục

```text
DT092_Phishing_Culture/
├── docs/                                  # Tài liệu, khảo sát bài báo, data gốc và giải thích mô hình
│   ├── 01_literature_review/              # Khảo sát 7+2 bài báo, khoảng trống và hướng dẫn kế thừa
│   ├── 02_datasets_and_provenance/        # Bảng khảo sát dữ liệu, mô tả biến và thư mục raw_data/
│   ├── 03_methodology_and_models/         # Kiến trúc Hybrid ISCB-XAI, giả định và hạn chế
│   └── 04_midterm_archive/                # Slide PPTX/PDF giữa kỳ và ghi chú đối chiếu
│
├── data/                                  # Dữ liệu sạch sẵn sàng đưa vào mô hình
│   ├── synthetic_PetricJust2025_multigroup.csv
│   └── real_clean_NL_zenodo15579213_EU_mendeley59tp8sdgr8_IN_mendeleyd85b23hvpw.csv
│
├── scripts/                               # Mã nguồn chia theo 3 giai đoạn đánh số rõ ràng
│   ├── 01_midterm_replication/            # Pipeline 00..05 tái lập mô hình trên dữ liệu tổng hợp
│   ├── 02_midterm_slides/                 # Sinh biểu đồ và xuất slide PPTX/PDF giữa kỳ
│   └── 03_final_real_world_hybrid/        # Pipeline 00..05 trên dữ liệu thực tế sạch
│
├── results/                               # Bảng CSV, log và biểu đồ đầu ra
├── reports/                               # Báo cáo tổng hợp cuối cùng
└── tests/                                 # Bộ 120 bài kiểm thử E2E cho pipeline tái lập
```

---

## Hướng dẫn chạy nhanh

1. **Tái lập giữa kỳ và Kiểm thử E2E (120/120 tests):**
   ```powershell
   .\.venv\Scripts\python.exe scripts/01_midterm_replication/00_run_pipeline.py
   .\.venv\Scripts\python.exe tests/run_e2e_tests.py
   ```

2. **Pipeline dữ liệu thực tế và Mô hình Hybrid ISCB-XAI (Cuối kỳ):**
   ```powershell
   .\.venv\Scripts\python.exe scripts/03_final_real_world_hybrid/00_run_hybrid_pipeline.py
   .\.venv\Scripts\python.exe scripts/03_final_real_world_hybrid/05_verify_real_hybrid.py
   ```
