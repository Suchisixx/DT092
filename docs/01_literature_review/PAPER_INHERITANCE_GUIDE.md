# Giải Thích Lựa Chọn và Kế Thừa Mô Hình Từ 5 Bài Báo Trọng Tâm

Tài liệu này giải thích rõ **chúng ta chọn bài báo nào làm khung xương**, **kế thừa cụ thể yếu tố gì từ 4 bài báo tham khảo còn lại**, và **chọn mô hình nào để chạy đối chiếu** trên bộ dữ liệu thực tế sạch (N = 761).

---

## 1. Vì Sao Chọn Petrič và Just (2025) Làm Bài Báo Gốc

1. **Đúng trọng tâm hành vi mục tiêu (`REPORT`):** Khác với đa số bài báo chỉ dự đoán việc bị lừa (click phishing), Petrič và Just (2025) xây dựng mô hình **Information Security Culture and Phishing-Reporting (ISCB)** giải thích trực tiếp **tần suất chủ động báo cáo phishing**.
2. **Cấu trúc lý thuyết toàn diện nhất:** Tích hợp 4 biến văn hóa ATTT (`NORM`, `AWARE`, `COMM`, `KNOW`), 2 biến trung gian tâm lý (`ATT`, `RESP`), yếu tố kỹ thuật (`TOOL`) và biến tương tác (`COMM x TOOL`), đồng thời hỗ trợ so sánh đa quốc gia hoặc đa nhóm.
3. **Có điểm yếu rõ ràng để cải tiến:** Độ giải thích hành vi báo cáo của mô hình gốc còn khiêm tốn và hoàn toàn dựa trên giả định tuyến tính SEM kết hợp đánh giá nội mẫu. Đây là cơ sở trực tiếp để ta tinh chỉnh và nâng cấp lên kiến trúc **Hybrid ISCB-XAI**.

---

## 2. Kế Thừa Cụ Thể Từ 4 Bài Báo Tham Khảo Còn Lại

| Nguồn bài báo | Yếu tố kế thừa vào bài cuối kỳ | Cách tích hợp trong DT092 |
| :--- | :--- | :--- |
| **Burda và cộng sự (2026)** | Vai trò quyết định của công cụ báo cáo thuận tiện và giảm ma sát nhận thức | Giữ và nhấn mạnh `TOOL` cùng tương tác `COMM x TOOL` như đòn bẩy phi tuyến quan trọng nhất lên `REPORT`. |
| **Jalali và cộng sự (2020)** | Khung TPB (Thái độ tác động đến Hành vi) và cảnh báo nhiễu nhận thức | Làm cơ sở lý giải vì sao `ATT` cần kết hợp với `RESP` và `TOOL`, đồng thời xây dựng **Baseline đối chiếu 3 (TPB cốt lõi)** để chứng minh mô hình đầy đủ vượt trội hơn. |
| **Gan, Lee và Liew (2024)** | Lý thuyết RAT và HSM (phân tách nhận thức chính sách `AWARE` và kiến thức `KNOW` cùng yếu tố tiếp xúc) | Xây dựng **Baseline đối chiếu 2 (RAT và HSM)** để chứng minh mô hình đầy đủ ISCB-XAI vượt trội hơn khi chỉ xét `AWARE`, `KNOW` và `TOOL`. |
| **Spicer và Nurse (2026)** | Cảnh báo về sự phân mảnh dữ liệu, thiếu chuẩn hóa đo lường và thiếu khung tích hợp | Áp dụng quy trình **Harmonization, Cleaning Audit và Fold-safe Scaling** chống rò rỉ dữ liệu trên 3 cohort thực tế (`NL`, `EU`, `IN`). |

---

## 3. Thiết Kế Đối Chiếu Thực Nghiệm

Để chứng minh khách quan rằng mô hình đề xuất (**Hybrid ISCB-XAI**) tốt hơn cả bài báo gốc lẫn các khung lý thuyết khác trong 5 bài báo trọng tâm trên **cùng một tập dữ liệu sạch (N = 761)**, bài cuối kỳ chạy so sánh trực tiếp với:
1. **Baseline 1 (Petrič và Just, 2025):** Mô hình ISCB tuyến tính 2 bước (Composite Path SEM).
2. **Baseline 2 (Gan, Lee và Liew, 2024):** Mô hình Cyber-RAT kết hợp HSM (`AWARE`, `KNOW`, `TOOL`, `AWARE x TOOL`).
3. **Baseline 3 (Jalali và cộng sự, 2020):** Mô hình TPB cốt lõi (`AWARE`, `KNOW` tác động qua Thái độ `ATT` đến `REPORT`, không có chuẩn mực `NORM` và giao tiếp `COMM`).
4. **Mô hình đề xuất (Finetuned SEM và Hybrid ISCB-XAI):** Kết hợp biến tiềm ẩn SEM sạch (out-of-fold) với Spline-GAM, GBDT Stacking và SHAP, kiểm chứng ổn định trên **5 seeds**.
