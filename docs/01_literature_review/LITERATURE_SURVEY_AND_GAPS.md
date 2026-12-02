# Khảo Sát Tài Liệu Tham Khảo & Phân Tích Khoảng Trống (Literature Survey & Gaps)

Tài liệu này tổng hợp **7 bài báo khoa học trọng tâm** và **2 nguồn bổ trợ** về văn hóa an toàn thông tin (ATTT), khả năng dễ bị tổn thương trước phishing, và hành vi chủ động báo cáo phishing trong tổ chức.

---

## 1. Bảng Thống Kê Tóm Tắt Các Nghiên Cứu Liên Quan

| STT | Tác giả (Năm) | Tạp chí / Nguồn | Lý thuyết nền & Mô hình | Bối cảnh / Dữ liệu | Biến mục tiêu chính | Phát hiện cốt lõi |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1 (Bài báo gốc)** | **Petrič & Just (2025)** | *Journal of Cybersecurity*, 11(1), tyaf011 (`10.1093/cybsec/tyaf011`) | Schein Organizational Culture + KAB + TRA/TPB + Norms; **ISCB Multigroup SEM (WLSMV)** | $N=1{,}017$ (Đức 306, Anh 205, Mỹ 506) | Tần suất báo cáo phishing (`REPORT`) | Chuẩn mực hỗ trợ (`NORM`) và Nhận thức (`AWARE`) dẫn dắt Thái độ (`ATT`) & Trách nhiệm (`RESP`); `COMM` có hiệu ứng *Boomerang* âm lên `ATT/RESP` nhưng dương trực tiếp lên `REPORT`; cấu trúc không tương đương hoàn toàn giữa 3 nước. |
| **2** | **Burda, Allodi, Serebrenik & Zannone (2026)** | *Information & Computer Security* (`10.1108/ICS-02-2025-0037`) | Mô hình động lực báo cáo (Perceived Benefit, Effort/Cost, Self-Efficacy, Tooling) | Khảo sát nhân viên tổ chức sử dụng extension/nút báo cáo | Hành vi & động lực báo cáo phishing | Rào cản thao tác và chi phí nhận thức làm giảm báo cáo; công cụ báo cáo thuận tiện (`TOOL`) và phản hồi rõ ràng thúc đẩy hành động. |
| **3** | **Jalali, Bruckes, Westmattelmann & Schewe (2020)** | *JMIR* (`10.2196/16775`) | **TPB (Theory of Planned Behavior)** + Khối lượng công việc (Workload) | Nhân viên bệnh viện (Healthcare) | Ý định & hành vi click link phishing | Khối lượng công việc cao làm suy giảm khả năng xử lý cẩn trọng, khiến nhân viên vẫn click dù có thái độ/ý thức tốt. |
| **4** | **Spicer & Nurse (2026)** | *Computers & Security* (`10.1016/j.cose.2026.105096`) | **Systematic Literature Review (SLR)** | Tổng hợp đa nghiên cứu về phishing susceptibility | Tính dễ bị tổn thương trước phishing | Chỉ ra sự phân mảnh thang đo, thiếu dữ liệu chuẩn hóa liên tổ chức và thiếu mô hình kết hợp yếu tố con người + ngữ cảnh công cụ. |
| **5** | **Gan, Lee & Liew (2024)** | *Humanities & Social Sciences Communications* (`10.1057/s41599-024-04083-1`) | **Cyber-Routine Activities Theory (RAT) + Heuristic-Systematic Model (HSM)** | Khảo sát hành vi người dùng trực tuyến | Phishing susceptibility / xử lý tin nhắn đáng ngờ | Phân biệt xử lý theo thói quen/cảm tính (Heuristic) và xử lý hệ thống (Systematic) dưới tác động của nhận thức & kiến thức. |
| **6** | **Permadi & Ramli (2024)** | *MALCOM* (Inst. XYZ ISA) | **KAB / KAP** (Knowledge – Attitude – Behavior) | Nhân viên tại Institution XYZ | Information Security Awareness (ISA) | Đo lường mức độ trưởng thành nhận thức ATTT qua 3 trụ cột Kiến thức – Thái độ – Hành vi, chưa xét sâu chuẩn mực xã hội hay tương tác công cụ. |
| **7** | **Petrič & Orehek (2024/2025)** | *Information & Computer Security* (`10.1108/ICS-04-2024-0083`) | **Spiral of Silence Theory** | Khảo sát nhân viên trong tổ chức | Sẵn sàng bày tỏ ý kiến về ATTT | Áp lực chuẩn mực đồng nghiệp và môi trường giao tiếp quyết định việc nhân viên có dám lên tiếng hay im lặng trước sự cố ATTT. |
| **8 (Bổ trợ)** | **BCI (2025)** | *The Business Continuity Institute* | Văn hóa tổ chức & Khả năng phục hồi (Resilience) | Báo cáo chuyên môn doanh nghiệp | Organizational Resilience | Nhấn mạnh văn hóa an ninh phải gắn với quy trình vận hành và công cụ phản ứng sự cố thực tế. |
| **9 (Bổ trợ)** | **Maoz et al. (2006)** | *Journal of Conflict Resolution* (`10.1177/0022002706291053`) | **Structural Equivalence** | Phân tích mạng & cấu trúc đa nhóm | Tương đương cấu trúc | Cung cấp nền tảng phương pháp luận cho kiểm định tương đương cấu trúc giữa các nhóm khác nhau. |

---

## 2. Khoảng Trống Nghiên Cứu & Tập Dữ Liệu (Research & Data Gaps)

1. **Thiên lệch về "Click/Susceptibility" thay vì "Proactive Reporting":** Các nghiên cứu như *Jalali et al. (2020)*, *Gan et al. (2024)* và phần lớn tài liệu trong *Spicer & Nurse (2026)* tập trung giải thích vì sao nạn nhân bị lừa, trong khi hành vi **chủ động báo cáo** (*Burda et al., 2026*; *Petrič & Just, 2025*) chưa được mô hình hóa đầy đủ trên dữ liệu đa vùng thực tế.
2. **Dữ liệu khảo sát thực tế phân mảnh & nguy cơ rò rỉ dữ liệu (Data Leakage):**
   - Các bộ dữ liệu mở hiện có thường chỉ thu thập ở một quốc gia/ngành đơn lẻ, dùng thang Likert không đồng nhất (4, 5, hoặc 7 điểm), chứa tỷ lệ trả lời cẩu thả (*straight-lining* `SD = 0`) và giá trị ngoại lai đa biến.
   - Nhiều nghiên cứu chuẩn hóa toàn bộ tập dữ liệu trước khi tách tập kiểm tra, dẫn đến **rò rỉ phân phối (leakage)** làm thổi phồng hiệu năng.

---

## 3. Hạn Chế Về Mô Hình & Phương Pháp Trong Các Bài Báo Gốc

1. **Giới hạn tuyến tính của SEM thuần túy (*Petrič & Just, 2025*; *Jalali et al., 2020*):** SEM chỉ ước lượng quan hệ tuyến tính tham số, không nắm bắt được các đường cong phi tuyến (ví dụ hiệu ứng *Boomerang* chữ U ngược của `COMM`) hay tương tác bậc cao giữa văn hóa (`NORM`, `AWARE`, `COMM`) và công cụ (`TOOL`).
2. **Đánh giá In-Sample thay vì Out-of-Sample Cross-Validation:** Hầu hết bài báo SEM truyền thống chỉ báo cáo chỉ số phù hợp nội mẫu ($R^2$, CFI, RMSEA) mà không đánh giá khả năng tổng quát hóa ngoài mẫu (OOS $R^2$, RMSE, ROC-AUC) qua nhiều fold và nhiều seed.
3. **Thiếu giải thích cục bộ (Local Interpretability):** Hệ số $\beta$ toàn cục trong SEM không chỉ ra được ngưỡng tác động cụ thể trên từng nhóm nhân viên/quốc gia như các kỹ thuật XAI hiện đại (SHAP).
