# Giới Hạn và Hạn Chế Kỹ Thuật (Limitations)

Tài liệu này trình bày trung thực các giới hạn phương pháp luận và dữ liệu trong giai đoạn tái lập mô hình trên dữ liệu tổng hợp (synthetic data).

## 1. Dữ Liệu Tổng Hợp (Synthetic Data) Không Thay Thế Khảo Sát Thật
Tập dữ liệu `data/synthetic_PetricJust2025_multigroup.csv` (N = 1.017: Germany = 306, UK = 205, USA = 506) được sinh bằng mô hình Gaussian copula từ các tham số công bố của Petrič và Just (2025). Do đó, kết quả chạy trên tập dữ liệu này phản ánh tính nhất quán của quy trình ước lượng và không thể diễn giải như bằng chứng thực nghiệm mới thu thập từ con người thật.

## 2. Số Lượng Biến Quan Sát (24 Biến So Với 36/40 Biến Gốc)
Pipeline tái lập sử dụng cấu trúc cân bằng gồm 4 biến quan sát cho mỗi nhân tố tiềm ẩn (tổng 24 biến đo lường, cộng `TOOL` và `REPORT`), gọn hơn so với bộ câu hỏi mở rộng trong bài báo gốc. Điều này giúp ổn định ước lượng trên cỡ mẫu nhỏ như UK (n = 205) nhưng làm giảm nhẹ độ phong phú của một số khái niệm.

## 3. Phương Pháp Ước Lượng MLW So Với WLSMV
- Bài báo gốc sử dụng R (`lavaan`) với bộ ước lượng **WLSMV**, xử lý chính xác bản chất thứ bậc (ordinal) của thang đo Likert 5 điểm.
- Pipeline Python (`semopy`) sử dụng **MLW** (Maximum Likelihood Wishart), xem các biến Likert như biến liên tục.
- **Hệ quả 1 (Suy giảm R²):** Phân rã ma trận hiệp phương sai Pearson dưới MLW làm suy giảm nhẹ mức giải thích R² của biến mục tiêu `REPORT` (14,55% so với 37,6% trong bài báo gốc).
- **Hệ quả 2 (Hiện tượng RMSEA gần 0):** Vì dữ liệu tổng hợp được sinh từ chính cấu trúc tuyến tính 6 nhân tố mà mô hình CFA và SEM khớp lại, sai số đặc tả mô hình trong tổng thể bằng 0. Khi thống kê Chi-square mẫu nhỏ hơn hoặc xấp xỉ bậc tự do df, công thức RMSEA cho giá trị 0,0000 (khác với dữ liệu khảo sát con người thật vốn luôn có nhiễu nhận thức, cho RMSEA khoảng 0,059 đến 0,065).

## 4. Cỡ Mẫu Nhóm Anh (UK, n = 205) và Lực Thống Kê
Với n = 205, nhóm UK có lực thống kê thấp hơn đáng kể so với USA (n = 506) và Germany (n = 306), khiến sai số chuẩn (SE) ở UK lớn hơn và khoảng tin cậy rộng hơn trong các kiểm định đa nhóm.

## 5. Giới Hạn Độ Hội Tụ (AVE) Ở Nhân Tố KNOW và COMM
Hai nhân tố `KNOW` (AVE = 0,4397) và `COMM` (AVE = 0,4824) có chỉ số AVE dưới ngưỡng chuẩn 0,50. Tuy nhiên, độ tin cậy tổng hợp (CR) của cả hai đều đạt trên 0,75 (`KNOW` = 0,7583, `COMM` = 0,7885), đáp ứng tiêu chí chấp nhận có điều kiện theo Fornell và Larcker.

## 6. Nguyên Tắc R4 Về So Sánh Đa Quốc Gia
Tuyệt đối không kết luận hai quốc gia khác nhau chỉ dựa trên việc một nước có p-value nhỏ hơn 0,05 còn nước kia không có ý nghĩa thống kê. Mọi khẳng định khác biệt giữa Germany, UK và USA đều phải dựa trên kiểm định Wald 3 nhóm và Z-test từng cặp.
