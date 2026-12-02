# Khảo Sát Các Bộ Dữ Liệu Tham Khảo & Lý Do Lựa Chọn Dữ Liệu Sạch

Tài liệu này lập bảng khảo sát toàn bộ các bộ dữ liệu thực tế đã thu thập trong `docs/02_datasets_and_provenance/raw_data/`, giải thích quy ước đặt tên file theo nguồn và lý do chọn **3 bộ `NL + EU + IN`** ($N_{\text{raw}}=842 \to N_{\text{clean}}=761$) làm dữ liệu thực nghiệm chính.

---

## 1. Quy Ước Đặt Tên File Dữ Liệu Theo Nguồn

Để nhìn vào tên file là biết ngay nguồn gốc dữ liệu:
- **Dữ liệu tổng hợp (giai đoạn giữa kỳ):** `data/synthetic_PetricJust2025_multigroup.csv` (sinh theo tham số công bố của Petrič & Just, 2025, `seed=20261029`).
- **Dữ liệu thực tế sạch (giai đoạn cuối kỳ):** `data/real_clean_NL_zenodo15579213_EU_mendeley59tp8sdgr8_IN_mendeleyd85b23hvpw.csv` (hợp nhất và làm sạch từ 3 nguồn Zenodo & Mendeley).
- **Dữ liệu thô gốc (chưa làm sạch):** Lưu nguyên bản tại `docs/02_datasets_and_provenance/raw_data/` với tiền tố `zenodo_<id>_*` và `mendeley_<id>_*`.

---

## 2. Bảng Khảo Sát Các Bộ Dữ Liệu Đã Tham Khảo

| Nguồn / DOI | File thô trong `raw_data/` | Quốc gia / Bối cảnh | Cỡ mẫu | Thang đo & Biến | Ưu điểm | Nhược điểm / Quyết định |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Zenodo `10.5281/zenodo.15579213`** *(Chính - NL)* | `zenodo_15579213_Final_Dataset.csv` | Hà Lan (Dutch Workforce) | $161 \to 131$ | Phishing detection, communication intensity, stress, reporting | Có đủ biến giao tiếp, nhận thức, phát hiện & báo cáo phishing | Cỡ mẫu nhỏ, có straight-lining → **CHỌN & LÀM SẠCH** |
| **Mendeley `10.17632/59tp8sdgr8.2`** *(Chính - EU)* | `mendeley_59tp8sdgr8_v2_Working from home during COVID-19 crisis - Analysis.xlsx` | 13 nước Châu Âu (WFH Workforce) | $264 \to 254$ | Văn hóa ATTT, nhận thức chính sách, thái độ, báo cáo sự cố | Đa quốc gia châu Âu, sát khung văn hóa ATTT tổ chức | Cần quy đổi thang đo đồng nhất về Likert 1–5 → **CHỌN & LÀM SẠCH** |
| **Mendeley `10.17632/d85b23hvpw.2`** *(Chính - IN)* | `mendeley_d85b23hvpw_v2_Dataset.xlsx` | Ấn Độ (Financial Sector) | $417 \to 376$ | Tuân thủ chính sách ATTT, chuẩn mực, kiến thức, trách nhiệm, hành vi | Cỡ mẫu lớn, ngành tài chính nhạy cảm với phishing | Có giá trị ngoại lai đa biến & missing nhỏ → **CHỌN & LÀM SẠCH** |
| Mendeley `10.17632/c88wycrdzy.1` | `mendeley_c88wycrdzy_v1_Dataset.xlsx` | Khảo sát ATTT bổ trợ | Tham khảo | Biến nhận thức chung | Cấu trúc Likert sạch | Thiếu tách bạch `COMM` & `TOOL` → **Tham khảo đối chiếu** |
| Mendeley `10.17632/tb9nnp6c5f.1` | `mendeley_tb9nnp6c5f_v1_cybersecurity_fraud_combined_...` | An ninh mạng & gian lận | Tham khảo | Fraud/cyber behavior | Dữ liệu thực tế đa chiều | Không khớp cấu trúc 6 nhân tố ISCB → **Tham khảo đối chiếu** |
| Zenodo `10.5281/zenodo.18433623` | `zenodo_18433623_combined-data.xlsx` (`german-data`, `US-survey-data`) | Đức & Mỹ | Tham khảo | Khảo sát so sánh DE vs US | Song song 2 nước lớn | Thiếu biến báo cáo phishing đặc thù → **Tham khảo đối chiếu** |
| Zenodo `10.5281/zenodo.17014954` & `21274749` & `7924683` | `zenodo_17014954_Archive.zip`, `zenodo_21274749_*`, `zenodo_7924683_*` | Đa ngành / Delphi | Tham khảo | Likert & hồi quy | Tốt cho kiểm tra cấu trúc thang đo | Không đủ cả 7+1 biến ISCB → **Tham khảo đối chiếu** |

---

## 3. Quy Trình Làm Sạch & Chống Rò Rỉ Dữ Liệu (`842 → 761`)

1. **Kiểm tra thiếu dữ liệu (Missingness):** Loại bỏ bản ghi thiếu quá ngưỡng ở các item cốt lõi.
2. **Loại Straight-lining (`SD = 0`):** Loại các phiếu trả lời chọn cùng 1 đáp án cho toàn bộ câu hỏi.
3. **Lọc ngoại lai đa biến (Mahalanobis Distance):** Loại bỏ các điểm dị biệt cực đoan làm méo ma trận hiệp phương sai CFA/SEM.
4. **Quy đổi thang đo đồng nhất (Likert 1–5) & Chống rò rỉ (Fold-safe):** Mọi bước chuẩn hóa Z-score và trích xuất điểm nhân tố tiềm ẩn đều khớp (`fit`) **chỉ trên tập Train của từng fold**, tuyệt đối không dùng thông tin tập Test.
5. **Kiểm định Common Method Bias (Harman's Single-Factor Test):** Phương sai trích nhân tố đơn đạt `27.17% < 50%`, chứng minh không bị thiên lệch phương pháp chung nghiêm trọng.
