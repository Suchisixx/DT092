# Khảo Sát Các Bộ Dữ Liệu Tham Khảo và Lý Do Lựa Chọn Dữ Liệu Sạch

Tài liệu này lập bảng khảo sát toàn bộ các bộ dữ liệu thực tế đã thu thập trong `docs/02_datasets_and_provenance/raw_data/`, giải thích quy ước đặt tên file theo nguồn và lý do chọn **3 bộ NL, EU và IN** (từ 842 mẫu thô lọc còn 761 mẫu sạch) làm dữ liệu thực nghiệm chính.

---

## 1. Quy Ước Đặt Tên File Dữ Liệu Theo Nguồn

Để nhìn vào tên file là biết ngay nguồn gốc dữ liệu:
- **Dữ liệu tổng hợp (giai đoạn giữa kỳ):** `data/synthetic_PetricJust2025_multigroup.csv` (sinh theo tham số công bố của Petrič và Just, 2025, `seed=20261029`).
- **Dữ liệu thực tế sạch (giai đoạn cuối kỳ):** `data/real_clean_NL_zenodo15579213_EU_mendeley59tp8sdgr8_IN_mendeleyd85b23hvpw.csv` (hợp nhất và làm sạch từ 3 nguồn Zenodo và Mendeley).
- **Dữ liệu thô gốc (chưa làm sạch):** Lưu nguyên bản tại `docs/02_datasets_and_provenance/raw_data/` với tiền tố `zenodo_<id>` và `mendeley_<id>`.

---

## 2. Bảng Khảo Sát Các Bộ Dữ Liệu Đã Tham Khảo

| Nguồn, DOI | File thô trong `raw_data/` | Quốc gia, Bối cảnh | Cỡ mẫu | Thang đo và Biến | Ưu điểm | Nhược điểm và Quyết định |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Zenodo [10.5281/zenodo.15579213](https://doi.org/10.5281/zenodo.15579213)** (Chính, NL) | `zenodo_15579213_Final_Dataset.csv` | Hà Lan (Nhân sự Hà Lan) | 161 lọc còn 131 | Phát hiện phishing, cường độ giao tiếp, áp lực và báo cáo | Có đủ biến giao tiếp, nhận thức, phát hiện và báo cáo phishing | Cỡ mẫu nhỏ, có trả lời lặp (straight-lining), **Chọn và Làm sạch** |
| **Mendeley [10.17632/59tp8sdgr8.2](https://doi.org/10.17632/59tp8sdgr8.2)** (Chính, EU) | `mendeley_59tp8sdgr8_v2_Working from home during COVID-19 crisis - Analysis.xlsx` | 13 nước Châu Âu (Nhân sự làm việc từ xa) | 264 lọc còn 254 | Văn hóa ATTT, nhận thức chính sách, thái độ, báo cáo sự cố | Đa quốc gia châu Âu, sát khung văn hóa ATTT tổ chức | Cần quy đổi thang đo đồng nhất về Likert 1 đến 5, **Chọn và Làm sạch** |
| **Mendeley [10.17632/d85b23hvpw.2](https://doi.org/10.17632/d85b23hvpw.2)** (Chính, IN) | `mendeley_d85b23hvpw_v2_Dataset.xlsx` | Ấn Độ (Ngành tài chính) | 417 lọc còn 376 | Tuân thủ chính sách ATTT, chuẩn mực, kiến thức, trách nhiệm, hành vi | Cỡ mẫu lớn, ngành tài chính nhạy cảm với phishing | Có giá trị ngoại lai đa biến và thiếu dữ liệu nhỏ, **Chọn và Làm sạch** |
| Mendeley [10.17632/c88wycrdzy.1](https://doi.org/10.17632/c88wycrdzy.1) | `mendeley_c88wycrdzy_v1_Dataset.xlsx` | Khảo sát ATTT bổ trợ | Tham khảo | Biến nhận thức chung | Cấu trúc Likert sạch | Thiếu tách bạch `COMM` và `TOOL`, **Tham khảo đối chiếu** |
| Mendeley [10.17632/tb9nnp6c5f.1](https://doi.org/10.17632/tb9nnp6c5f.1) | `mendeley_tb9nnp6c5f_v1_cybersecurity_fraud_combined_...` | An ninh mạng và gian lận | Tham khảo | Hành vi an ninh mạng và gian lận | Dữ liệu thực tế đa chiều | Không khớp cấu trúc 6 nhân tố ISCB, **Tham khảo đối chiếu** |
| Zenodo [10.5281/zenodo.18433623](https://doi.org/10.5281/zenodo.18433623) | `zenodo_18433623_combined-data.xlsx` (`german-data`, `US-survey-data`) | Đức và Mỹ | Tham khảo | Khảo sát so sánh Đức và Mỹ | Song song 2 nước lớn | Thiếu biến báo cáo phishing đặc thù, **Tham khảo đối chiếu** |
| Zenodo [17014954](https://doi.org/10.5281/zenodo.17014954), [21274749](https://doi.org/10.5281/zenodo.21274749), [7924683](https://doi.org/10.5281/zenodo.7924683) | `zenodo_17014954_Archive.zip`, `zenodo_21274749_*`, `zenodo_7924683_*` | Đa ngành, Delphi | Tham khảo | Likert và hồi quy | Tốt cho kiểm tra cấu trúc thang đo | Không đủ cả 7 cộng 1 biến ISCB, **Tham khảo đối chiếu** |

---

## 3. Quy Trình Làm Sạch và Chống Rò Rỉ Dữ Liệu (842 mẫu lọc còn 761)

1. **Kiểm tra thiếu dữ liệu (Missingness):** Loại bỏ bản ghi thiếu quá ngưỡng ở các biến cốt lõi.
2. **Loại trả lời lặp (Straight-lining `SD = 0`):** Loại các phiếu trả lời chọn cùng một đáp án cho toàn bộ câu hỏi.
3. **Lọc ngoại lai đa biến (Khoảng cách Mahalanobis):** Loại bỏ các điểm dị biệt cực đoan làm méo ma trận hiệp phương sai CFA và SEM.
4. **Quy đổi thang đo đồng nhất (Likert 1 đến 5) và Chống rò rỉ (Fold-safe):** Mọi bước chuẩn hóa Z-score và trích xuất điểm nhân tố tiềm ẩn đều khớp (fit) **chỉ trên tập Train của từng fold**, tuyệt đối không dùng thông tin tập Test.
5. **Kiểm định Common Method Bias (Harman's Single-Factor Test):** Phương sai trích nhân tố đơn đạt 27,17% (nhỏ hơn ngưỡng 50%), chứng minh không bị thiên lệch phương pháp chung nghiêm trọng.
