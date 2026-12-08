# Từ Giải Pháp Đến Thiết Kế Kiến Trúc Mô Hình (Hybrid ISCB-XAI)

Sau khi đã xác định 4 nhóm giải pháp từ các hạn chế ở tài liệu [[03.3a Từ Hạn chế đến Giải pháp]], tài liệu này trình bày **cách lắp ghép các giải pháp đó thành Kiến trúc Lai 2 Tầng hoàn chỉnh (Hybrid ISCB-XAI Framework)** và đối chứng với các bài báo tham khảo.

---

## 1. Thiết Kế Kiến Trúc Lai 2 Tầng (Tổng Thể)

Để vừa giữ được nền tảng lý thuyết tâm lý – hành vi, vừa đạt độ chính xác cao và chống rò rỉ dữ liệu, mô hình được chia thành **2 tầng nối tiếp** nằm hoàn toàn bên trong vòng lặp **5-Fold Stratified CV × 5 Seeds**:

### Đầu vào (Input)
Từ bộ dữ liệu sạch `N = 761` (`NL = 131`, `EU = 254`, `IN = 376`):
- **4 biến văn hóa ATTT:** `NORM` (Chuẩn mực), `AWARE` (Nhận thức), `KNOW` (Kiến thức), `COMM` (Giao tiếp).
- **2 biến trung gian tâm lý:** `ATT` (Thái độ), `RESP` (Ý thức trách nhiệm).
- **Công cụ & Ngữ cảnh:** `TOOL` (có nút báo cáo phishing: 0/1) và `Cohort` (`NL, EU, IN`).
- **Biến mục tiêu:** `REPORT` (hành vi chủ động báo cáo email phishing).

---

### Tầng 1: Kế thừa và Tinh chỉnh SEM (Fit chỉ trên tập Train của từng Fold)
Đóng vai trò "bộ lọc lý thuyết và khử nhiễu đo lường", giải quyết hạn chế cấu trúc cứng và rò rỉ dữ liệu:

1. **Trích xuất điểm nhân tố tiềm ẩn (Empirical Bayes Out-of-Fold):** Tính trọng số từng câu hỏi trên tập Train để tổng hợp thành 6 điểm nhân tố sạch nhiễu (`NORM, AWARE, KNOW, COMM, ATT, RESP`).
2. **Tinh chỉnh cấu trúc SEM (Modification Indices):**
   - Mở 3 đường tác động trực tiếp (`NORM, AWARE, COMM -> REPORT`).
   - Nối tương quan phần dư giữa 2 biến trung gian (`ATT ~~ RESP`) và `+10` cặp sai số nội khối (`CFI: 0,9101 -> 0,9233`; `RMSEA: 0,0718 -> 0,0678`).
3. **Tách dự báo trung gian và phần dư cấu trúc:**
   - Ước lượng `ATT_hat_SEM` và `RESP_hat_SEM` từ 4 biến đầu vào + `Cohort` trên tập Train.
   - Giữ lại **phần dư cấu trúc** (`zeta_ATT`, `zeta_RESP`) — phần thông tin thực tế mà đường thẳng SEM chưa giải thích hết — để chuyển sang Tầng 2.
4. **Tạo đặc trưng tương tác & phi tuyến (quy tâm chỉ trên Train):**
   - Kế thừa `COMM x TOOL` (điều tiết giữa giao tiếp và công cụ).
   - Mở rộng thêm **`COMM_SQ`** (bình phương `COMM` sau quy tâm) để bắt hiệu ứng Boomerang, cùng `NORM_AWARE`, `ATT_RESP` và độ dốc theo từng quốc gia (`_x_NL`, `_x_EU`, `_x_IN`).

---

### Tầng 2: Nâng cấp Học máy Phi tuyến (Meta Stack) và Giải thích XAI
Đóng vai trò "hội đồng 5 mô hình", giải quyết hạn chế tuyến tính và thiếu giải thích cục bộ:

1. **Meta Stack 5 mô hình cơ sở (`Σ w·ŷ`):**
   - **`Finetuned SEM` (trọng số `0,15`):** Giữ mỏ neo lý thuyết tuyến tính ổn định.
   - **`Spline-GAM` (trọng số `0,20`):** Chuyên bắt các đường cong trơn và điểm uốn (như ngưỡng đảo chiều của `COMM`).
   - **`HistGradientBoosting` (trọng số `0,25`):** Học mạnh các ngưỡng cắt và tương tác đa chiều phức tạp.
   - **`Random Forest` (`0,20`) và `ExtraTrees` (`0,20`):** Tăng độ vững, giảm phương sai trên không gian nhiều đặc trưng tương tác.
2. **Đầu ra dự báo `REPORT` (Zero-Leakage 5 Seeds):**
   - Đạt **`OOS R² = 0,6607 ± 0,0063`**, **`ROC-AUC = 0,9770`**, **`F1 = 0,9745`** (cải thiện **`+86,70%`** so với mô hình gốc).
   - Khoảng cách ảo Train–Test (`gap`) giảm từ `0,1942` xuống chỉ còn `0,0115`.
3. **Nhánh giải thích SHAP (Local & Global XAI):**
   - Đo mức đóng góp thực tế của từng yếu tố trên từng nhân viên và từng quốc gia.
   - Kết quả Top 3 đóng góp lớn nhất: **`AWARE` (`30,5%`)**, **`RESP` (`15,1%`)**, **`TOOL` (`13,9%`)**, kèm điểm uốn Boomerang của **`COMM`**.

---

## 2. Kế Thừa và Đối Chứng Với Các Bài Báo Tham Khảo

Khi chạy đối chứng trực tiếp trên cùng bộ dữ liệu sạch `N = 761` qua 5-Fold CV × 5 Seeds:

| Mô hình đối chứng | Kế thừa / Ý tưởng cốt lõi | OOS R² (5 Seeds) | Đánh giá khi so với Hybrid ISCB-XAI |
| :--- | :--- | :---: | :--- |
| **L3: Jalali et al. (2020)** *(TPB cốt lõi)* | Trục `AWARE, KNOW -> ATT -> REPORT` | `0,2627` | Quá hẹp vì thiếu chuẩn mực (`NORM`), giao tiếp (`COMM`), trách nhiệm (`RESP`) và `TOOL`. |
| **L2: Gan, Lee & Liew (2024)** *(Cyber-RAT + HSM)* | Kết hợp nhận thức, kiến thức với công cụ (`AWARE, KNOW, TOOL, AWARE x TOOL`) | `0,3287` | Nắm được tương tác tình huống với `TOOL`, nhưng thiếu chiều sâu văn hóa và quan hệ phi tuyến. |
| **L1: Petrič & Just (2025)** *(Bài báo gốc ISCB)* | Đầy đủ 6 biến văn hóa–tâm lý, `TOOL` và `COMM x TOOL` | `0,3539` | Khung lý thuyết đầy đủ nhất nhưng bị kìm hãm bởi giả định tuyến tính và cấu trúc SEM cứng. |
| **L5: Hybrid ISCB-XAI (Đề xuất)** | Hợp nhất **Tầng 1 (SEM Tinh chỉnh)** + **Tầng 2 (Meta Stack 5 mô hình + Cohort + `COMM_SQ` + SHAP)** | **`0,6607`** *(± 0,0063)* | Vượt trội cả 3 mô hình gốc/tham khảo và các mô hình ML đứng lẻ (`M5 = 0,5573`). |

*(Ngoài ra, nghiên cứu còn kế thừa góc nhìn từ **Burda et al., 2026** về giảm ma sát thao tác nhờ công cụ báo cáo `TOOL`, và **Spicer & Nurse, 2026** về chuẩn hóa thang đo đa nguồn trước khi gộp `NL, EU, IN`.)*

---

## 3. Sơ Đồ và Mã Nguồn Liên Quan

- **Sơ đồ Kiến trúc Lai 2 Tầng:** `results/real_world_hybrid/06_figures/fig0b_model_architecture_diagram.png`
- **Sơ đồ Kiến trúc SEM Tinh chỉnh (Tầng 1):** `results/real_world_hybrid/06_figures/fig0c_finetuned_sem_architecture.png`
- **Mã nguồn thực nghiệm và kiểm định tự động:**
  - `scripts/03_final_real_world_hybrid/03_finetuned_sem_and_leakage_ablation.py`
  - `scripts/03_final_real_world_hybrid/04_hybrid_sem_ml_xai_framework.py`
  - `scripts/03_final_real_world_hybrid/07_literature_baselines_and_multiseed.py`
  - `scripts/03_final_real_world_hybrid/05_verify_real_hybrid.py` (**13/13 checks PASS**)
