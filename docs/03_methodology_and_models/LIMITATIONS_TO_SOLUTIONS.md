# Từ Hạn Chế và Khoảng Trống Đến Giải Pháp Đề Xuất

Tài liệu này giải thích **tại sao bài làm cuối kỳ lại chọn các giải pháp kỹ thuật hiện tại** bằng cách đi thẳng từ từng hạn chế thực tế của bài báo gốc (*Petrič và Just, 2025*) và các nghiên cứu liên quan.

---

## 1. Bối cảnh xuất phát

Khi đưa mô hình gốc của **Petrič và Just (2025)** cùng các mô hình đối chiếu vào chạy thử trên bộ dữ liệu khảo sát thực tế đa quốc gia (`N = 761`: `NL = 131`, `EU = 254`, `IN = 376`), kết quả cho thấy mô hình gốc chỉ đạt độ phù hợp `CFI = 0,9101` và khả năng dự báo ngoài mẫu chỉ đạt `OOS R² = 0,3517 – 0,3539` (tức còn gần 65% biến thiên hành vi báo cáo chưa giải thích được).

Phân tích sâu hơn chỉ ra **4 nút thắt (hạn chế & khoảng trống)** rõ ràng, và mỗi nút thắt đòi hỏi một giải pháp tương ứng:

---

## 2. Bốn Hạn Chế Cốt Lõi và Giải Pháp Tương Ứng

### Hạn chế 1: Thiên lệch về hành vi click & thiếu dữ liệu báo cáo đa quốc gia
- **Vấn đề:** Phần lớn nghiên cứu trước (*Jalali et al., 2020*; *Gan et al., 2024*; *Spicer & Nurse, 2026*) tập trung giải thích vì sao nhân viên *bấm nhầm link lừa đảo* (click), trong khi hành vi *chủ động báo cáo* (`REPORT`) lại ít được kiểm chứng đồng thời trên dữ liệu thực tế từ nhiều quốc gia. Mỗi vùng văn hóa lại có thói quen báo cáo khác nhau, nên dùng một bộ hệ số chung cho tất cả dễ gây sai lệch.
- **Giải pháp sinh ra:**
  1. Chọn thẳng **`REPORT` (hành vi chủ động báo cáo phishing)** làm biến mục tiêu duy nhất.
  2. Hợp nhất và chuẩn hóa sạch 3 bộ dữ liệu mở quốc tế (`NL = 131`, `EU = 254`, `IN = 376`, tổng `N = 761`, không còn giá trị thiếu hay trùng lặp, kiểm định Harman `27,17% < 50%`).
  3. Đưa **biến ngữ cảnh quốc gia (`Cohort: NL, EU, IN`)** và các biến tương tác theo từng vùng trực tiếp vào mô hình để tự thích nghi với sự khác biệt văn hóa.

---

### Hạn chế 2: Mô hình SEM gốc quá "cứng" và chỉ nhìn thấy đường thẳng (tuyến tính)
- **Vấn đề:**
  - Về mặt cấu trúc, SEM gốc thiên về cho các yếu tố đi vòng qua 2 biến trung gian (`ATT`, `RESP`), đồng thời tách rời sai số giữa 2 biến trung gian và giữa các câu hỏi cùng nhóm (`CFI = 0,9101`).
  - Về mặt hàm số, SEM giả định mọi tác động đều là đường thẳng, nên bỏ sót **hiệu ứng "Boomerang"** (khi công ty nhắc nhở, truyền thông `COMM` quá dày đặc, nhân viên bị quá tải thông tin và hiệu quả báo cáo chững lại hoặc đi xuống).
  - Ngoài ra, nhánh công cụ (`TOOL`) dễ bị hiểu đơn giản thành một chiều thay vì cơ chế điều tiết hai chiều.
- **Giải pháp sinh ra:**
  1. **Nới lỏng và tinh chỉnh SEM:** Mở thêm **3 đường tác động trực tiếp** (`NORM, AWARE, COMM -> REPORT`), nối **tương quan phần dư `ATT ~~ RESP`**, và cho phép **`+10` cặp sai số câu hỏi cùng khối tương quan với nhau** theo Modification Indices (`CFI` tăng lên `0,9233`; `RMSEA` giảm từ `0,0718` xuống `0,0678`).
  2. **Tách bạch cơ chế điều tiết của công cụ:** Mô hình hóa đồng thời tác động trực tiếp `TOOL -> REPORT` (`H7a`) và **tương tác điều tiết `COMM x TOOL` (`H7b`)**.
  3. **Bổ sung đặc trưng phi tuyến & học máy:** Tạo thêm biến bình phương **`COMM_SQ`** (bắt hiệu ứng Boomerang), giữ lại phần dư cấu trúc mà đường thẳng chưa giải thích hết (`zeta_ATT`, `zeta_RESP`), và đưa qua các mô hình phi tuyến (`Spline-GAM`, cây quyết định tăng cường).

---

### Hạn chế 3: Chỉ đánh giá nội mẫu (In-Sample) nên kết quả dễ bị "ảo" (rò rỉ dữ liệu)
- **Vấn đề:** Các bài báo SEM truyền thống thường khớp mô hình trên toàn bộ tập dữ liệu hiện có rồi báo cáo `R²`, `CFI`, `RMSEA` nội mẫu, chứ không kiểm tra xem mô hình có dự báo tốt trên dữ liệu chưa từng thấy hay không. Nếu lấy toàn bộ dữ liệu để tính điểm nhân tố trước rồi mới chia Train/Test, mô hình sẽ bị rò rỉ thông tin từ tập Test, tạo ra độ chênh ảo rất lớn (`gap = 0,1942`).
- **Giải pháp sinh ra:**
  - Bọc toàn bộ quy trình (từ ước lượng trọng số nhân tố, quy tâm biến tương tác, dự báo SEM cho tới huấn luyện học máy) vào **kiểm chứng chéo phân tầng 5-Fold CV lặp lại qua 5 hạt giống ngẫu nhiên (5 Seeds)**.
  - Tập Test ở mỗi lượt hoàn toàn bị cách ly, chỉ dùng để chấm điểm ngoài mẫu (`OOS R²`, `RMSE`, `ROC-AUC`, `F1`). Nhờ đó độ chênh ảo `gap` giảm từ `0,1942` xuống chỉ còn `0,0115`.

---

### Hạn chế 4: Hệ số SEM toàn cục thiếu giải thích cục bộ và ngưỡng tác động
- **Vấn đề:** Một hệ số `beta` trung bình trong SEM chỉ cho biết xu hướng chung trên toàn mẫu, không chỉ ra được ngưỡng tác động cụ thể trên từng nhóm nhân viên hay từng quốc gia (ví dụ: mức giao tiếp bao nhiêu là đủ trước khi gây quá tải).
- **Giải pháp sinh ra:**
  - Gắn thêm tầng **Giải thích AI (SHAP)** kết hợp đường cong phụ thuộc từ `Spline-GAM` để đo mức đóng góp cụ thể của từng yếu tố trên từng cá nhân/quốc gia và xác định điểm uốn của `COMM`.

---

## 3. Tóm Tắt Bảng Ánh Xạ Hạn Chế -> Giải Pháp

| Hạn chế / Khoảng trống | Giải pháp trực tiếp được đề xuất | Minh chứng kiểm định |
| :--- | :--- | :--- |
| Thiếu dữ liệu báo cáo đa quốc gia | Dùng đích `REPORT` trên bộ dữ liệu sạch `N = 761` (`NL, EU, IN`) + biến `Cohort` | `zero_na = True`, Harman `27,17% < 50%` |
| SEM cứng & chỉ tuyến tính | Tinh chỉnh MI (`ATT ~~ RESP`, `+10` cặp sai số), `COMM x TOOL`, `COMM_SQ`, `zeta`, ML phi tuyến | `CFI: 0,9101 -> 0,9233`; `OOS R²: 0,3539 -> 0,6607` (`+86,70%`) |
| Đánh giá nội mẫu & rò rỉ dữ liệu | Quy trình Zero-Leakage 5-Fold Stratified CV × 5 Seeds | `gap: 0,1942 -> 0,0115`; `AUC = 0,9770`, `F1 = 0,9745` |
| Thiếu giải thích cục bộ & ngưỡng | Tích hợp `SHAP` và đường cong phụ thuộc `Spline-GAM` | Top 3: `AWARE (30,5%)`, `RESP (15,1%)`, `TOOL (13,9%)` + điểm uốn `COMM` |

*Tiếp theo: xem [[03.3b Từ Giải pháp đến Thiết kế Kiến trúc Mô hình]] để thấy các giải pháp trên được lắp ghép thành kiến trúc hoàn chỉnh như thế nào.*
