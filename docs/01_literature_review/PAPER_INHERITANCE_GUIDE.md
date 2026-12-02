# Giải Thích Lựa Chọn & Kế Thừa Mô Hình Từ Các Bài Báo Tham Khảo

Tài liệu này giải thích rõ **chúng ta chọn bài báo nào làm khung xương**, **kế thừa cụ thể yếu tố gì từ các bài báo khác**, và **chọn mô hình nào để chạy đối chiếu** trên bộ dữ liệu thực tế sạch ($N = 761$).

---

## 1. Vì Sao Chọn *Petrič & Just (2025)* Làm Bài Báo Gốc (Core Backbone)?

1. **Đúng trọng tâm hành vi mục tiêu (`REPORT`):** Khác với đa số bài báo chỉ dự đoán việc *bị lừa* (click phishing), *Petrič & Just (2025)* xây dựng mô hình **Information Security Culture & Phishing-Reporting (ISCB)** giải thích trực tiếp **tần suất chủ động báo cáo phishing**.
2. **Cấu trúc lý thuyết toàn diện nhất:** Tích hợp 4 biến văn hóa ATTT (`NORM`, `AWARE`, `COMM`, `KNOW`), 2 biến trung gian tâm lý (`ATT`, `RESP`), yếu tố kỹ thuật (`TOOL`) và biến tương tác (`COMM × TOOL`), đồng thời hỗ trợ so sánh đa quốc gia/đa nhóm.
3. **Có điểm yếu rõ ràng để cải tiến:** Độ giải thích hành vi báo cáo của mô hình gốc còn khiêm tốn và hoàn toàn dựa trên giả định tuyến tính SEM + đánh giá in-sample. Đây là cơ sở trực tiếp để ta tinh chỉnh và nâng cấp lên kiến trúc **Hybrid ISCB-XAI**.

---

## 2. Kế Thừa Cụ Thể Từ Các Bài Báo Tham Khảo Khác

| Nguồn bài báo | Yếu tố kế thừa vào bài cuối kỳ | Cách tích hợp trong DT092 |
| :--- | :--- | :--- |
| **Burda et al. (2026)** | Vai trò quyết định của công cụ báo cáo thuận tiện & giảm ma sát nhận thức | Giữ và nhấn mạnh `TOOL` + tương tác `COMM × TOOL` như đòn bẩy phi tuyến quan trọng nhất lên `REPORT`. |
| **Jalali et al. (2020)** | Khung TPB (Thái độ → Hành vi) & cảnh báo nhiễu nhận thức | Làm cơ sở lý giải vì sao `ATT` cần kết hợp với `RESP` và `TOOL`, đồng thời làm 1 nhánh đối chiếu TPB/KAP. |
| **Gan, Lee & Liew (2024)** | Lý thuyết RAT + HSM (phân tách nhận thức chính sách `AWARE` & kiến thức `KNOW` cùng yếu tố tiếp xúc) | Xây dựng **Baseline đối chiếu 2 (RAT + HSM)** để chứng minh mô hình đầy đủ ISCB-XAI vượt trội hơn khi chỉ xét `AWARE + KNOW + TOOL`. |
| **Permadi & Ramli (2024)** | Khung đo lường ISA theo KAB/KAP (`KNOW + AWARE → ATT/RESP → Behavior`) | Xây dựng **Baseline đối chiếu 3 (KAB/KAP)** không có `NORM` và điều tiết `COMM × TOOL` để chứng minh giá trị gia tăng của văn hóa chuẩn mực & giao tiếp. |
| **Spicer & Nurse (2026)** | Cảnh báo về sự phân mảnh dữ liệu & thiếu chuẩn hóa đo lường | Áp dụng quy trình **Harmonization + Cleaning Audit + Fold-safe Scaling** chống rò rỉ dữ liệu. |
| **Petrič & Orehek (2024/2025)** | Hiệu ứng vòng xoáy im lặng (*Spiral of Silence*) trong giao tiếp tổ chức | Giải thích bản chất tâm lý của hiệu ứng *Boomerang* (`COMM` âm lên thái độ nhưng dương trực tiếp lên báo cáo). |
| **BCI (2025) & Maoz et al. (2006)** | Gắn kết văn hóa với năng lực phản ứng & phương pháp tương đương cấu trúc | Đặt nền tảng cho kiểm định bất biến đo lường đa nhóm (`NL, EU, IN`) và ý nghĩa quản trị. |

---

## 3. Thiết Kế Đối Chiếu Thực Nghiệm (Baseline Benchmarks)

Để chứng minh khách quan rằng mô hình đề xuất (**Hybrid ISCB-XAI**) tốt hơn cả bài báo gốc lẫn các khung lý thuyết khác trên **cùng một tập dữ liệu sạch ($N=761$)**, bài cuối kỳ chạy so sánh trực tiếp với:
1. **Baseline 1 – Petrič & Just (2025):** Mô hình ISCB tuyến tính 2 bước (Composite Path SEM).
2. **Baseline 2 – Gan, Lee & Liew (2024):** Mô hình Cyber-RAT + HSM (`AWARE, KNOW, TOOL, AWARE×TOOL`).
3. **Baseline 3 – Permadi & Ramli (2024) / Jalali et al. (2020):** Mô hình KAP/TPB (`KNOW, AWARE → ATT, RESP → REPORT`).
4. **Proposed – Finetuned SEM & Hybrid ISCB-XAI:** Kết hợp biến tiềm ẩn SEM sạch (out-of-fold) + Spline-GAM + GBDT Stacking + SHAP, kiểm chứng ổn định trên **5 seeds**.
