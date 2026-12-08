# Phương Pháp Luận và Các Giả Định Kỹ Thuật (Methodology and Assumptions)

Tài liệu này mô tả chi tiết cơ sở toán học, quy trình ước lượng CFA và SEM đa nhóm, kiểm định bất biến đo lường, và kiểm định độ bền trong pipeline DT092 (đối chiếu với Petrič và Just, 2025).

---

## 1. Tổng Quan Quy Trình Thực Nghiệm
Pipeline được triển khai bằng Python (`semopy`, `statsmodels`, `scipy`) trên tập dữ liệu đa nhóm N = 1.017 (Germany = 306, UK = 205, USA = 506):
1. **Tiền xử lý và Mô tả:** Đảo chiều 5 biến mã hóa ngược `{KNOW3, AWARE3, NORM3, ATT2, ATT3}`, tính thống kê mô tả và ma trận tương quan.
2. **Phân tích nhân tố khẳng định (CFA):** Kiểm định cấu trúc đo lường 6 nhân tố (`NORM`, `AWARE`, `KNOW`, `COMM`, `ATT`, `RESP`) trên mẫu gộp và từng quốc gia; tính Cronbach alpha, Composite Reliability (CR) và AVE.
3. **Kiểm định bất biến đo lường (Measurement Invariance):** Đánh giá tuần tự 3 cấp độ Configural, Metric và Scalar theo chuẩn Chen (2007).
4. **Mô hình cấu trúc SEM Gộp và Đa nhóm:** Ước lượng 15 đường dẫn từ `H1a` đến `H7b` (bao gồm biến tương tác `COMM_TOOL` đã quy tâm theo nhóm `COMM_c * TOOL_c` để tránh đa cộng tuyến).
5. **Kiểm định khác biệt đa nhóm (R4 Guardrail):** Áp dụng kiểm định Wald 3 nhóm và Z-test từng cặp trên hệ số chưa chuẩn hóa.
6. **Kiểm định độ bền (Robustness Check):** Đối chiếu với hồi quy OLS sai số chuẩn vững HC3 và lặp lại trên 5 hạt giống (`20261029` đến `20261102`), báo cáo phân phối `min`, `median`, `max` của p-value và tỷ lệ có ý nghĩa `sig_rate (/5)` (không lấy trung bình cộng p-value).

---

## 2. So Sánh Bộ Ước Lượng MLW và WLSMV

| Khía cạnh | Bài báo gốc (R + lavaan) | Pipeline DT092 (Python + semopy) |
| :--- | :--- | :--- |
| **Bộ ước lượng** | WLSMV (Weighted Least Squares Mean and Variance adjusted) | MLW (Maximum Likelihood Wishart) |
| **Giả định thang đo** | Coi biến Likert 1 đến 5 là biến thứ bậc (ordinal) | Coi biến Likert là liên tục xấp xỉ |
| **Ma trận đầu vào** | Tương quan đa phân (Polychoric correlations) | Ma trận hiệp phương sai Pearson |
| **Hệ quả thực nghiệm** | Phản ánh phương sai giải thích cao hơn (R² REPORT = 37,6%) | Suy giảm nhẹ R² (R² REPORT = 14,55%) nhưng giữ nguyên chiều và thứ tự độ lớn của 11/15 đường dẫn |

---

## 3. Giải Thích Toán Học Hiện Tượng RMSEA Gần Bằng 0
Chỉ số RMSEA đo lường độ sai lệch trên mỗi bậc tự do giữa ma trận hiệp phương sai tổng thể và ma trận do mô hình suy ra:

`RMSEA = sqrt(max((chi2 - df) / (df * (N - G)), 0))`

- **Trong dữ liệu khảo sát con người thật:** Luôn tồn tại nhiễu nhận thức, phương sai sai số tương quan giữa các câu hỏi gần nghĩa và xấp xỉ cấu trúc, nên `chi2` lớn hơn nhiều so với `df` (ví dụ `1493,2` so với `284`), tạo ra `RMSEA = 0,065`.
- **Trong dữ liệu tổng hợp:** Quá trình sinh dữ liệu khớp chính xác với mô hình nhân tố tuyến tính được ước lượng (sai số đặc tả bằng 0). Do biến động chọn mẫu ngẫu nhiên ở cỡ mẫu hữu hạn, giá trị `chi2` rơi xuống dưới `df` trong khoảng 50% số lần chạy (`chi2 = 231,34 <= df = 237`), dẫn đến phần tử số bị cắt ngưỡng về 0 và cho kết quả `RMSEA = 0,0000`.

---

## 4. Công Thức Kiểm Định Đa Nhóm và Tính Bất Biến
1. **Bất biến đo lường (Table 7):**
   - **Configural:** Cùng cấu trúc nhân tố ở cả 3 nước (`CFI = 0,9934`, `SRMR = 0,0356`).
   - **Metric:** Ràng buộc bằng nhau hệ số tải nhân tố giữa 3 nước (`delta_CFI = -0,0001`, `delta_SRMR = 0,0011`).
   - **Scalar:** Ràng buộc thêm bằng nhau hệ số chặn (`delta_CFI = -0,0008`, `delta_SRMR = 0,0000`).
   - Lưu ý: Đạt bất biến đo lường chỉ đảm bảo người trả lời ở 3 nước hiểu thang đo giống nhau, **không đồng nhất** với tương đương cấu trúc (Structural Equivalence).
2. **Kiểm định khác biệt đường dẫn giữa Germany, UK và USA:**
   - **Z-test từng cặp:** `z = (B_A - B_B) / sqrt(SE(B_A)^2 + SE(B_B)^2)`.
   - **Wald test 3 nhóm:** `W = sum(w_i * (B_i - B_mean)^2)` theo phân phối Chi-square với 2 bậc tự do.
   - Chỉ khi `p < 0,05` mới kết luận có sự khác biệt thống kê giữa các quốc gia.
