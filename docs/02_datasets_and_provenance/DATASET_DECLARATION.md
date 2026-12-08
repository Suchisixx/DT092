# Tuyên Bố Minh Bạch Nguồn Gốc Dữ Liệu Tổng Hợp (Dataset Provenance Declaration)

## 1. Bản Chất Dữ Liệu (Dữ Liệu Tổng Hợp / Synthetic Data)
Tệp `data/synthetic_PetricJust2025_multigroup.csv` là tập dữ liệu **tổng hợp (synthetic data, not human survey)** được sinh theo cấu trúc toán học bằng mô hình nhân tố tuyến tính kết hợp Gaussian copula. Tập dữ liệu này **không phải** dữ liệu khảo sát thu thập từ nhân viên thật và không cấu thành dữ liệu điều tra thực địa mới.

## 2. Cơ Sở Tham Số Hóa
Toàn bộ tham số sinh dữ liệu (cỡ mẫu theo quốc gia, hệ số tải nhân tố chuẩn hóa, phương sai sai số đặc thù, hệ số đường dẫn cấu trúc theo nhóm và phân phối biến mục tiêu) được dẫn xuất từ các thống kê công bố trong:
- Petrič, G., và Just, J. N. (2025). Information security culture and phishing-reporting model: structural equivalence across Germany, UK, and USA. Journal of Cybersecurity, 11(1), tyaf011.

## 3. Thông Số Cấu Trúc Tập Dữ Liệu
- **Tổng cỡ mẫu:** N = 1.017 (Germany = 306, UK = 205, USA = 506), tái lập chính xác phân bổ cỡ mẫu của bài báo gốc.
- **Hạt giống (Seed):** `20261029` (tất định 100%).
- **Số cột (28 cột):** `respondent_id`, `country`, 24 biến quan sát Likert (4 biến cho mỗi nhân tố `NORM`, `AWARE`, `KNOW`, `COMM`, `ATT`, `RESP`), biến công cụ `TOOL` (nhị phân 0 hoặc 1) và biến kết quả `REPORT` (Likert 1 đến 5).
- **Biến mã hóa ngược (Reverse-coded):** `{KNOW3, AWARE3, NORM3, ATT2, ATT3}` được thiết kế đảo chiều và quy đổi ngược trước khi chạy CFA và SEM.

## 4. Phạm Vi Sử Dụng Hợp Lệ
Tập dữ liệu tổng hợp này chỉ dùng cho mục đích tái lập có chọn lọc, kiểm thử pipeline CFA/SEM đa nhóm, kiểm định bất biến đo lường và kiểm định độ bền kỹ thuật trong giai đoạn giữa kỳ. Đối với nghiên cứu thực nghiệm cuối kỳ, hệ thống sử dụng tập dữ liệu thực tế sạch (`data/real_clean_NL_zenodo15579213_EU_mendeley59tp8sdgr8_IN_mendeleyd85b23hvpw.csv`).
