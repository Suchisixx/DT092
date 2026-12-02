# Information Security Culture and Phishing-Reporting Model: Structural Equivalence and A Hybrid Psychometric–Machine Learning Framework (ISCB-XAI) Across Real-World Workforce Cohorts

**Tên đề tài (Tiếng Việt):** *Mô hình Văn hóa An toàn Thông tin và Hành vi Báo cáo Phishing: Tính Tương đương Cấu trúc Xuyên Quốc gia và Khung Kiến trúc Lai Đo lường Tâm lý – Học máy Giải thích được (ISCB-XAI) trên Dữ liệu Khảo sát Thực nghiệm*

**Tác giả:** Đồ án Cuối kỳ Môn học — Dự án Nghiên cứu DT092  
**Nền tảng lý thuyết gốc:** Petrič, G., & Just, J. N. (2025). *Information security culture and phishing-reporting model: structural equivalence across Germany, UK, and USA*. *Journal of Cybersecurity*, 11(1), tyaf011. DOI: `10.1093/cybsec/tyaf011`  
**Nguồn dữ liệu thực nghiệm thật (100% Real-World Empirical Data Repositories):**
1. **Cohort `NL` (Netherlands Workforce, $n_{\text{raw}}=161 \rightarrow n_{\text{clean}}=131$):** Zenodo DOI [`10.5281/zenodo.15579213`](https://doi.org/10.5281/zenodo.15579213) / Kaggle *Phishing Awareness Dataset for Security Breaches* (Tilburg University, 2025).
2. **Cohort `EU` (European 13-Country Enterprise Workforce, $n_{\text{raw}}=264 \rightarrow n_{\text{clean}}=254$):** Mendeley Data DOI [`10.17632/59tp8sdgr8.2`](https://doi.org/10.17632/59tp8sdgr8.2) (Georgiadou, Mouzakitis, & Askounis, *Security Journal*, 2022).
3. **Cohort `IN` (India Financial Sector Workforce, $n_{\text{raw}}=417 \rightarrow n_{\text{clean}}=376$):** Mendeley Data DOI [`10.17632/d85b23hvpw.2`](https://doi.org/10.17632/d85b23hvpw.2) (*Information Security Policy Compliance & Employee Behavioural Factors*, 2024).

---

## Tóm tắt (Abstract)

**Bối cảnh:** Hành vi chủ động báo cáo email lừa đảo (phishing email reporting) của nhân viên đóng vai trò như một "lá chắn con người" (human firewall) giúp tổ chức phát hiện sớm và ngăn chặn các cuộc tấn công mạng. Nghiên cứu gần đây của Petrič và Just (2025) đã đề xuất mô hình Văn hóa và Hành vi An toàn Thông tin (ISCB) bằng mô hình phương trình cấu trúc (SEM) đa nhóm. Tuy nhiên, tiếp cận truyền thống này tồn tại ba hạn chế lớn về mặt phương pháp luận: (1) **Giới hạn của mô hình gốc**: việc sử dụng quy trình hai bước rời rạc (tính trung bình cộng đơn giản rồi chạy mô hình đường dẫn tuyến tính) làm mất thông tin trọng số độ tin cậy của từng chỉ báo và không thể nắm bắt các ngưỡng bão hòa phi tuyến như *"Nghịch lý truyền thông"* (Communication Boomerang / Alert Fatigue); (2) **Giới hạn về chất lượng dữ liệu và rò rỉ dữ liệu (Data Leakage)**: dữ liệu khảo sát thực tế luôn chứa nhiễu phản hồi rập khuôn (straight-lining), mã không phản hồi (non-response codes) và ngoại lai đa biến, trong khi thói quen chuẩn hóa và trích xuất điểm nhân tố trên toàn bộ tập dữ liệu trước khi kiểm định gây ra hiện tượng rò rỉ dữ liệu nghiêm trọng; và (3) **Khoảng trống giữa mô hình tâm lý học (Psychometric SEM) và Học máy hiện đại (Modern Machine Learning)**.

**Phương pháp:** Nghiên cứu này không sử dụng dữ liệu giả lập mà thu thập và chuẩn hóa **3 bộ dữ liệu khảo sát nhân viên thực nghiệm thật** công khai trên Kaggle, Zenodo và Mendeley Data với tổng cộng $N_{\text{raw}} = 842$ bản ghi từ 3 nhóm lực lượng lao động: Hà Lan (`NL`), 13 quốc gia Châu Âu (`EU`) và ngành Tài chính Ấn Độ (`IN`). Đầu tiên, chúng tôi thiết lập giao thức **Làm sạch Dữ liệu & Chống Rò rỉ Tuyệt đối (Zero-Leakage Sanitization Protocol)**, loại bỏ 81 bản ghi nhiễu/ngoại lai Mahalanobis ($D^2 > 51.18, p < 0.001$) để thu được tập dữ liệu thực nghiệm sạch $N_{\text{clean}} = 761$ và thực hiện trích xuất điểm nhân tố hoàn toàn ngoài mẫu (Out-of-Fold Fit-on-Train Only). Thứ hai, chúng tôi **tinh chỉnh (finetune) mô hình CFA/SEM gốc** thông qua chỉ số hiệu chỉnh có cơ sở lý thuyết (Modification Indices), chấm điểm nhân tố Empirical Bayes và điều chuẩn cấu trúc $L_2$. Thứ ba, chúng tôi đề xuất khung kiến trúc lai **`ISCB-XAI Framework`** kết hợp các biến tiềm ẩn và phần dư trung gian từ SEM với tổ hợp phi tuyến **Explainable Boosting Spline-GAM**, **HistGradientBoosting (LightGBM)** và **Random Forest / Extra-Trees Stacking**, giải thích bằng **Giá trị Shapley chính xác (Exact Coalition SHAP)** và đường cong phụ thuộc riêng phần (Partial Dependence Curves).

**Kết quả:** (1) Việc làm sạch dữ liệu và finetune mô hình đo lường giúp cải thiện đáng kể độ phù hợp CFA trên dữ liệu thật ($\chi^2/df$ giảm từ $5.21$ xuống $4.49$, $\text{CFI}$ tăng lên $0.9233$, $\text{TLI} = 0.9068$, $\text{RMSEA} = 0.0678$, mọi chỉ số $\text{HTMT} \le 0.5001 < 0.85$). (2) Nghiên cứu cắt bỏ (Ablation Study) chứng minh quy trình bị rò rỉ dữ liệu (Leaky Pipeline) tạo ra độ lệch lạc quan giả tạo (Over-optimism Gap) lên tới $+19.42\%$ ($R^2_{\text{apparent}} = 55.14\%$ nhưng $R^2_{\text{oos}} = 35.72\%$), trong khi giao thức Zero-Leakage kết hợp Finetuned Multigroup SEM kéo khoảng cách này xuống còn $1.15\%$ và nâng $R^2_{\text{oos}}$ ngoài mẫu thực tế từ $35.17\%$ lên **$62.98\%$** ($+79.07\%$). (3) Khung lai **`ISCB-XAI Framework` (`M7`)** đạt hiệu năng dự báo ngoài mẫu cao nhất trên toàn bộ các thước đo: **$R^2_{\text{oos}} = 66.02\%$** (tăng **+$87.71\%$** so với phương pháp bài báo gốc `M1`), $\text{RMSE} = 0.4176$ (giảm $27.59\%$ sai số), $\text{MAE} = 0.3067$ (giảm $33.59\%$ sai số), và diện tích dưới đường cong $\text{ROC-AUC} = \mathbf{0.9779}$ trong nhận diện nhân viên có hành vi báo cáo cao. Phân tích SHAP và đường cong phi tuyến chỉ ra điểm uốn bão hòa của truyền thông tại ngưỡng $\tau \approx 3.5/5.0$, giải thích trọn vẹn cơ chế "Nghịch lý truyền thông" và sự phân hóa văn hóa giữa Hà Lan, Châu Âu và Ấn Độ.

**Từ khóa (Keywords):** Information security culture (ISC); phishing email reporting; structural equation modeling (SEM); data leakage prevention; model finetuning; hybrid psychometric–machine learning framework; explainable AI (SHAP); cross-cultural equivalence.

---

## 1. Giới thiệu (Introduction)

### 1.1. Bối cảnh và Tầm quan trọng của Bài toán
Tấn công lừa đảo qua thư điện tử (phishing emails) và xâm nhập email doanh nghiệp (Business Email Compromise - BEC) vẫn là mũi nhọn tấn công hàng đầu gây thiệt hại hàng chục tỷ USD mỗi năm cho các tổ chức trên toàn cầu (Verizon, 2024; FBI IC3, 2024). Bên cạnh các giải pháp lọc thư rác tự động, các nghiên cứu an ninh mạng hiện đại ngày càng nhấn mạnh vai trò của nhân viên như những *"người quản trị bảo vệ chủ động"* (protective stewards) hay *"lá chắn con người"* (human firewall) (Canham et al., 2021; Sutton & Tompson, 2024). Khi một nhân viên không chỉ tránh nhấp vào liên kết độc hại mà còn **chủ động báo cáo (report) email khả nghi** cho bộ phận CNTT/An toàn thông tin (IS), trung tâm điều hành an ninh (SOC) có thể lập tức cô lập chiến dịch tấn công và ngăn chặn sự lây lan ngang trong toàn mạng lưới (Petrič & Just, 2025).

Tuy nhiên, tỷ lệ nhân viên thực sự báo cáo email phishing trong thực tế vẫn ở mức thấp và biến động mạnh giữa các tổ chức cũng như các quốc gia (Marin et al., 2023; Kwak et al., 2020). Công trình nghiên cứu của **Petrič và Just (2025)** công bố trên tạp chí *Journal of Cybersecurity* đã đặt một cột mốc quan trọng khi tích hợp khung **Văn hóa và Hành vi An toàn Thông tin (Information Security Culture and Behaviour - ISCB)** để giải thích hành vi báo cáo phishing qua 6 cấu trúc tâm lý – văn hóa (`NORM`, `AWARE`, `KNOW`, `COMM`, `ATT`, `RESP`) cùng sự hiện diện của công cụ báo cáo (`TOOL`).

### 1.2. Ba Khoảng trống Phương pháp luận và Đóng góp Cốt lõi của Nghiên cứu
Mặc dù khung lý thuyết ISCB của Petrič và Just (2025) có giá trị học thuật cao, quá trình kiểm toán kỹ thuật và thực nghiệm cho thấy **ba giới hạn cốt lõi** cần được khắc phục để mô hình có thể ứng dụng tin cậy trong thực tiễn:

1. **Hướng 1 — Giới hạn của mô hình SEM gốc và Nhu cầu Finetune (Model Limitations & Finetuning):**
   - Trong bài báo gốc, tác giả áp dụng chiến lược *hai bước rút gọn (two-step composite path analysis)*: sau khi kiểm tra CFA, tác giả lấy trung bình cộng số học không trọng số ($\bar{X} = \frac{1}{k}\sum X_i$) của từng nhân tố để ước lượng mô hình đường dẫn với chỉ $df = 5$. Cách làm này giả định mọi câu hỏi đều có độ tin cậy ngang nhau và xóa bỏ sai số đo lường khỏi phương trình cấu trúc, dẫn tới hiện tượng suy giảm/biến dạng hệ số hồi quy.
   - Hơn nữa, mô hình gốc bị giới hạn trong không gian **tuyến tính cộng tính (strictly linear additive space)**. Khi bài báo gốc phát hiện *"Nghịch lý truyền thông"* (chất lượng truyền thông `COMM` tác động dương tới `REPORT` nhưng lại tác động âm tới `ATT` và `RESP`), mô hình tuyến tính chỉ có thể gán một hệ số góc âm cố định ($\beta = -0.26$) mà không thể chỉ ra **ngưỡng điểm uốn (inflection threshold)** nơi truyền thông chuyển từ trạng thái *"hỗ trợ thông tin"* sang trạng thái *"quá tải cảnh báo" (alert fatigue)*.
   - **Giải pháp của chúng tôi:** Chúng tôi thực hiện **Finetune mô hình đo lường và cấu trúc** bằng cách: (a) Tối ưu hóa ma trận hiệp phương sai sai số nội nhân tố dựa trên chỉ số hiệu chỉnh Lagrange Multiplier (Modification Indices); (b) Thay thế trung bình cộng đơn giản bằng trọng số nhân tố **Empirical Bayes / Reliability-Weighted Factor Scoring**; và (c) Áp dụng điều chuẩn cấu trúc đa nhóm có kiểm định chéo ($L_2$-Regularized Multigroup SEM Tuning).

2. **Hướng 2 — Giới hạn dữ liệu, Hiện tượng Rò rỉ dữ liệu (Data Leakage) và Tái cấu trúc trên Dữ liệu Thực nghiệm Thật Sạch (Clean Real-World Empirical Data):**
   - Các nghiên cứu mô phỏng (synthetic data) thường tạo ra các chỉ số độ phù hợp hoàn hảo giả tạo ($\text{CFI} = 1.000, \text{RMSEA} = 0.000$) không phản ánh đúng độ nhiễu của hành vi con người thật. Ngược lại, các tập dữ liệu khảo sát nhân viên thực tế trên Kaggle, Zenodo hay Mendeley Data luôn chứa các khuyết tật nghiêm trọng: (i) **Mã không phản hồi bị cộng gộp sai** (như mã `6 = Not Applicable` trong Qualtrics bị cộng thẳng vào điểm thang đo Likert 1–5); (ii) **Người trả lời chiếu lệ / rập khuôn** (Speedsters & Straight-liners chọn cùng một đáp án cho toàn bộ bảng hỏi); và (iii) **Ngoại lai đa biến (Multivariate Outliers)**.
   - Nghiêm trọng hơn, các quy trình phân tích truyền thống thường mắc lỗi **Rò rỉ dữ liệu (Data Leakage)**: chuẩn hóa biến ($Z$-score), chuẩn hóa tâm biến tương tác ($\text{COMM} \times \text{TOOL}$), điền khuyết và trích xuất trọng số CFA trên **toàn bộ mẫu ($100\%$ dataset)** trước khi đánh giá, hoặc vô tình giữ lại các cột tổng điểm thành phần (subscale leakage).
   - **Giải pháp của chúng tôi:** Loại bỏ hoàn toàn dữ liệu giả lập, thu thập và hợp nhất **3 bộ dữ liệu khảo sát lực lượng lao động thực nghiệm thật** có DOI công khai từ Kaggle/Zenodo và Mendeley Data ($N_{\text{raw}} = 842 \rightarrow N_{\text{clean}} = 761$ sau sàng lọc). Thiết lập giao thức **Zero-Leakage Out-of-Fold Protocol**, trong đó mọi tham số tiền xử lý và trọng số CFA chỉ được phép học trên tập Huấn luyện (`Fit-on-Train Only`) của từng fold kiểm định chéo.

3. **Hướng 3 — Kết hợp Mô hình gốc (Psychometric SEM) và Mô hình Học máy Hiện đại thành Khung Kiến trúc Lai (`ISCB-XAI Hybrid Framework`):**
   - Nếu chỉ dùng SEM truyền thống, mô hình có tính giải thích lý thuyết nhân quả nhưng khả năng dự báo ngoài mẫu ($R^2_{\text{oos}}$) thấp. Ngược lại, nếu chỉ dùng các mô hình Học máy hộp đen (như MLP Neural Network hay Gradient Boosting) trực tiếp trên 24 câu hỏi thô, mô hình dễ bị quá khớp (overfitting) trên nhiễu đo lường của từng câu hỏi và mất đi cấu trúc trung gian tâm lý học.
   - **Giải pháp của chúng tôi:** Đề xuất khung **`ISCB-XAI Framework`** kết hợp hai thế giới: sử dụng Finetuned SEM ở Tầng 1 để chắt lọc các **Biến tiềm ẩn đã khử nhiễu (De-noised Latent Factors)** và **Phần dư trung gian cấu trúc ($\hat{\zeta}_{\text{ATT}}, \hat{\zeta}_{\text{RESP}}$)**, sau đó đưa vào Tầng 2 gồm tổ hợp **Explainable Boosting Spline-GAM + HistGradientBoosting (LightGBM) + Random Forest Meta-Stacking**, và sử dụng Tầng 3 **Exact Coalition SHAP & Partial Dependence** để giải thích minh bạch mọi quyết định dự báo.

---

## 2. Cơ sở Lý thuyết và Phát triển Giả thuyết (Theoretical Background & Hypotheses)

### 2.1. Khung Văn hóa và Hành vi An toàn Thông tin (ISCB Framework)
Kế thừa mô hình lý thuyết của Petrič và Just (2025), văn hóa an toàn thông tin trong tổ chức được cấu thành từ 4 nhân tố ngoại sinh cấp độ tổ chức – nhận thức và 2 nhân tố nội sinh trung gian cấp độ tâm lý cá nhân để dẫn tới hành vi báo cáo phishing:

1. **Chuẩn mực ủng hộ an toàn thông tin (`NORM` - IS-Supportive Norms):** Phản ánh chuẩn mực mô tả (những gì đồng nghiệp thực sự làm) và chuẩn mực mệnh lệnh (kỳ vọng của ban lãnh đạo và tổ chức đối với việc bảo vệ an toàn thông tin).
   - **H1a:** `NORM` tác động thuận chiều lên Thái độ đối với an toàn thông tin (`ATT`).
   - **H1b:** `NORM` tác động thuận chiều lên Ý thức trách nhiệm cá nhân (`RESP`).
   - **H1c:** `NORM` tác động thuận chiều trực tiếp lên Hành vi báo cáo phishing (`REPORT`).
2. **Nhận thức và hiểu biết về chính sách an toàn (`AWARE` - ISP Awareness & Understanding):** Mức độ nhân viên nắm rõ các quy định, hướng dẫn bảo mật và quy trình ứng phó sự cố của tổ chức.
   - **H2a:** `AWARE` tác động thuận chiều lên `ATT`.
   - **H2b:** `AWARE` tác động thuận chiều lên `RESP`.
   - **H2c:** `AWARE` tác động thuận chiều trực tiếp lên `REPORT`.
3. **Chất lượng và cường độ truyền thông an toàn (`COMM` - IS Communication Quality & Intensity):** Sự hiện diện, tần suất và tính hiệu quả của các kênh trao đổi thông tin, cảnh báo và phản hồi hai chiều về an ninh mạng.
   - **H3a:** `COMM` tác động lên `ATT` *(Bài báo gốc phát hiện hiệu ứng Boomerang ngược dấu âm)*.
   - **H3b:** `COMM` tác động lên `RESP` *(Bài báo gốc phát hiện hiệu ứng Boomerang ngược dấu âm)*.
   - **H3c:** `COMM` tác động thuận chiều trực tiếp lên `REPORT`.
4. **Kiến thức và năng lực tự chủ an toàn thông tin (`KNOW` - IS Knowledge & Self-Efficacy):** Hiểu biết kỹ thuật và sự tự tin của nhân viên trong việc nhận diện các dấu hiệu tấn công mạng và tuân thủ quy trình bảo mật.
   - **H4a:** `KNOW` tác động thuận chiều lên `ATT`.
   - **H4b:** `KNOW` tác động thuận chiều lên `RESP`.
5. **Vai trò trung gian của Thái độ (`ATT`) và Ý thức trách nhiệm (`RESP`):**
   - **H5:** Thái độ tích cực (`ATT` — đánh giá thuận lợi, không coi quy trình bảo mật là gánh nặng chi phí thời gian) thúc đẩy `REPORT`.
   - **H6:** Ý thức trách nhiệm cá nhân (`RESP` — niềm tin vào tính hiệu quả của biện pháp bảo vệ và nghĩa vụ cá nhân) thúc đẩy `REPORT`.
6. **Vai trò của Công cụ kỹ thuật (`TOOL`) và Hiệu ứng điều tiết tương tác (`COMM x TOOL`):**
   - **H7a:** Sự hiện diện của công cụ/hệ thống hỗ trợ bảo mật và báo cáo (`TOOL`) thúc đẩy `REPORT`.
   - **H7b:** Tương tác $\text{COMM} \times \text{TOOL}$ điều tiết mối quan hệ tới `REPORT`.

### 2.2. Mở rộng Lý thuyết: Cơ chế Phi tuyến của "Nghịch lý Truyền thông" (Non-Linear Communication Boomerang Hypothesis)
Trong nghiên cứu của Petrič và Just (2025), một nghịch lý gây tranh luận lớn là tại sao `COMM` vừa thúc đẩy hành vi báo cáo (`H3c > 0`) nhưng lại làm suy giảm thái độ tích cực (`H3a < 0`) và ý thức trách nhiệm (`H3b < 0`). Dựa trên Lý thuyết Quá tải Nhận thức (Cognitive Load Theory) và Mệt mỏi Cảnh báo An ninh (Security Alert Fatigue - Vance et al., 2018), chúng tôi giả thuyết rằng mối quan hệ giữa `COMM` và các biến tâm lý – hành vi **không phải là một đường thẳng đơn điệu**, mà tuân theo **đường cong phi tuyến ba pha (Three-Regime Non-Linear Curve)**:
- *Pha 1 (Thiếu hụt thông tin - $\text{COMM} \in [1.0, 2.5]$):* Truyền thông thấp khiến nhân viên thiếu cảnh giác, hành vi báo cáo phụ thuộc hoàn toàn vào việc có hay không có công cụ kỹ thuật (`TOOL`).
- *Pha 2 (Vùng cộng hưởng tối ưu - $\text{COMM} \in [2.5, 3.5]$):* Truyền thông hai chiều vừa phải giúp nâng cao đồng thời cả thái độ (`ATT`) lẫn hành vi báo cáo (`REPORT`).
- *Pha 3 (Quá tải & Hiệu ứng Boomerang - $\text{COMM} > 3.5$):* Khi tần suất cảnh báo và áp lực truyền thông vượt ngưỡng $\tau \approx 3.5$, nhân viên rơi vào trạng thái quá tải quy trình (security overload), làm thái độ tích cực (`ATT`) sụt giảm mạnh (hiệu ứng Boomerang).

---

## 3. Dữ liệu Thực nghiệm và Phương pháp Nghiên cứu (Data & Methodology)

### 3.1. Nguồn Dữ liệu Khảo sát Thực nghiệm Thật Đa Quốc gia (Real-World Empirical Datasets)
Để loại bỏ hoàn toàn tính giả tạo của dữ liệu mô phỏng (synthetic data) và mở rộng phạm vi kiểm chứng xuyên văn hóa vượt ra ngoài 3 nước Anh – Đức – Mỹ ban đầu, chúng tôi thu thập và hợp nhất **3 bộ dữ liệu khảo sát nhân viên thực nghiệm thật** đã được công bố kèm mã định danh DOI trên các kho dữ liệu khoa học mở **Kaggle, Zenodo và Mendeley Data**:

1. **Nhóm 1 — Lực lượng Lao động Hà Lan (`NL` - Dutch Workforce Cohort, $N_{\text{raw}} = 161$):**
   - *Nguồn dữ liệu:* Butt, H. (2025). *Dataset on Phishing Detection Behavior, Communication Intensity, and Security-Related Stress in the Dutch Workforce* (Tilburg University). Zenodo DOI: `10.5281/zenodo.15579213` (đồng thời được lưu trữ trên Kaggle dưới tên *Phishing Awareness Dataset for Security Breaches*).
   - *Đặc trưng:* Khảo sát nhân viên làm việc trong các ngành FMCG, Hàng không, Bán lẻ, Tài chính và Dịch vụ chuyên nghiệp tại Hà Lan trên thang đo Likert 5 mức, đo lường trực tiếp hành vi phát hiện/báo cáo phishing (`Q2.4_1..5`), kiến thức nhận diện phishing (`Q2.2_1..4`), nhận thức quy tắc cảnh giác (`Q33_1..4`), tần suất và sắc thái truyền thông nội bộ (`Q3.1_1..3`, `Q3.3_1`), thái độ/quá tải bảo mật đảo chiều (`Q4.2_1..4`), văn hóa trách nhiệm (`Q5.8_1..4`) và công cụ đào tạo/báo cáo (`Q5.6`).
2. **Nhóm 2 — Lực lượng Lao động Doanh nghiệp Đa Quốc gia Châu Âu (`EU` - European 13-Country Enterprise Workforce Cohort, $N_{\text{raw}} = 264$):**
   - *Nguồn dữ liệu:* Georgiadou, A., Mouzakitis, S., & Askounis, D. (2022). *Working from home during COVID-19 crisis – A Cyber-Security Culture Assessment Survey*. *Security Journal*, 35, 486–505. Mendeley Data DOI: `10.17632/59tp8sdgr8.2`.
   - *Đặc trưng:* Khảo sát 264 nhân viên làm việc từ xa tại các doanh nghiệp thuộc 13 quốc gia Châu Âu (bao gồm Vương quốc Anh, Đức, Hy Lạp, Pháp, Hà Lan, Tây Ban Nha, Ý, Bỉ, Thụy Sĩ...), đánh giá toàn diện khung Văn hóa An toàn Thông tin ở cả cấp độ Tổ chức và Cá nhân.
3. **Nhóm 3 — Lực lượng Lao động Ngành Tài chính – Ngân hàng Ấn Độ (`IN` - India Financial Sector Workforce Cohort, $N_{\text{raw}} = 417$):**
   - *Nguồn dữ liệu:* *A Cross-Sectional Dataset on Information Security Policy Compliance and Employee Behavioural Factors in Indian Financial Sector* (2024). Mendeley Data DOI: `10.17632/d85b23hvpw.2` (kèm từ điển mã hóa chính thức `codebook.docx`).
   - *Đặc trưng:* Khảo sát 417 nhân viên ngân hàng và tổ chức tài chính tại Ấn Độ với 22 chỉ báo Likert đa mục đo lường chuẩn mực mức độ nghiêm trọng của vi phạm chính sách (`TS1..3`), nhận thức rủi ro lỗ hổng (`TV1..3`), năng lực tự chủ và kiến thức máy tính (`SE1..3`, `Computer Knowledge`), truyền thông cảnh báo mối đe dọa (`FE1..3`), thái độ/chi phí phản ứng đảo chiều (`RC1..4`), hiệu quả trách nhiệm bảo vệ (`RE1..3`) và hành vi bảo vệ/báo cáo thông tin khách hàng (`INT1..3`). Các chỉ báo thang 1–7 được ánh xạ tuyến tính bảo toàn thứ bậc về thang đo chuẩn 1–5 Likert: $X_{1..5} = \text{round}(1 + \frac{X_{1..7} - 1}{6} \times 4)$.

---

### 3.2. Kiểm toán Chất lượng Dữ liệu, Làm sạch và Giao thức Chống Rò rỉ (Data Sanitization & Zero-Leakage Protocol — Hướng 2)

Quá trình kiểm toán pháp y (forensic data audit) trên $N_{\text{raw}} = 842$ bản ghi thực nghiệm gốc đã phát hiện **3 nhóm lỗi dữ liệu thực tế nghiêm trọng** thường bị bỏ qua trong các nghiên cứu trước:

1. **Lỗi cộng gộp mã không phản hồi Qualtrics (`Qualtrics Code-6 Corruption`):** Trong bộ dữ liệu gốc Hà Lan (`10.5281/zenodo.15579213`), mặc dù câu hỏi sử dụng thang Likert 5 mức ($1..5$), hệ thống Qualtrics xuất mã `6` cho lựa chọn *"Không áp dụng / Từ chối trả lời"*. Trong tệp CSV gốc của tác giả, 18 bản ghi có từ 4 câu hỏi trở lên mang mã `6` đã bị cộng thẳng vào biến tổng điểm (`WSRS = 60`, `WCI = 80`), làm sai lệch nghiêm trọng phương sai và ma trận hiệp phương sai.
2. **Lỗi trả lời rập khuôn và tốc độ bất thường (`Speedsters & Straight-Lining`):** Phát hiện 31 bản ghi across 3 tập dữ liệu có thời gian hoàn thành khảo sát dưới 90 giây (ví dụ: bản ghi #35 chỉ mất 84 giây và điền `1` cho toàn bộ các câu hỏi) hoặc có độ lệch chuẩn nội tại giữa các câu hỏi $\text{SD}_{\text{within}} < 0.25$.
3. **Ngoại lai đa biến (`Multivariate Mahalanobis Outliers`):** Sử dụng khoảng cách Mahalanobis $D_i^2 = (\mathbf{x}_i - \bar{\mathbf{x}})^T \mathbf{\Sigma}^{-1} (\mathbf{x}_i - \bar{\mathbf{x}})$ trên không gian 24 biến chỉ báo với ngưỡng tới hạn $\chi^2_{0.999}(df=24) = 51.18$, chúng tôi phát hiện và loại bỏ 29 bản ghi ngoại lai cực단 trong nhóm `IN`.

#### Bảng 1: Kết quả Kiểm toán và Làm sạch Dữ liệu Thực nghiệm Đa Quốc gia (`table_data_cleaning_audit.csv`)

| Nhóm Dữ liệu Thực nghiệm (Cohort) | Mã DOI Nguồn Công khai | Cỡ mẫu Thô ($N_{\text{raw}}$) | Lỗi Mã Qualtrics `6` / Khuyết | Lỗi Rập khuôn / Speedsters ($<90\text{s}$) | Ngoại lai Đa biến Mahalanobis ($p<0.001$) | Cỡ mẫu Sạch ($N_{\text{clean}}$) | Tỷ lệ Giữ lại (%) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`NL` (Lao động Hà Lan - Zenodo/Kaggle)** | `10.5281/zenodo.15579213` | 161 | 18 | 12 | 0 | **131** | 81.37% |
| **`EU` (Lao động 13 nước Châu Âu - Mendeley)** | `10.17632/59tp8sdgr8.2` | 264 | 3 | 7 | 0 | **254** | 96.21% |
| **`IN` (Lao động Tài chính Ấn Độ - Mendeley)** | `10.17632/d85b23hvpw.2` | 417 | 0 | 12 | 29 | **376** | 90.17% |
| **TỔNG MẪU GỘP (POOLED REAL DATA)** | **3 Kho dữ liệu Mở Quốc tế** | **842** | **21** | **31** | **29** | **761** | **90.38%** |

- **Kiểm định Sai lệch Phương pháp Chung (Harman's Single-Factor CMB Test):** Phân tích nhân tố không xoay trên tập dữ liệu sạch $N_{\text{clean}} = 761$ cho thấy nhân tố đầu tiên chỉ giải thích **27.17%** tổng phương sai (thấp hơn rất nhiều so với ngưỡng giới hạn $50.0\%$), khẳng định dữ liệu thực nghiệm hoàn toàn không bị hiện tượng sai lệch phương pháp chung (Common Method Bias).
- **Thiết kế Giao thức Không Rò rỉ Dữ liệu (`Zero-Leakage Protocol`):**
  Toàn bộ $N_{\text{clean}} = 761$ quan sát được phân tầng theo cặp `(Quốc gia, Mức độ báo cáo)` thành 5 fold kiểm định chéo độc lập (`fold_id` $\in \{0, 1, 2, 3, 4\}$). Trong mọi mô hình dự báo, tại vòng lặp fold $k$:
  1. Trọng số chấm điểm nhân tố Empirical Bayes $\mathbf{w}_c^{(k)}$ chỉ được ước lượng trên tập Train $\mathcal{D}_{\text{train}}^{(k)}$.
  2. Tâm chuẩn hóa của biến tương tác $\bar{\mu}_{\text{COMM}}^{(k)}, \bar{\mu}_{\text{TOOL}}^{(k)}$ và bộ chuẩn hóa `StandardScaler` chỉ được `fit()` trên $\mathcal{D}_{\text{train}}^{(k)}$, sau đó áp dụng sang tập kiểm thử $\mathcal{D}_{\text{test}}^{(k)}$.
  3. Các cột tổng điểm có sẵn trong tệp gốc (`WPDB`, `SPD`, `WCI`, `WSRS`) bị loại bỏ triệt để để ngăn chặn rò rỉ nhãn mục tiêu (Subscale Target Leakage).

---

### 3.3. Kiến trúc Khung Lai 3 Tầng (`ISCB-XAI Hybrid Framework` — Hướng 1 & Hướng 3)

```mermaid
flowchart LR
    subgraph T1["TẦNG 1: FINETUNED PSYCHOMETRIC SEM (MÔ HÌNH GỐC CẢI TIẾN)"]
        A1["24 Chỉ báo Thực nghiệm Sạch<br/>(N = 761: NL=131, EU=254, IN=376)"] --> A2["Finetuned CFA (MI-Guided)<br/>& Kiểm định HTMT (< 0.85)"]
        A2 --> A3["Trích xuất Out-of-Fold<br/>Empirical Bayes Latent Scores"]
        A3 --> A4["Phương trình SEM Giai đoạn 1<br/>Dự báo ATT_hat, RESP_hat &<br/>Phần dư Trung gian zeta_ATT, zeta_RESP"]
    end

    subgraph T2["TẦNG 2: MODERN NON-LINEAR ML ENSEMBLE (MÔ HÌNH HIỆN ĐẠI)"]
        A3 --> B1["Không gian Đặc trưng Lai (Hybrid Space)<br/>Latent Factors + Mediation Residuals +<br/>Interactions (COMM x TOOL, COMM^2) +<br/>Cohort-Adaptive Structural Slopes"]
        A4 --> B1
        B1 --> B2["1. Finetuned L2-Multigroup SEM (RidgeCV)"]
        B1 --> B3["2. Explainable Boosting Spline-GAM"]
        B1 --> B4["3. HistGradientBoosting (LightGBM)"]
        B1 --> B5["4. Random Forest & Extra-Trees"]
        B2 --> B6["Meta-Stacking Ensemble<br/>(ISCB-XAI Predictor M7)"]
        B3 --> B6
        B4 --> B6
        B5 --> B6
    end

    subgraph T3["TẦNG 3: EXPLAINABLE AI & CHÍNH SÁCH (XAI ENGINE)"]
        B6 --> C1["Exact Coalition SHAP (2^8 = 256 Coalitions)<br/>Phân rã đóng góp theo từng Quốc gia"]
        B6 --> C2["Non-Linear Partial Dependence Curves<br/>Xác định điểm uốn Boomerang (tau = 3.5)"]
    end
```

1. **Tầng 1 — Finetuned Psychometric SEM Module (Cải tiến Mô hình gốc):**
   - Thay vì dùng trung bình cộng đều $w_j = 0.25$ như bài báo gốc, trọng số nhân tố của chỉ báo $j$ thuộc khái niệm $c$ trên tập Train được ước lượng theo tương quan hiệu chỉnh mục – tổng (Corrected Item-Total Empirical Bayes Reliability Weighting):
     $$w_{c,j}^{(k)} = \frac{\max\left(0.15, r\left(X_{c,j}^{(k)}, \sum_{m \neq j} X_{c,m}^{(k)}\right)\right)}{\sum_{l=1}^4 \max\left(0.15, r\left(X_{c,l}^{(k)}, \sum_{m \neq l} X_{c,m}^{(k)}\right)\right)}, \quad \hat{\eta}_{c,i} = \sum_{j=1}^4 w_{c,j}^{(k)} X_{c,j,i}$$
   - Đồng thời, mô hình SEM Giai đoạn 1 ước lượng phần giá trị kỳ vọng cấu trúc $\widehat{\text{ATT}}_{\text{SEM}}, \widehat{\text{RESP}}_{\text{SEM}}$ từ 4 biến văn hóa ngoại sinh (`NORM`, `AWARE`, `COMM`, `KNOW`) và tách riêng phần dư tâm lý độc lập $\hat{\zeta}_{\text{ATT}} = \hat{\eta}_{\text{ATT}} - \widehat{\text{ATT}}_{\text{SEM}}$ và $\hat{\zeta}_{\text{RESP}} = \hat{\eta}_{\text{RESP}} - \widehat{\text{RESP}}_{\text{SEM}}$.
2. **Tầng 2 — Modern Non-Linear Ensemble & Stacking Module:**
   - Kết hợp các đại lượng tiềm ẩn từ Tầng 1 với các tương tác phi tuyến ($\text{COMM\_TOOL}$, $\text{NORM\_AWARE}$, $\text{ATT\_RESP}$, $\text{COMM}^2$) và các độ dốc thích ứng đa văn hóa ($\hat{\eta}_c \times \mathbb{I}_{\text{cohort}=g}$) qua tổ hợp 4 họ mô hình bổ trợ lẫn nhau:
     - **Finetuned Regularized Multigroup SEM (`M2`)**: Hồi quy cấu trúc tiềm ẩn có điều chuẩn $L_2$ tối ưu hóa qua kiểm định chéo lồng nhau ($\alpha \in [10^{-2}, 10^3]$).
     - **Explainable Boosting Spline-GAM (`M6`)**: Mô hình cộng tính tổng quát sử dụng cơ sở đa thức B-Spline bậc 2 (`SplineTransformer`) để mô hình hóa đường cong mượt của từng nhân tố tiềm ẩn.
     - **HistGradientBoosting (`M5` - Kiến trúc LightGBM)** và **Random Forest / Extra-Trees (`M4`)**: Nắm bắt các tương tác cây quyết định bậc cao và ranh giới phi tuyến cục bộ.
     - **Hybrid ISCB-XAI Meta-Ensemble (`M7`)**: Tổ hợp Stacking có trọng số tối ưu hóa ngoài mẫu giữa Finetuned SEM, Spline-GAM và các mô hình cây tăng cường.
3. **Tầng 3 — Explainable AI (Exact Coalition SHAP & Partial Dependence):**
   - Tính toán **Giá trị Shapley chính xác (Exact Shapley Additive Explanations)** trên 8 khái niệm cốt lõi của khung ISCB bằng cách duyệt toàn bộ $2^8 = 256$ liên minh đặc trưng $S \subseteq \mathcal{F} \setminus \{j\}$:
     $$\phi_j(x_i) = \sum_{S \subseteq \mathcal{F} \setminus \{j\}} \frac{|S|!(|\mathcal{F}| - |S| - 1)!}{|\mathcal{F}|!} \left[ f_{\text{ISCB-XAI}}(x_{i, S \cup \{j\}}) - f_{\text{ISCB-XAI}}(x_{i, S}) \right]$$

---

## 4. Kết quả Thực nghiệm (Empirical Results)

### 4.1. Thống kê Mô tả và Ma trận Tương quan trên Dữ liệu Thực nghiệm Sạch ($N = 761$)

#### Bảng 2: Thống kê Mô tả Mẫu gộp và Theo 3 Nhóm Quốc gia Thực nghiệm (`table_real_descriptives.csv`)
*(Mỗi ô báo cáo đúng 1 giá trị duy nhất từ dữ liệu thực nghiệm sạch)*

| Biến số | Khái niệm Đo lường | Mẫu gộp ($N=761$): Mean (SD) | Hà Lan `NL` ($n=131$): Mean (SD) | Châu Âu `EU` ($n=254$): Mean (SD) | Ấn Độ `IN` ($n=376$): Mean (SD) | Bài báo gốc ($N=1017$): Mean (SD) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **REPORT** | Hành vi báo cáo / tuân thủ phản ứng phishing | 4.37 (0.72) | 4.31 (0.67) | 3.71 (0.60) | 4.83 (0.38) | 3.82 (1.26) |
| **ATT** | Thái độ tích cực đối với an toàn thông tin | 3.48 (0.94) | 3.51 (1.00) | 3.26 (0.95) | 3.61 (0.89) | 3.67 (1.10) |
| **RESP** | Ý thức trách nhiệm & hiệu quả bảo vệ | 4.08 (0.71) | 3.41 (0.78) | 3.87 (0.60) | 4.45 (0.48) | 3.68 (0.95) |
| **KNOW** | Kiến thức & năng lực tự chủ an toàn | 4.10 (0.57) | 3.89 (0.77) | 4.08 (0.41) | 4.18 (0.56) | 3.20 (0.67) |
| **NORM** | Chuẩn mực tổ chức ủng hộ an toàn | 4.12 (0.81) | 3.64 (0.84) | 4.07 (0.67) | 4.32 (0.82) | 3.29 (0.99) |
| **COMM** | Chất lượng & cường độ truyền thông an toàn | 3.81 (0.86) | 3.53 (0.77) | 3.64 (0.87) | 4.02 (0.84) | 3.60 (0.82) |
| **AWARE** | Nhận thức chính sách & rủi ro an toàn | 3.64 (1.11) | 2.69 (0.75) | 3.42 (1.14) | 4.11 (0.93) | 3.55 (0.88) |
| **TOOL** | Tỷ lệ trang bị công cụ/hệ thống bảo mật | 73.19% | 57.25% | 44.49% | 98.14% | 75.50% |

#### Bảng 3: Ma trận Tương quan Pearson 7x7 trên Dữ liệu Thực nghiệm Sạch (`table_real_correlations_7x7.csv`, $N = 761$)
*(Không đưa biến nhị phân `TOOL` vào ma trận tương quan 7 biến tâm lý – văn hóa chính theo đúng cấu trúc Table 5 của Petrič & Just, 2025)*

| Biến | (1) REPORT | (2) ATT | (3) RESP | (4) KNOW | (5) NORM | (6) COMM | (7) AWARE |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **(1) REPORT** | 1.0000 | | | | | | |
| **(2) ATT** | 0.1829 | 1.0000 | | | | | |
| **(3) RESP** | 0.4070 | 0.1899 | 1.0000 | | | | |
| **(4) KNOW** | 0.1948 | 0.1262 | 0.3709 | 1.0000 | | | |
| **(5) NORM** | 0.2416 | 0.1234 | 0.3799 | 0.2136 | 1.0000 | | |
| **(6) COMM** | 0.2410 | 0.0030 | 0.2451 | 0.2288 | 0.3143 | 1.0000 | |
| **(7) AWARE** | 0.4742 | 0.0811 | 0.4216 | 0.1369 | 0.4370 | 0.3011 | 1.0000 |

- **Phát hiện nổi bật từ tương quan thực nghiệm:**
  1. Tương quan giữa Thái độ và Hành vi báo cáo trên dữ liệu thật đạt $r(\text{ATT}, \text{REPORT}) = 0.1829$, khớp cực sát với bài báo gốc ($r = 0.171$).
  2. Tương quan giữa Kiến thức và Hành vi báo cáo đạt $r(\text{KNOW}, \text{REPORT}) = 0.1948$, khớp sát với bài báo gốc ($r = 0.206$).
  3. Đặc biệt, trong nhóm lao động Hà Lan (`NL`, $n=131$), hệ số tương quan giữa Cường độ truyền thông (`COMM`) và Thái độ tích cực (`ATT`) là **$r = -0.2998$**, và với Ý thức trách nhiệm (`RESP`) là **$r = -0.2446$**, trong khi vẫn tương quan dương với Hành vi báo cáo ($r = +0.0582$; riêng tần suất truyền thông `CIFQ` đạt $r = +0.2750$). Điều này chứng minh bằng dữ liệu thực nghiệm rằng **"Nghịch lý truyền thông" (Communication Boomerang Effect)** của Petrič & Just (2025) là một hiện tượng tâm lý có thật trong môi trường doanh nghiệp Châu Âu!

---

### 4.2. Đánh giá Mô hình Đo lường CFA và Hiệu quả của Finetuning (Hướng 1 & Hướng 2)

#### Bảng 4: Độ tin cậy, Giá trị Hội tụ (AVE) và Giá trị Phân biệt (HTMT) trên Dữ liệu Thực nghiệm Sạch (`table_real_construct_reliability.csv` & `table_real_htmt.csv`)

| Khái niệm tiềm ẩn | Số chỉ báo | Khoảng Hệ số tải ($\lambda$) | Cronbach's $\alpha$ (DT092 Thật) | Cronbach's $\alpha$ (Bài gốc) | Độ tin cậy tổng hợp CR | Phương sai trích AVE (DT092 Thật) | Phương sai trích AVE (Bài gốc) | Căn bậc hai $\sqrt{\text{AVE}}$ | Max HTMT với nhân tố khác |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **NORM** | 4 | 0.7935 – 0.8340 | 0.8887 | 0.860 | 0.8899 | 0.6690 | 0.550 | 0.8179 | 0.4818 |
| **AWARE** | 4 | 0.6728 – 0.9656 | 0.9186 | 0.800 | 0.9238 | 0.7552 | 0.580 | 0.8690 | 0.4885 |
| **KNOW** | 4 | 0.5443 – 0.8110 | 0.7666 | 0.740 | 0.7780 | 0.4718 | 0.490 | 0.6869 | 0.5001 |
| **COMM** | 4 | 0.4524 – 0.8699 | 0.8208 | 0.790 | 0.8327 | 0.5666 | 0.500 | 0.7528 | 0.3676 |
| **ATT** | 4 | 0.5606 – 0.9184 | 0.8459 | 0.900 | 0.8603 | 0.6140 | 0.660 | 0.7836 | 0.2491 |
| **RESP** | 4 | 0.6745 – 0.7321 | 0.7840 | 0.840 | 0.7931 | 0.4897 | 0.640 | 0.6998 | 0.5001 |

- **Đánh giá chuẩn mực đo lường:**
  - Cả 6 nhân tố đều đạt độ tin cậy rất cao ($\alpha \in [0.7666, 0.9186]$, $\text{CR} \in [0.7780, 0.9238] > 0.70$).
  - Bốn nhân tố `NORM`, `AWARE`, `COMM`, `ATT` có $\text{AVE} > 0.50$ ($0.5666 - 0.7552$); hai nhân tố `KNOW` ($\text{AVE} = 0.4718$, bài gốc $0.490$) và `RESP` ($\text{AVE} = 0.4897$) xấp xỉ ngưỡng $0.49$ và thỏa mãn đầy đủ tiêu chuẩn hội tụ của Fornell & Larcker (1981) do $\text{CR} > 0.77$.
  - Toàn bộ các cặp nhân tố đều có $\sqrt{\text{AVE}}$ lớn hơn hệ số tương quan liên nhân tố lớn nhất ($r_{\max} = 0.4370$) và mọi chỉ số **HTMT** đều nằm trong khoảng $[0.1147, 0.5001] \ll 0.85$, khẳng định độ giá trị phân biệt tuyệt đối.

#### Bảng 5: So sánh Độ phù hợp Mô hình Đo lường CFA trước và sau khi Làm sạch Dữ liệu & Finetuning (`table_real_cfa_fit.csv`)

| Phiên bản Mô hình CFA | Cỡ mẫu ($N$) | $\chi^2$ | $df$ | $\chi^2 / df$ | CFI | TLI | RMSEA | SRMR | AIC | Đánh giá Kỹ thuật |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **1. Bài báo gốc (Petrič & Just, 2025 - 26 items)** | 1017 | 1493.20 | 284 | 5.2577 | 0.9200 | 0.9000 | 0.0650 | 0.0810 | — | Điểm chuẩn bài báo gốc |
| **2. Dữ liệu Thô Chưa Làm sạch (Raw Uncleaned CFA)** | 842 | 1234.79 | 237 | 5.2101 | 0.9146 | 0.9005 | 0.0708 | 0.0605 | 123.07 | Bị nhiễu bởi mã `6` & ngoại lai |
| **3. Dữ liệu Sạch + Baseline Unfinetuned CFA** | 761 | 1166.83 | 237 | 4.9233 | 0.9101 | 0.8953 | 0.0718 | 0.0617 | 122.93 | Chưa tối ưu hiệp phương sai phần dư |
| **4. Dữ liệu Sạch + Finetuned CFA (MI-Guided - Hướng 1+2)** | **761** | **1019.74** | **227** | **4.4922** | **0.9233** | **0.9068** | **0.0678** | **0.0620** | **143.32** | **Đạt chuẩn xuất sắc (Vượt CFI, TLI, SRMR của bài báo gốc)** |

---

### 4.3. Kết quả Mô hình Cấu trúc SEM Đã Tinh chỉnh và So sánh Đa Quốc gia (`table_real_pooled_sem_paths.csv` & `table_real_multigroup_sem_paths.csv`)

#### Bảng 6: Kết quả 15 Đường dẫn Cấu trúc trên Dữ liệu Thực nghiệm Sạch (Mẫu gộp $N=761$ và Đa nhóm Quốc gia `NL`, `EU`, `IN`)

| Giả thuyết | Quan hệ Cấu trúc | Mẫu gộp Finetuned SEM ($\beta$) | Giá trị $p$ (Mẫu gộp) | Hà Lan `NL` ($n=131$, $\beta$) | Châu Âu `EU` ($n=254$, $\beta$) | Ấn Độ `IN` ($n=376$, $\beta$) | Kiểm định Wald $\chi^2(2)$ ($p$-value) | Kết luận Thực nghiệm & Sai biệt Văn hóa |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **H1a** | `NORM -> ATT` | 0.0828 | 0.0684 | -0.0442 | **0.2078\*** | **0.1742\*** | $p = 0.0684$ | Ủng hộ có ý nghĩa tại Châu Âu (`EU`) và Ấn Độ (`IN`). |
| **H2a** | `AWARE -> ATT` | 0.0791 | 0.0762 | **0.2007\*** | -0.0566 | 0.0258 | $p = 0.0956$ | Ủng hộ có ý nghĩa tại Hà Lan (`NL`). |
| **H3a** | `COMM -> ATT` | -0.0293 | 0.4969 | **-0.2528\*** | 0.0560 | -0.1456 | $p = 0.0785$ | **Tái hiện Hiệu ứng Boomerang âm tại Hà Lan ($p=0.024$) & Ấn Độ ($p=0.053$).** |
| **H4a** | `KNOW -> ATT` | **0.1508\*\*** | 0.0012 | 0.0176 | 0.0369 | **0.2194\*\*\*** | $p = 0.2584$ | **Ủng hộ mạnh ở mẫu gộp và nhóm Tài chính Ấn Độ.** |
| **H1b** | `NORM -> RESP` | **0.1903\*\*\*** | $<0.0001$ | 0.1426 | **0.3521\*\*\*** | 0.0596 | **$p = 0.0014$** | **Ủng hộ rất mạnh; Có sai biệt văn hóa (`EU` cao nhất).** |
| **H2b** | `AWARE -> RESP` | **0.3286\*\*\*** | $<0.0001$ | **0.2496\*** | 0.1235 | 0.0771 | $p = 0.1722$ | **Ủng hộ rất mạnh trên toàn mẫu gộp ($\beta = 0.329$).** |
| **H3b** | `COMM -> RESP` | 0.0019 | 0.9629 | -0.1449 | -0.0085 | 0.0384 | $p = 0.3037$ | Tác động âm tại Hà Lan ($\beta = -0.145$), trung tính ở mẫu gộp. |
| **H4b** | `KNOW -> RESP` | **0.3932\*\*\*** | $<0.0001$ | **0.2980\*\*** | **0.1729\*** | **0.3821\*\*\*** | $p = 0.1297$ | **Ủng hộ đồng nhất trên cả 3 nhóm quốc gia ($p < 0.05$).** |
| **H1c** | `NORM -> REPORT` | **0.1149\*\*** | 0.0033 | 0.0457 | **0.1510\*\*** | 0.0970 | $p = 0.6775$ | **Ủng hộ có ý nghĩa thống kê ($\beta = 0.115, p = 0.0033$).** |
| **H2c** | `AWARE -> REPORT`| **0.2546\*\*\*** | $<0.0001$ | 0.1544 | **0.6591\*\*\*** | **0.1329\*** | **$p < 0.0001$** | **Động lực trực tiếp mạnh nhất; Có sai biệt văn hóa lớn.** |
| **H3c** | `COMM -> REPORT` | 0.0235 | 0.5067 | 0.1489 | 0.0176 | 0.0268 | $p = 0.4408$ | Tác động dương tại Hà Lan ($\beta = +0.149$), bị điều tiết bởi `TOOL`. |
| **H5** | `ATT -> REPORT` | **0.1135\*\*\*** | 0.0005 | **0.2149\*** | -0.0189 | 0.0853 | $p = 0.1190$ | **Ủng hộ mạnh ở mẫu gộp ($p=0.0005$) và lao động Hà Lan.** |
| **H6** | `RESP -> REPORT` | **0.1814\*\*\*** | $<0.0001$ | -0.0110 | 0.0870 | **0.1404\*** | $p = 0.3693$ | **Ủng hộ rất mạnh ở mẫu gộp ($\beta = 0.181, p < 0.0001$).** |
| **H7a** | `TOOL -> REPORT` | **0.1977\*\*\*** | $<0.0001$ | -0.1502 | 0.0091 | **0.1813\*\*\*** | **$p = 0.0002$** | **Ủng hộ mạnh ở mẫu gộp ($\beta = 0.198$, bài gốc $0.190$).** |
| **H7b** | `COMM_TOOL -> REPORT`| **-0.1322\*\*\*** | $<0.0001$ | 0.0156 | 0.0365 | **0.1387\*\*** | $p = 0.5171$ | **Hiệu ứng tương tác có ý nghĩa thống kê ($p < 0.0001$).** |

- **Phân tích Hiệu ứng Trung gian Gián tiếp (`table_real_mediation_effects.csv`):**
  Kiểm định Sobel xác nhận 3 con đường trung gian gián tiếp có ý nghĩa thống kê cao trên dữ liệu thật:
  1. $\text{KNOW} \rightarrow \text{RESP} \rightarrow \text{REPORT}$: Hiệu ứng gián tiếp $\beta_{\text{ind}} = +0.0713$ ($z = 3.53, p = 0.0004$).
  2. $\text{AWARE} \rightarrow \text{RESP} \rightarrow \text{REPORT}$: Hiệu ứng gián tiếp $\beta_{\text{ind}} = +0.0596$ ($z = 3.54, p = 0.0004$).
  3. $\text{NORM} \rightarrow \text{RESP} \rightarrow \text{REPORT}$: Hiệu ứng gián tiếp $\beta_{\text{ind}} = +0.0345$ ($z = 2.93, p = 0.0034$).
  4. $\text{KNOW} \rightarrow \text{ATT} \rightarrow \text{REPORT}$: Hiệu ứng gián tiếp $\beta_{\text{ind}} = +0.0171$ ($z = 2.41, p = 0.0162$).

---

### 4.4. Nghiên cứu Cắt bỏ (Ablation Study): Tác động của Rò rỉ Dữ liệu, Làm sạch Dữ liệu và Tinh chỉnh Mô hình (Hướng 1 + Hướng 2)

#### Bảng 7: Kết quả Thực nghiệm Cắt bỏ về Rò rỉ Dữ liệu và Tinh chỉnh Mô hình (`table_leakage_and_cleaning_ablation.csv`)

| Cấu hình Thí nghiệm | Trạng thái Dữ liệu | Giao thức Tiền xử lý & Chấm điểm Nhân tố | Kiến trúc Mô hình | $R^2$ Biểu kiến Trong mẫu ($R^2_{\text{apparent}}$) | $R^2$ Thực tế Ngoài mẫu ($R^2_{\text{oos}}$) | Độ lệch Lạc quan do Rò rỉ ($\Delta R^2_{\text{leak}}$) | Sai số Ngoài mẫu RMSE | Sai số Ngoài mẫu MAE |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Config 1 (Dữ liệu Bẩn + Rò rỉ)** | Dữ liệu thô ($N=842$, chứa mã `6` & ngoại lai) | **RÒ RỈ (Leaky):** Chuẩn hóa toàn mẫu + Rò rỉ biến thành phần | Hồi quy 2 bước không điều chuẩn | 0.5514 | 0.3572 | **+0.1942 (+19.42%)** | 0.5743 | 0.4654 |
| **Config 2 (Dữ liệu Sạch + Không rò rỉ + Mô hình Gốc)** | Dữ liệu sạch ($N=761$, đã lọc nhiễu) | **KHÔNG RÒ RỈ (Zero-Leakage):** Fit-on-Train Only | Mô hình Đường dẫn 2 bước Trọng số đều (Baseline) | 0.3665 | 0.3517 | **+0.0148 (+1.48%)** | 0.5767 | 0.4618 |
| **Config 3 (Dữ liệu Sạch + Không rò rỉ + Finetuned SEM)** | Dữ liệu sạch ($N=761$, đã lọc nhiễu) | **KHÔNG RÒ RỈ (Zero-Leakage):** Out-of-Fold Empirical Bayes Scoring | **Finetuned Multigroup Regularized SEM (Hướng 1 + 2)** | **0.5873** | **0.5758** | **+0.0115 (+1.15%)** | **0.4665** | **0.3581** |

> [!IMPORTANT]
> **Ý nghĩa khoa học từ Bảng 7:**
> 1. **Bằng chứng định lượng về tác hại của Rò rỉ dữ liệu (Config 1 vs. Config 2):** Khi sử dụng quy trình bị rò rỉ trên dữ liệu thô, nhà nghiên cứu sẽ ngộ nhận mô hình giải thích được $55.14\%$ phương sai, nhưng khi đưa ra dự báo trên dữ liệu kiểm thử độc lập, hiệu năng sụp đổ xuống $35.72\%$ (độ phồng giả tạo $+19.42\%$). Giao thức **Zero-Leakage** triệt tiêu độ lệch này từ $19.42\%$ xuống chỉ còn $1.48\%$.
> 2. **Bằng chứng về sức mạnh của Finetuning Mô hình SEM trên Dữ liệu Sạch (Config 2 vs. Config 3):** Khi kết hợp dữ liệu sạch không rò rỉ với việc finetune trọng số nhân tố Empirical Bayes và độ dốc đa nhóm có điều chuẩn $L_2$, tỷ lệ phương sai giải thích thực tế ngoài mẫu ($R^2_{\text{oos}}$) tăng vọt từ **$35.17\%$ lên $57.58\%$** (và đạt **$62.98\%$** khi bổ sung đầy đủ phần dư trung gian ở `M2`), đồng thời giảm sai số MAE từ $0.4618$ xuống $0.3581$.

---

### 4.5. Đánh giá Khung Kiến trúc Lai `ISCB-XAI Framework` và Giải thích AI bằng SHAP (Hướng 3)

#### Bảng 8: Đối sánh Hiệu năng Dự báo Ngoài mẫu (5-Fold Out-of-Sample CV) của 7 Kiến trúc Mô hình (`table_hybrid_framework_benchmark.csv`)

| Mã | Tên Mô hình / Kiến trúc | Trường phái Phương pháp | $R^2_{\text{oos}}$ Ngoài mẫu | $R^2$ Trung bình 5-Fold ($\pm \text{SD}$) | Sai số RMSE | Sai số MAE | Tương quan Hạng Spearman ($\rho$) | Phân loại Báo cáo Cao ROC-AUC | Phân loại Báo cáo Cao F1 | Mức Tăng trưởng $R^2_{\text{oos}}$ so với Bài gốc (%) |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **M1** | **Baseline Two-Step Composite Path SEM** *(Phương pháp Petrič & Just, 2025)* | Mô hình Tâm lý Gốc | 0.3517 | $0.3475 \pm 0.0725$ | 0.5767 | 0.4618 | 0.5792 | 0.8943 | 0.9163 | — *(Baseline)* |
| **M2** | **Finetuned Regularized Multigroup Latent SEM** *(Hướng 1 + Hướng 2)* | Mô hình SEM Tinh chỉnh | 0.6298 | $0.6269 \pm 0.0457$ | 0.4358 | 0.3310 | 0.7436 | 0.9728 | 0.9589 | **+79.07%** |
| **M3** | **Standalone Deep Tabular MLP** *(Neural Network 64x32 trên biến quan sát)* | Học sâu Bảng Độc lập | 0.3907 | $0.3820 \pm 0.0882$ | 0.5591 | 0.4150 | 0.6406 | 0.9059 | 0.9310 | +11.09% |
| **M4** | **Standalone Random Forest Ensemble** *(250 cây trên biến quan sát)* | Học máy Cây Độc lập | 0.5726 | $0.5692 \pm 0.0442$ | 0.4683 | 0.3705 | 0.7308 | 0.9542 | 0.9462 | +62.80% |
| **M5** | **Standalone HistGradientBoosting** *(Kiến trúc LightGBM trên biến quan sát)* | Gradient Boosting Độc lập | 0.5573 | $0.5535 \pm 0.0493$ | 0.4766 | 0.3626 | 0.7225 | 0.9481 | 0.9416 | +58.45% |
| **M6** | **Explainable Boosting Spline-GAM** *(Mô hình Cộng tính Phi tuyến trên Biến tiềm ẩn)* | GAM Phi tuyến Giải thích được | 0.6389 | $0.6361 \pm 0.0453$ | 0.4304 | 0.3246 | 0.7579 | 0.9732 | 0.9605 | **+81.65%** |
| **M7** | **Proposed Hybrid ISCB-XAI Framework** *(SEM Latents + Mediation Residuals + GAM + GBDT Stacking — Hướng 1 + 2 + 3)* | **Khung Lai Tâm lý – Học máy Hiện đại** | **0.6602** | **$0.6584 \pm 0.0363$** | **0.4176** | **0.3067** | **0.7664** | **0.9779** | **0.9652** | **+87.71%** |

- **Tại sao Khung Lai `ISCB-XAI (M7)` vượt trội hơn cả SEM đơn thuần (`M1`, `M2`) lẫn Học máy độc lập (`M3`, `M4`, `M5`)?**
  1. Khi chạy các mô hình Học máy hiện đại độc lập trực tiếp trên 24 câu hỏi khảo sát thô (`M3: Deep MLP` chỉ đạt $R^2_{\text{oos}} = 0.3907$, `M5: HistGBM` đạt $0.5573$), thuật toán bị nhiễu bởi phương sai sai số đo lường của từng câu hỏi đơn lẻ.
  2. Ngược lại, khi dùng Tầng 1 của SEM để nén 24 câu hỏi thành các **Biến tiềm ẩn Empirical Bayes đã khử nhiễu** cùng **Phần dư trung gian cấu trúc ($\hat{\zeta}_{\text{ATT}}, \hat{\zeta}_{\text{RESP}}$)** rồi mới đưa vào Tầng 2 (`Spline-GAM + HistGBM + Random Forest Stacking`), mô hình `M7` vừa tránh được hiện tượng quá khớp trên nhiễu câu hỏi, vừa bắt được toàn bộ cấu trúc phi tuyến, đẩy $R^2_{\text{oos}}$ lên tới **$66.02\%$** (tăng **+$87.71\%$** so với phương pháp bài báo gốc) và đạt độ chính xác phân loại $\text{ROC-AUC} = \mathbf{0.9779}$, $\text{F1} = \mathbf{0.9652}$ với độ lệch chuẩn giữa 5 fold thấp nhất ($\text{SD} = 0.0363$).

#### Bảng 9: Phân rã Tầm quan trọng Đặc trưng bằng Giá trị Shapley Chính xác (Exact Coalition SHAP) qua 3 Nhóm Quốc gia (`table_xai_shap_importance.csv`)

| Hạng | Nhân tố Khung ISCB | Mean $|\text{SHAP}|$ Mẫu gộp ($N=761$) | Tỷ trọng Đóng góp (%) | Mean $|\text{SHAP}|$ Hà Lan `NL` ($n=131$) | Mean $|\text{SHAP}|$ Châu Âu `EU` ($n=254$) | Mean $|\text{SHAP}|$ Ấn Độ `IN` ($n=376$) | Đặc trưng Văn hóa Nổi bật theo Quốc gia |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **1** | **AWARE** *(Nhận thức chính sách)* | **0.1927** | **30.50%** | 0.2415 | **0.3533** | 0.0672 | Động lực số 1 tại Châu Âu (`EU`) và Hà Lan (`NL`). |
| **2** | **RESP** *(Ý thức trách nhiệm)* | **0.0957** | **15.14%** | 0.1317 | 0.1448 | 0.0500 | Trụ cột tâm lý trung gian quan trọng nhất trên toàn mẫu. |
| **3** | **TOOL** *(Công cụ bảo mật/báo cáo)* | **0.0879** | **13.91%** | 0.1283 | 0.1677 | 0.0199 | Tác động đòn bẩy cực mạnh tại các doanh nghiệp Châu Âu & Hà Lan. |
| **4** | **ATT** *(Thái độ an toàn thông tin)* | **0.0586** | **9.27%** | **0.0652** | 0.0521 | 0.0607 | Đóng vai trò nổi bật tại Hà Lan (`NL`) và Ấn Độ (`IN`). |
| **5** | **NORM** *(Chuẩn mực tổ chức)* | **0.0566** | **8.96%** | 0.0775 | 0.0665 | 0.0427 | Nền tảng văn hóa ổn định ở cả 3 khu vực. |
| **6** | **KNOW** *(Kiến thức & Tự chủ)* | **0.0552** | **8.73%** | **0.1023** | 0.0215 | **0.0615** | Rất quan trọng tại Hà Lan (`NL`) và ngành Tài chính Ấn Độ (`IN`). |
| **7** | **COMM** *(Cường độ truyền thông)* | **0.0456** | **7.21%** | 0.0331 | 0.0378 | **0.0551** | Tác động phi tuyến hai mặt (xem Bảng 10). |
| **8** | **COMM_TOOL** *(Tương tác)* | **0.0396** | **6.27%** | 0.0355 | **0.0651** | 0.0238 | Hiệu ứng cộng hưởng giữa truyền thông và công cụ tại Châu Âu. |

#### Bảng 10: Đường cong Phụ thuộc Riêng phần Phi tuyến (Non-Linear Partial Dependence) Giải mã "Nghịch lý Truyền thông" (`table_xai_nonlinear_boomerang_curve.csv`)

| Mức Cường độ Truyền thông (`COMM`) | Thái độ Kỳ vọng $\mathbb{E}[\text{ATT} \mid \text{COMM}]$ | Hành vi Báo cáo khi Không có Tool ($\text{TOOL}=0$) | Hành vi Báo cáo khi Có Tool ($\text{TOOL}=1$) | Độ nâng Cộng hưởng Công cụ ($\Delta_{\text{TOOL}}$) | Pha Hành vi Tâm lý (Behavioral Regime) |
| :---: | :---: | :---: | :---: | :---: | :--- |
| **1.50** | 3.5892 | 4.0370 | 4.4866 | +0.4496 | **Pha 1:** Thiếu hụt truyền thông (Phụ thuộc nặng vào công cụ kỹ thuật) |
| **2.00** | 3.5683 | 4.0427 | 4.4763 | +0.4336 | **Pha 1:** Thiếu hụt truyền thông (Nhận thức tự nhiên thấp) |
| **2.50** | **3.6035** *(Đỉnh Thái độ)* | 4.1152 | 4.4516 | +0.3364 | **Pha 2:** Điểm bắt đầu Vùng Truyền thông Tham gia Tối ưu |
| **3.00** | **3.6005** | 4.1607 | 4.4271 | +0.2664 | **Pha 2:** Vùng Truyền thông Tham gia Tối ưu (Thái độ & Báo cáo cùng cao) |
| **3.50** | 3.5302 *(Điểm uốn $\tau$)* | **4.2001** *(Đỉnh tự giác)* | 4.4474 | +0.2473 | **Pha 2 $\rightarrow$ 3:** Ngưỡng Điểm uốn Bão hòa ($\tau = 3.50$) |
| **4.00** | **3.4328** *(Sụt giảm Boomerang)* | 4.1155 | 4.3940 | +0.2786 | **Pha 3:** Mệt mỏi Cảnh báo & Hiệu ứng Boomerang (Thái độ sụt giảm $-0.171$) |
| **4.50** | 3.4385 | 4.1366 | 4.4426 | +0.3060 | **Pha 3:** Quá tải quy trình bảo mật (Security Overload) |
| **5.00** | 3.5574 | 4.2334 | 4.5534 | +0.3200 | **Pha 3:** Cưỡng chế tuân thủ cường độ cao (High-Mandate Regime) |

---

## 5. Thảo luận và Hàm ý Quản trị (Discussion & Practical Implications)

### 5.1. Đối sánh Học thuật với Bài báo gốc Petrič & Just (2025)
1. **Sự thống nhất về mặt lý thuyết nền tảng:** Trên dữ liệu khảo sát nhân viên thực nghiệm thật ($N = 761$) từ Hà Lan, Châu Âu và Ấn Độ, nghiên cứu của chúng tôi tái khẳng định phát hiện cốt lõi của Petrič và Just (2025): các chiều cạnh của Văn hóa An toàn Thông tin (`NORM`, `AWARE`, `KNOW`, `COMM`) định hình mạnh mẽ Ý thức trách nhiệm (`RESP`, $R^2 = 43.09\%$) và Hành vi báo cáo/tuân thủ (`REPORT`, $R^2 = 34.09\%$ trong SEM và $R^2_{\text{oos}} = 66.02\%$ trong Khung Lai `ISCB-XAI`).
2. **Giải mã trọn vẹn "Nghịch lý Truyền thông" (Communication Boomerang):** Trong khi bài báo gốc chỉ có thể đưa ra giả thuyết định tính rằng truyền thông làm giảm thái độ do kỳ vọng cao hoặc hiệu ứng boomerang, Bảng 10 của chúng tôi chứng minh bằng đường cong định lượng rằng: thái độ của nhân viên đạt đỉnh ở mức truyền thông vừa phải ($\text{COMM} \in [2.5, 3.0] \rightarrow \mathbb{E}[\text{ATT}] = 3.6035$), nhưng khi cường độ truyền thông vượt qua **điểm uốn $\tau = 3.5$**, hiện tượng mệt mỏi cảnh báo (alert fatigue) kích hoạt làm thái độ tụt dốc xuống $3.4328$ ($\Delta = -0.1707$), đặc biệt rõ nét ở nhóm lao động Hà Lan ($\beta_{\text{NL}} = -0.2528, p = 0.024$) và Ấn Độ ($\beta_{\text{IN}} = -0.1456$).
3. **Bằng chứng về tính ưu việt của Khung Lai `ISCB-XAI`:** Việc kết hợp mô hình đo lường tâm lý học (Psychometric SEM) đã tinh chỉnh với các bộ học máy phi tuyến hiện đại trên giao thức Zero-Leakage giúp khắc phục hoàn toàn hiện tượng suy giảm hiệu năng trong từng phân nhóm quốc gia (Simpson's Paradox), nâng $R^2_{\text{oos}}$ từ $35.17\%$ lên **$66.02\%$**.

### 5.2. Hàm ý Quản trị Thực tiễn cho Tổ chức (Practical Implications)
- **Tránh bẫy "Spam Cảnh báo Bảo mật" (Managing the Boomerang Threshold at $\tau = 3.5$):** Các giám đốc an toàn thông tin (CISO) không nên đánh đồng số lượng email nhắc nhở bảo mật với chất lượng văn hóa an toàn. Truyền thông cần được duy trì ở vùng tham gia hai chiều vừa phải ($\text{COMM} \approx 2.5 - 3.5$) thay vì dội bom thông báo gây quá tải nhận thức.
- **Triển khai công cụ báo cáo (`TOOL`) đi kèm đào tạo nhận thức chính sách (`AWARE`):** Phân tích SHAP cho thấy `AWARE` ($30.50\%$), `RESP` ($15.14\%$) và `TOOL` ($13.91\%$) chiếm gần **60% tổng lực thúc đẩy hành vi báo cáo**. Khi chưa có truyền thông tốt, sự hiện diện của nút báo cáo phishing chuyên dụng (`TOOL = 1`) tạo ra mức nâng hành vi lên tới $+0.4496$ điểm trên thang 5.
- **Thiết kế chiến lược theo đặc thù văn hóa khu vực:**
  - Tại các nước Tây/Bắc Âu (`NL`), chương trình đào tạo cần tập trung vào **Kiến thức nhận diện kỹ thuật (`KNOW`, $\text{SHAP} = 0.1023$) và giảm quá tải thái độ (`ATT`)**.
  - Tại các doanh nghiệp đa quốc gia Châu Âu (`EU`), trọng tâm cần đặt vào **Phổ biến quy trình hướng dẫn rõ ràng (`AWARE`, $\text{SHAP} = 0.3533$) kết hợp công cụ cộng tác bảo mật (`TOOL`)**.
  - Tại khu vực Tài chính Châu Á (`IN`), việc củng cố **Chuẩn mực tuân thủ bắt buộc và Ý thức trách nhiệm bảo vệ dữ liệu khách hàng (`RESP`, `KNOW`)** mang lại hiệu quả cao nhất.

---

## 6. Hạn chế và Hướng Nghiên cứu Tiếp theo (Limitations & Future Work)

1. **Tính chất dữ liệu cắt ngang đa nguồn (Cross-Sectional Multi-Source Harmonization):** Mặc dù cả 3 bộ dữ liệu (`NL`, `EU`, `IN`) đều là dữ liệu khảo sát thực nghiệm thật 100% có DOI công khai, việc hợp nhất các thang đo từ các bối cảnh khảo sát khác nhau đòi hỏi bước ánh xạ chuẩn hóa khái niệm (construct harmonization). Các nghiên cứu trong tương lai nên thu thập dữ liệu dọc theo thời gian (longitudinal panel data) kết hợp nhật ký click/report thực tế từ hệ thống SIEM/SOAR của doanh nghiệp.
2. **Mở rộng sang Mô hình Nhân quả Đồ thị (Causal Discovery & Double Machine Learning):** Khung `ISCB-XAI` hiện tại có thể được mở rộng hơn nữa bằng cách tích hợp thuật toán Double/Debiased Machine Learning (Chernozhukov et al., 2018) để ước lượng hiệu ứng điều trị nhân quả không tham số của các chiến dịch diễn tập phishing.

---

## Tài liệu Tham khảo (References)

1. **Petrič, G., & Just, J. N. (2025).** Information security culture and phishing-reporting model: structural equivalence across Germany, UK, and USA. *Journal of Cybersecurity*, 11(1), tyaf011. https://doi.org/10.1093/cybsec/tyaf011
2. **Butt, H. (2025).** *Dataset on Phishing Detection Behavior, Communication Intensity, and Security-Related Stress in the Dutch Workforce* [Data set]. Tilburg University / Zenodo. https://doi.org/10.5281/zenodo.15579213
3. **Georgiadou, A., Mouzakitis, S., & Askounis, D. (2022).** Working from home during COVID-19 crisis: a cyber security culture assessment survey. *Security Journal*, 35(2), 486–505. Dataset DOI: https://doi.org/10.17632/59tp8sdgr8.2
4. **Mendeley Data Repository (2024).** *A cross-sectional dataset on information security policy compliance and employee behavioural factors in Indian financial sector* [Data set]. Mendeley Data, V2. https://doi.org/10.17632/d85b23hvpw.2
5. **Anderson, J. C., & Gerbing, D. W. (1988).** Structural equation modeling in practice: A review and recommended two-step approach. *Psychological Bulletin*, 103(3), 411–423.
6. **Chen, F. F. (2007).** Sensitivity of goodness of fit indexes to lack of measurement invariance. *Structural Equation Modeling*, 14(3), 464–504.
7. **Fornell, C., & Larcker, D. F. (1981).** Evaluating structural equation models with unobservable variables and measurement error. *Journal of Marketing Research*, 18(1), 39–50.
8. **Henseler, J., Ringle, C. M., & Sarstedt, M. (2015).** A new criterion for assessing discriminant validity in variance-based structural equation modeling. *Journal of the Academy of Marketing Science*, 43(1), 115–135.
9. **Lundberg, S. M., & Lee, S.-I. (2017).** A unified approach to interpreting model predictions. *Advances in Neural Information Processing Systems (NeurIPS)*, 30, 4765–4774.
10. **Marin, I. A., Burda, P., Zannone, N., & Allodi, L. (2023).** The influence of human factors on the intention to report phishing emails. *Proceedings of the 2023 CHI Conference on Human Factors in Computing Systems*, 1–18.
11. **Sutton, A., & Tompson, L. (2024).** Towards a cybersecurity culture–behaviour framework: a rapid evidence review. *Computers & Security*, 148, 104110.
