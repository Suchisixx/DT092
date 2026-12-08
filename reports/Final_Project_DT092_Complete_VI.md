# Mô hình Văn hóa An toàn Thông tin và Hành vi Báo cáo Phishing: Tính Tương đương Cấu trúc Xuyên Quốc gia và Khung Lai Đo lường Tâm lý – Học máy Giải thích được (ISCB-XAI) trên Dữ liệu Thực nghiệm

**Mã đề tài:** DT092  
**Bài báo nền tảng gốc:** Petrič, G., và Just, J. N. (2025). Information security culture and phishing-reporting model: structural equivalence across Germany, UK, and USA. Journal of Cybersecurity, 11(1), tyaf011. DOI: `10.1093/cybsec/tyaf011`  
**Tập dữ liệu thực nghiệm sạch:** `data/real_clean_NL_zenodo15579213_EU_mendeley59tp8sdgr8_IN_mendeleyd85b23hvpw.csv` (N = 761 từ 842 mẫu thô ban đầu)

---

## PHẦN I. GIỚI THIỆU

### 1. Khảo sát 5 bài báo liên quan trọng tâm và thống kê tóm tắt

Nghiên cứu này kế thừa trực tiếp từ bài báo gốc của Petrič và Just (2025) cùng 4 công trình khoa học trọng tâm về hành vi phishing, động lực báo cáo và văn hóa an toàn thông tin (ATTT):

| STT | Tác giả (Năm) | Tạp chí và DOI | Lý thuyết nền và Mô hình | Bối cảnh và Dữ liệu | Biến mục tiêu chính | Phát hiện cốt lõi |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **Jalali, Bruckes, Westmattelmann và Schewe (2020)** | JMIR (`10.2196/16775`) | **TPB (Thuyết hành vi có kế hoạch)** kết hợp Khối lượng công việc (Workload) | Nhân viên bệnh viện (Lĩnh vực y tế) | Ý định và hành vi click link phishing | Khối lượng công việc cao làm suy giảm khả năng xử lý cẩn trọng, khiến nhân viên vẫn click dù có thái độ và ý thức tốt. |
| **2** | **Gan, Lee và Liew (2024)** | Humanities and Social Sciences Communications (`10.1057/s41599-024-04083-1`) | **Cyber-Routine Activities Theory (RAT) và Heuristic-Systematic Model (HSM)** | Khảo sát hành vi người dùng trực tuyến | Khả năng bị lừa phishing và cách xử lý tin nhắn đáng ngờ | Phân biệt xử lý theo thói quen cảm tính (Heuristic) và xử lý hệ thống (Systematic) dưới tác động của nhận thức và kiến thức. |
| **3** | **Spicer và Nurse (2026)** | Computers and Security (`10.1016/j.cose.2026.105096`) | **Tổng quan tài liệu hệ thống (SLR)** | Tổng hợp đa nghiên cứu về khả năng dễ bị tổn thương trước phishing | Tính dễ bị tổn thương trước phishing | Chỉ ra sự phân mảnh thang đo, thiếu dữ liệu chuẩn hóa liên tổ chức và thiếu mô hình kết hợp yếu tố con người với ngữ cảnh công cụ. |
| **4** | **Burda, Allodi, Serebrenik và Zannone (2026)** | Information and Computer Security (`10.1108/ICS-02-2025-0037`) | Mô hình động lực báo cáo (Lợi ích cảm nhận, Chi phí thao tác, Tự tin bản thân, Công cụ) | Khảo sát nhân viên tổ chức sử dụng nút báo cáo phishing | Hành vi và động lực báo cáo phishing | Rào cản thao tác và chi phí nhận thức làm giảm báo cáo; công cụ báo cáo thuận tiện (`TOOL`) và phản hồi rõ ràng thúc đẩy hành động. |
| **5 (Bài báo gốc)** | **Petrič và Just (2025)** | Journal of Cybersecurity, 11(1), tyaf011 (`10.1093/cybsec/tyaf011`) | Schein Organizational Culture, KAB, TRA/TPB, Norms; **ISCB Multigroup SEM (WLSMV)** | N = 1.017 (Đức 306, Anh 205, Mỹ 506) | Tần suất báo cáo phishing (`REPORT`) | Chuẩn mực hỗ trợ (`NORM`) và Nhận thức (`AWARE`) dẫn dắt Thái độ (`ATT`) và Trách nhiệm (`RESP`); `COMM` có hiệu ứng Boomerang âm lên `ATT/RESP` nhưng dương trực tiếp lên `REPORT`; cấu trúc không tương đương hoàn toàn giữa 3 nước. |

**Tài liệu tham khảo thêm (Ngoài phạm vi thực nghiệm chính):**
- Analysis of Measuring Information Security Awareness for Employees at Institution XYZ — Rachmat Bayu Permadi và Kalamullah Ramli (2024), MALCOM. Liên kết: https://journal.irpi.or.id/index.php/malcom
- Expressing opinions about information security in an organization: the spiral of silence theory perspective — Gregor Petrič và Špela Orehek (2024/2025), Information and Computer Security, DOI: `10.1108/ICS-04-2024-0083`
- Organizational Culture and Resilience Must Work Together — The Business Continuity Institute (BCI, 2025). Liên kết: https://www.thebci.org/news/organizational-culture-and-resilience-must-work-together.html
- Structural Equivalence and International Conflict — Zeev Maoz, Ranan D. Kuperman, Lesley Terris và Ilan Talmud (2006), Journal of Conflict Resolution, DOI: `10.1177/0022002706291053`

---

### 2. Bảng khảo sát các bộ dữ liệu tham khảo

Vì các bài báo khảo sát nhân viên trong tổ chức thường hạn chế công bố dữ liệu thô để bảo vệ bảo mật doanh nghiệp và quyền riêng tư, đồ án đã khảo sát các kho dữ liệu mở quốc tế (Zenodo và Mendeley Data) lưu trữ tại `docs/02_datasets_and_provenance/raw_data/`:

| Nguồn, DOI | File thô gốc | Quốc gia, Bối cảnh | Cỡ mẫu | Biến đo lường chính | Ưu điểm | Nhược điểm và Quyết định |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Zenodo `10.5281/zenodo.15579213`** (Chính, NL) | `zenodo_15579213_Final_Dataset.csv` | Hà Lan (Nhân sự Hà Lan) | 161 lọc còn 131 | Phát hiện phishing, giao tiếp, áp lực và báo cáo | Có đủ biến giao tiếp, nhận thức, phát hiện và báo cáo | Cỡ mẫu nhỏ, có trả lời lặp, **Chọn và Làm sạch** |
| **Mendeley `10.17632/59tp8sdgr8.2`** (Chính, EU) | `mendeley_59tp8sdgr8_v2_Working from home during COVID-19 crisis - Analysis.xlsx` | 13 nước Châu Âu (WFH Workforce) | 264 lọc còn 254 | Văn hóa ATTT, nhận thức chính sách, thái độ, báo cáo | Đa quốc gia châu Âu, sát khung văn hóa tổ chức | Lệch thang điểm, cần quy đổi về Likert 1–5, **Chọn và Làm sạch** |
| **Mendeley `10.17632/d85b23hvpw.2`** (Chính, IN) | `mendeley_d85b23hvpw_v2_Dataset.xlsx` | Ấn Độ (Ngành tài chính) | 417 lọc còn 376 | Tuân thủ chính sách ATTT, chuẩn mực, kiến thức, trách nhiệm | Cỡ mẫu lớn, ngành tài chính nhạy cảm với phishing | Có ngoại lai đa biến và thiếu dữ liệu nhỏ, **Chọn và Làm sạch** |
| Mendeley `10.17632/c88wycrdzy.1` | `mendeley_c88wycrdzy_v1_Dataset.xlsx` | Khảo sát ATTT bổ trợ | Tham khảo | Nhận thức ATTT chung | Cấu trúc Likert sạch | Thiếu tách bạch `COMM` và `TOOL`, **Tham khảo** |
| Mendeley `10.17632/tb9nnp6c5f.1` | `mendeley_tb9nnp6c5f_v1_cybersecurity_fraud_combined_...` | An ninh mạng và gian lận | Tham khảo | Hành vi gian lận và an ninh mạng | Đa chiều | Không khớp 6 nhân tố ISCB, **Tham khảo** |
| Zenodo `10.5281/zenodo.18433623` | `zenodo_18433623_combined-data.xlsx` | Đức và Mỹ | Tham khảo | Khảo sát so sánh Đức và Mỹ | Song song 2 nước | Thiếu biến báo cáo phishing, **Tham khảo** |

---

## PHẦN II. HẠN CHẾ VÀ KHOẢNG TRỐNG CỦA CÁC NGHIÊN CỨU TRƯỚC

### 3. Khoảng trống trong các nghiên cứu trước
1. **Thiên lệch về hành vi bị lừa (Click) thay vì chủ động báo cáo:** Các nghiên cứu như Jalali và cộng sự (2020), Gan và cộng sự (2024) và tổng quan của Spicer và Nurse (2026) tập trung vào nguy cơ người dùng click link độc hại, trong khi hành vi chủ động báo cáo (Burda và cộng sự, 2026; Petrič và Just, 2025) còn ít được kiểm chứng đồng thời trên nhiều nguồn dữ liệu thực tế độc lập.
2. **Thiếu quy trình kiểm chứng ngoài mẫu và chống rò rỉ dữ liệu:** Phần lớn nghiên cứu trước chỉ đánh giá nội mẫu trên một tập khảo sát đơn lẻ (không công khai dữ liệu thô) và chưa áp dụng tách chuẩn hóa trong từng fold để loại bỏ hoàn toàn nguy cơ rò rỉ dữ liệu.

### 4. Hạn chế của các mô hình và phương pháp trong bài báo gốc
1. **Giả định tuyến tính cứng nhắc của SEM:** Mô hình SEM truyền thống không nắm bắt được quan hệ phi tuyến (như đường cong chữ U ngược của hiệu ứng Boomerang từ `COMM`) và tương tác bậc cao giữa văn hóa tổ chức với công cụ báo cáo (`TOOL`).
2. **Đánh giá nội mẫu (In-Sample) thiếu kiểm chứng Out-of-Sample:** Các bài báo gốc chủ yếu báo cáo chỉ số phù hợp nội mẫu (CFI, RMSEA, R² nội mẫu), chưa kiểm tra khả năng tổng quát hóa ngoài mẫu qua kiểm chứng chéo nhiều fold và nhiều hạt giống (multi-seed).

---

## PHẦN III. NỘI DUNG NGHIÊN CỨU VÀ THỰC NGHIỆM

### 1. Mục tiêu nghiên cứu
1. Xây dựng tập dữ liệu thực tế đa quốc gia sạch, đồng nhất thang đo và chống rò rỉ tuyệt đối từ 3 nguồn mở quốc tế (`NL`, `EU`, `IN`: 842 mẫu thô lọc còn 761 mẫu sạch).
2. Thiết kế kiến trúc lai **Hybrid ISCB-XAI** kết hợp sức mạnh giải thích nhân tố tiềm ẩn của mô hình SEM tinh chỉnh (kế thừa từ Petrič và Just, 2025) với các mô hình học máy phi tuyến hiện đại (Spline-GAM, GBDT Stacking) và SHAP.
3. Thực nghiệm đối chiếu trực tiếp trên cùng dữ liệu sạch qua **5-Fold Stratified CV và 5 Seeds** để chứng minh mô hình đề xuất vượt trội hơn cả bài báo gốc lẫn các mô hình lý thuyết từ Gan và cộng sự (2024), Jalali và cộng sự (2020).

---

### 2. Dữ liệu, Quy trình làm sạch và Trực quan hóa chứng minh dữ liệu sạch

Dữ liệu thực nghiệm được hợp nhất từ 3 nguồn độc lập (`NL`: 161 mẫu; `EU`: 264 mẫu; `IN`: 417 mẫu; Tổng thô = 842). Quy trình làm sạch tự động trong `01_clean_and_harmonize_real_data.py` thực hiện 5 bước:
1. Kiểm tra và loại bỏ bản ghi thiếu dữ liệu cốt lõi hoặc chứa mã lỗi thang đo (ví dụ giá trị Qualtrics `'6'` ngoài thang 1–5).
2. Loại bỏ phiếu trả lời lặp cẩu thả (straight-lining có `SD = 0` trên toàn bộ câu hỏi).
3. Lọc ngoại lai đa biến bằng khoảng cách Mahalanobis.
4. Quy đổi đồng nhất toàn bộ biến quan sát về thang Likert 1–5 và tách chuẩn hóa **chỉ khớp trên tập Train từng fold** (chống rò rỉ dữ liệu).
5. Kiểm định Common Method Bias (Harman's Single-Factor Test): phương sai trích nhân tố đơn đạt **27,17%** (nhỏ hơn rất nhiều so với ngưỡng 50%), khẳng định dữ liệu sạch và không bị thiên lệch phương pháp chung.

![Sơ đồ quy trình thu thập và làm sạch dữ liệu](file:///d:/Download/DT092_Phishing_Culture/results/real_world_hybrid/06_figures/fig0_data_pipeline_diagram.png)

![Kiểm toán làm sạch dữ liệu và Harman CMB](file:///d:/Download/DT092_Phishing_Culture/results/real_world_hybrid/06_figures/fig1_data_cleaning_audit.png)

![Chi tiết loại nhiễu đã lọc và phân bố REPORT sau làm sạch](file:///d:/Download/DT092_Phishing_Culture/results/real_world_hybrid/06_figures/fig1b_cleaning_breakdown_and_likert.png)

![Kiểm tra ngoại lai Box plot và Scatter Mahalanobis](file:///d:/Download/DT092_Phishing_Culture/results/real_world_hybrid/06_figures/fig_eda1_outliers_boxplot_scatter.png)

![Kiểm tra phân phối Histogram và KDE 7 biến](file:///d:/Download/DT092_Phishing_Culture/results/real_world_hybrid/06_figures/fig_eda2_distribution_skew_density.png)

![Kiểm tra dữ liệu thiếu, lỗi mã 6 và trùng lặp](file:///d:/Download/DT092_Phishing_Culture/results/real_world_hybrid/06_figures/fig_eda3_missing_and_duplicates.png)

![Kiểm tra định dạng nhãn và biến phân loại](file:///d:/Download/DT092_Phishing_Culture/results/real_world_hybrid/06_figures/fig_eda4_labels_and_categoricals.png)

Phân bố điểm trung bình và độ lệch chuẩn của 7 biến cốt lõi trên cả 3 cohort (`NL=131`, `EU=254`, `IN=376`) cho thấy biến thiên tự nhiên, không bị suy biến hay lệch cực đoan:

![Phân bố 7 biến sạch trên 3 Cohort](file:///d:/Download/DT092_Phishing_Culture/results/real_world_hybrid/06_figures/fig2_cohort_distributions.png)

Ma trận tương quan Pearson 7x7 trên tập dữ liệu sạch cho thấy `AWARE` (r = 0,47), `RESP` (r = 0,41), `NORM` (r = 0,24) và `COMM` (r = 0,24) đều tương quan thuận có ý nghĩa với `REPORT`:

![Ma trận tương quan 7x7 dữ liệu sạch](file:///d:/Download/DT092_Phishing_Culture/results/real_world_hybrid/06_figures/fig3_correlation_heatmap.png)

---

### 3. Kiến trúc mô hình đề xuất (Hybrid ISCB-XAI Framework)

![Sơ đồ kiến trúc mô hình 2 tầng Hybrid ISCB-XAI](file:///d:/Download/DT092_Phishing_Culture/results/real_world_hybrid/06_figures/fig0b_model_architecture_diagram.png)

Kiến trúc đề xuất gồm **2 tầng xử lý khép kín bên trong từng fold**:
- **Tầng 1 (Tầng biến tiềm ẩn tâm lý và SEM tinh chỉnh):**
  - Trích xuất điểm nhân tố tiềm ẩn Empirical Bayes (`NORM`, `AWARE`, `KNOW`, `COMM`, `ATT`, `RESP`) chỉ trên tập Train của fold.
  - Tinh chỉnh mô hình SEM bằng Modification Indices (MI) và hiệp phương sai sai số tương quan: chỉ số CFA `CFI` tăng từ **0,9101 lên 0,9233**, `RMSEA` giảm từ **0,0718 xuống 0,0678** (`table_real_cfa_fit.csv`); cấu trúc SEM tinh chỉnh đạt `CFI = 0,8785` (so với `0,8658` của mô hình cơ sở).
  - Tạo biến tương tác quy tâm trên tập Train (`COMM_TOOL`, `NORM_AWARE`, `ATT_RESP`, thành phần bậc hai `COMM_SQ`), giá trị dự báo cấu trúc giai đoạn 1 và phần dư cấu trúc (`zeta_ATT`, `zeta_RESP`), cùng hệ số dốc thích ứng theo cohort (`NL`, `EU`, `IN`).
- **Tầng 2 (Tầng học máy phi tuyến và Giải thích XAI):**
  - Kết hợp có trọng số 5 bộ ước lượng: `0,15 * Finetuned SEM + 0,20 * Spline-GAM + 0,25 * HistGradientBoosting + 0,20 * RandomForest + 0,20 * ExtraTrees`.
  - Lớp **SHAP Explainability** định lượng đóng góp cục bộ và phát hiện ngưỡng bão hòa phi tuyến.

---

### 4. Phương pháp thực hiện và luồng biến đổi dữ liệu

1. **Bước 1 (Đầu vào thô, N = 842):** Đọc 3 file nguồn từ `docs/02_datasets_and_provenance/raw_data/`, ánh xạ tên biến tương đương, lọc nhiễu còn **N = 761** (`data/real_clean_NL_...csv`).
2. **Bước 2 (Đo lường CFA và Bất biến):** Chạy `02_real_cfa_and_invariance.py` kiểm định độ tin cậy, HTMT và cấu trúc CFA trước/sau tinh chỉnh.
3. **Bước 3 (Kiểm định rò rỉ dữ liệu):** Chạy `03_finetuned_sem_and_leakage_ablation.py`. Khi không chống rò rỉ (Config 1), mô hình cho R² nội mẫu ảo là **0,5514** nhưng R² ngoài mẫu tụt xuống **0,3572** (độ lệch ảo `0,1942`). Sau khi làm sạch và khóa chống rò rỉ kết hợp tinh chỉnh SEM (Config 3), độ lệch giảm còn **0,0115** và R² ngoài mẫu thực tăng lên **0,5758**.
4. **Bước 4 (Huấn luyện Hybrid và đối chiếu 5 Seeds):** Chạy `04_hybrid_sem_ml_xai_framework.py` và `07_literature_baselines_and_multiseed.py` trên 5 hạt giống (`42, 101, 2026, 20261029, 777`).
5. **Bước 5 (Kiểm chứng tự động):** Chạy `05_verify_real_hybrid.py` xác minh toàn bộ bảng CSV và 5 biểu đồ đầu ra.

---

### 5. Phương pháp đánh giá và Kết quả thực nghiệm (Đối chiếu 3 mô hình bài báo và 5 Seeds)

Để đánh giá công bằng, toàn bộ mô hình được chạy trên **cùng dữ liệu sạch N = 761** với **5-Fold Stratified CV lặp lại trên 5 seeds** (`42, 101, 2026, 20261029, 777`). Các chỉ số đánh giá gồm: `OOS R²` (cao hơn là tốt hơn), `RMSE` và `MAE` (thấp hơn là tốt hơn), tương quan thứ bậc `Spearman rho`, `ROC-AUC` và `F1-Score` cho bài toán phân loại nhóm báo cáo tích cực (`REPORT >= 4`).

#### Bảng đối chiếu hiệu năng trung bình qua 5 Seeds (`table_literature_models_benchmark.csv`)

| Mô hình (N = 761, 5-Fold CV x 5 Seeds) | OOS R² (Mean ± SD) | RMSE (Mean ± SD) | MAE (Mean) | Spearman rho | ROC-AUC (Mean ± SD) | F1-Score | Cải thiện R² so với bài báo gốc |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1. Petrič và Just (2025) – ISCB Baseline (Bài báo gốc)** | 0,3539 ± 0,0082 | 0,5757 ± 0,0036 | 0,4645 | 0,5826 | 0,8969 ± 0,0038 | 0,9236 | 0,00% |
| **2. Gan, Lee và Liew (2024) – Cyber-RAT và HSM** | 0,3287 ± 0,0040 | 0,5869 ± 0,0017 | 0,4733 | 0,5548 | 0,8822 ± 0,0036 | 0,9205 | -7,13% |
| **3. Jalali và cộng sự (2020) – TPB cốt lõi** | 0,2627 ± 0,0022 | 0,6151 ± 0,0009 | 0,4980 | 0,4913 | 0,8892 ± 0,0021 | 0,9176 | -25,76% |
| **4. Finetuned Latent SEM (MI + Regularized)** | 0,6211 ± 0,0048 | 0,4409 ± 0,0028 | 0,3341 | 0,7398 | 0,9730 ± 0,0016 | 0,9700 | **+75,49%** |
| **5. Proposed Hybrid ISCB-XAI Framework (Đề xuất)** | **0,6607 ± 0,0063** | **0,4172 ± 0,0038** | **0,3075** | **0,7652** | **0,9770 ± 0,0019** | **0,9745** | **+86,70%** |

![So sánh hiệu năng 3 mô hình bài báo và mô hình đề xuất qua 5 seeds](file:///d:/Download/DT092_Phishing_Culture/results/real_world_hybrid/06_figures/fig4_literature_benchmark_5seeds.png)

**Nhận xét thực nghiệm:**
- Mô hình đề xuất **Hybrid ISCB-XAI** đạt `OOS R² = 0,6607` (vượt **+86,70%** so với baseline bài báo gốc Petrič và Just 2025 là `0,3539`, vượt xa Gan và cộng sự 2024 là `0,3287` và Jalali và cộng sự 2020 là `0,2627`).
- Độ lệch chuẩn qua 5 hạt giống rất nhỏ (`SD = 0,0063` với R² và `0,0019` với ROC-AUC), khẳng định mô hình ổn định cao và không phụ thuộc vào cách chia fold ngẫu nhiên.

---

### 6. Thảo luận

Phân tích SHAP trên mô hình đề xuất (`table_xai_shap_importance.csv` và `table_xai_nonlinear_boomerang_curve.csv`) làm sáng tỏ hai cơ chế thực tiễn quan trọng:
1. **Thứ bậc động lực thực tế:** Nhận thức chính sách (`AWARE`, 30,50% đóng góp SHAP), Ý thức trách nhiệm (`RESP`, 15,14%) và Công cụ báo cáo (`TOOL`, 13,91%) là 3 trụ cột quan trọng nhất thúc đẩy hành vi báo cáo phishing, giải thích vì sao mô hình TPB rút gọn (Jalali và cộng sự, 2020) bị hụt hiệu năng khi thiếu chuẩn mực và công cụ.
2. **Giải mã hiệu ứng Boomerang của Giao tiếp (`COMM`):** Đường cong phụ thuộc phi tuyến cho thấy khi cường độ truyền thông tăng từ mức 3,5 lên 4,0, thái độ (`ATT`) suy giảm từ 3,5302 xuống 3,4328 và mức báo cáo khi thiếu công cụ (`TOOL = 0`) giảm từ 4,2001 xuống 4,1155 do quá tải cảnh báo (Alert Fatigue). Tuy nhiên, khi doanh nghiệp trang bị nút/công cụ báo cáo (`TOOL = 1`), mức báo cáo kỳ vọng luôn duy trì ở ngưỡng cao (4,3940 đến 4,5534), giúp bù đắp phần nào hiệu ứng mệt mỏi truyền thông.

![SHAP Importance và Đường cong Boomerang của COMM](file:///d:/Download/DT092_Phishing_Culture/results/real_world_hybrid/06_figures/fig5_shap_and_boomerang.png)

---

### 7. Giới hạn của nghiên cứu

1. **Bản chất dữ liệu cắt ngang (Cross-sectional):** Dữ liệu được đo lường tại một thời điểm nên mô hình phản ánh cấu trúc liên kết và khả năng dự báo ngoài mẫu, chưa theo dõi biến thiên hành vi theo chuỗi thời gian dài hạn.
2. **Phạm vi biến theo khung lý thuyết hành vi:** Mô hình tập trung vào 6 nhân tố văn hóa ATTT và biến công cụ báo cáo (`TOOL`), chưa tích hợp thêm các tín hiệu kỹ thuật từ hệ thống email hoặc log SIEM của doanh nghiệp.

---

### 8. Kết luận

Đồ án **DT092** đã hoàn thành đầy đủ chu trình nghiên cứu thực nghiệm từ khảo sát 5 bài báo trọng tâm, làm sạch và chuẩn hóa dữ liệu thực tế đa quốc gia không rò rỉ (842 mẫu lọc còn 761 mẫu, Harman CMB = 27,17%), đến thiết kế và kiểm chứng kiến trúc lai **Hybrid ISCB-XAI**. Kết quả trên 5-Fold CV lặp lại qua 5 hạt giống chứng minh mô hình đề xuất đạt `OOS R² = 0,6607 ± 0,0063` và `ROC-AUC = 0,9770 ± 0,0019`, cải thiện **+86,70%** so với baseline tuyến tính của bài báo gốc Petrič và Just (2025) và vượt trội hoàn toàn các mô hình lý thuyết từ Gan và cộng sự (2024) và Jalali và cộng sự (2020), đồng thời cung cấp giải thích SHAP rõ ràng cho công tác quản trị an toàn thông tin doanh nghiệp.
