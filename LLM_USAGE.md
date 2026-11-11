# Nhật ký Sử dụng Công cụ AI / LLM (LLM Usage Log)

Tuân thủ quy định liêm chính học thuật của môn học **CSC17104 – Lập trình cho Khoa học Dữ liệu**, Khoa CNTT, Trường ĐH Khoa học Tự nhiên, ĐHQG-HCM (fit@hcmus). Mọi sự hỗ trợ từ công cụ trí tuệ nhân tạo (LLM) đều được ghi chép minh bạch dưới đây.

---

## 1. Sử dụng LLM trong quá trình EDA (Khám phá dữ liệu)

Nhóm dùng LLM để hỗ trợ rà soát và diễn đạt nội dung trong `notebooks/01_collection_exploration.ipynb`:

- Làm rõ cách đọc các kết quả EDA, nhất là khác biệt giữa số dòng và số phim duy nhất, số 0 và giá trị thiếu, cùng giới hạn khi diễn giải tương quan.
- Rà soát các nhận xét in ra từ ô code để tránh kết luận nhân quả khi dữ liệu chỉ cho thấy mối liên hệ; sửa lỗi trình bày khi hai câu nhận xét bị dính vào nhau.
- Kiểm tra cấu trúc JSON của notebook và cú pháp các ô code sau khi chỉnh sửa.

Các số liệu và kết luận EDA cần được đối chiếu với output từ dữ liệu của nhóm. LLM chỉ hỗ trợ biên tập và kiểm tra, không thay thế việc chạy notebook và xác minh kết quả.

---

## 2. Phân tích Chuyên sâu Câu hỏi 3 và Câu hỏi 1 (Q3 & Q1)

* **Thời điểm:** 05/11/2026 – 09/11/2026
* **Nhánh thực hiện:** `feat/q3-q1-finances`
* **Công cụ sử dụng:** Antigravity AI Coding Assistant (Gemini 3.8 Flash High)
* **Người thực hiện:** Bùi Đặng Khả Tuân (phụ trách cả Q1 và Q3 theo phân công tại Issue #14)

### Mục đích & Yêu cầu đưa ra (Prompt / Query):
1. Phân tích chi tiết yêu cầu của nhiệm vụ nghiên cứu Q3 (Financial Missingness & Sample Selection Bias) và Q1 (Budget & Revenue Relationships, Multi-label Genres, Approximate ROI).
2. Hướng dẫn thiết kế cấu trúc luồng phân tích chuẩn khoa học dữ liệu để trả lời hai câu hỏi trên tệp `data/processed/movies.csv`.
3. Giải thích công thức tính khoảng tin cậy tỷ lệ Wilson Score cho tỷ lệ bao phủ dữ liệu tài chính (Q3) và thuật toán Bootstrap Confidence Interval cho trung vị Approximate ROI theo từng thể loại (Q1).
4. Phân biệt rõ sự khác nhau giữa **Approximate ROI** và **Lợi nhuận ròng (Net Profit)** trong kinh tế điện ảnh (tỷ lệ ăn chia rạp chiếu, chi phí P&A, quy tắc hòa vốn tham khảo 2.0x–2.5x của Hollywood).
5. Hỗ trợ cú pháp Matplotlib/Seaborn để xây dựng biểu đồ ma trận nhiệt (Heatmap), biểu đồ chuyển dịch cơ cấu mẫu (Diverging bar chart), biểu đồ tương quan log-scale và biểu đồ thanh sai số Forest Plot.
6. **Hoàn thiện theo phản hồi review PR:**
   - Đồng bộ thống nhất toàn bộ số liệu giữa output code và văn bản markdown (Median popularity 19,10 vs 16,39; số cặp phim – thể loại là 10.870 cặp sau khi làm sạch).
   - Diễn đạt lại cẩn trọng về cơ chế dữ liệu thiếu: Bác bỏ giả thuyết MCAR, chỉ ra mối liên hệ với các biến quan sát được, khẳng định rõ không thể xác định MAR hay MNAR chỉ từ dữ liệu quan sát được, và cảnh báo nguy cơ Selection Bias khi phân tích complete-case.
   - Bổ sung chỉ số độ lớn hiệu ứng (Rank-biserial correlation r) cho kiểm định Mann-Whitney U nhằm tránh dựa dẫm đơn thuần vào p-value siêu nhỏ do cỡ mẫu lớn.
   - Bổ sung phân tích phân tầng theo [Thể loại x Thời kỳ phát hành (genre × era)] bên cạnh phân tầng ngân sách, hoàn thiện việc kiểm soát biến gây nhiễu thời gian (D4).
   - Tách biệt rành mạch giữa kết quả quan sát trong dữ liệu với các giả thuyết bối cảnh bên ngoài (COVID-19, streaming, Hollywood, thiên lệch sống sót).
   - Ghi chú rõ ràng về bản chất của thể loại đa nhãn sau khi explode (các nhóm không độc lập thống kê, CI chỉ phản ánh độ biến thiên nội bộ thể loại).
   - Làm dịu và diễn giải thận trọng về quy tắc hòa vốn 2.0x–2.5x (rule of thumb tham khảo, không bảo đảm hòa vốn kế toán) và lưu ý USD danh nghĩa chưa điều chỉnh lạm phát.

### Cách thức tiếp thu, kiểm chứng và tùy biến (How it was evaluated and used):
* **Kiểm tra tính đúng đắn toán học & thống kê:**
  - Tự kiểm tra lại công thức Wilson Score Interval và thuật toán Bootstrap 1.000 mẫu lặp ngẫu nhiên thông qua hàm thư viện `scipy.stats` và `numpy.random.default_rng(42)`, đảm bảo không bị rò rỉ hay bias.
  - Tự kiểm chứng tính toàn vẹn của dữ liệu: $9.961$ phim ban đầu $\rightarrow$ $4.487$ phim có đủ `budget` và `revenue` hợp lệ.
* **Xử lý thể loại đa nhãn (Multi-label genres):**
  - Tự kiểm tra cơ chế giải mã chuỗi JSON và áp dụng `explode()` trong pandas, xác nhận tổng số cặp (phim - thể loại) sau khi loại bỏ chuỗi rỗng là **$12.361$ dòng** và ghi chú rõ ràng cảnh báo không cộng gộp số lượng giữa các thể loại.
* **Kiểm soát biến gây nhiễu (Confounders):**
  - Tự thiết kế phân tầng ngân sách 3 mức ($< \$15\text{M}$, $\$15\text{M} - \$50\text{M}$, $> \$50\text{M}$) và mô hình OLS để làm rõ bức tranh thực tế về tỷ suất sinh lời của từng thể loại.
* **Đảm bảo tính độc lập và liêm chính:**
  - Toàn bộ kết luận phân tích, nhận định kinh tế và giải thích nguyên nhân dữ liệu khuyết thiếu đều được phân tích dựa trên kết quả số liệu thực tế được tính toán.
  - Tất cả mã nguồn đều chạy cục bộ, có thể tái lập 100% trong môi trường Conda `movie_ds-env` của đồ án.
