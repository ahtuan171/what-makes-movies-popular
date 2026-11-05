# Nhật ký Sử dụng Công cụ AI / LLM (LLM Usage Log)

Tuân thủ quy định liêm chính học thuật của môn học **CSC17104 – Lập trình cho Khoa học Dữ liệu**, Khoa CNTT, Trường ĐH Khoa học Tự nhiên, ĐHQG-HCM (fit@hcmus). Mọi sự hỗ trợ từ công cụ trí tuệ nhân tạo (LLM) đều được ghi chép minh bạch dưới đây.

---

## 1. Phân tích Chuyên sâu Câu hỏi 3 và Câu hỏi 1 (Q3 & Q1)

* **Thời điểm:** 05/11/2026
* **Nhánh thực hiện:** `feat/q3-q1-finances`
* **Công cụ sử dụng:** Antigravity AI Coding Assistant (Gemini 3.8 Flash High)
* **Người thực hiện:** Nhóm thực hiện đồ án (Bùi Đặng Khả Tuân phụ trách Q3, Phạm Anh Tuấn phụ trách Q1)

### Mục đích & Yêu cầu đưa ra (Prompt / Query):
1. Phân tích chi tiết yêu cầu của nhiệm vụ nghiên cứu Q3 (Financial Missingness & Sample Selection Bias) và Q1 (Budget & Revenue Relationships, Multi-label Genres, Approximate ROI).
2. Hướng dẫn thiết kế cấu trúc luồng phân tích chuẩn khoa học dữ liệu để trả lời hai câu hỏi trên tệp `data/processed/movies.csv`.
3. Giải thích công thức tính khoảng tin cậy tỷ lệ Wilson Score cho tỷ lệ bao phủ dữ liệu tài chính (Q3) và thuật toán Bootstrap Confidence Interval cho trung vị Approximate ROI theo từng thể loại (Q1).
4. Phân biệt rõ sự khác nhau giữa **Approximate ROI** và **Lợi nhuận ròng (Net Profit)** trong kinh tế điện ảnh (tỷ lệ ăn chia rạp chiếu, chi phí P&A, quy tắc hòa vốn 2.0x–2.5x của Hollywood).
5. Hỗ trợ cú pháp Matplotlib/Seaborn để xây dựng biểu đồ ma trận nhiệt (Heatmap), biểu đồ chuyển dịch cơ cấu mẫu (Diverging bar chart), biểu đồ tương quan log-scale và biểu đồ thanh sai số Forest Plot.

### Cách thức nhóm tiếp thu, kiểm chứng và tùy biến (How it was evaluated and used):
* **Kiểm tra tính đúng đắn toán học & thống kê:**
  - Nhóm tự kiểm tra lại công thức Wilson Score Interval và thuật toán Bootstrap 1.000 mẫu lặp ngẫu nhiên thông qua hàm thư viện `scipy.stats` và `numpy.random.default_rng(42)`, đảm bảo không bị rò rỉ hay bias.
  - Tự kiểm chứng tính toàn vẹn của dữ liệu: $9.961$ phim ban đầu $\rightarrow$ $4.487$ phim có đủ `budget` và `revenue` hợp lệ.
* **Xử lý thể loại đa nhãn (Multi-label genres):**
  - Nhóm đã tự kiểm tra cơ chế giải mã chuỗi JSON và áp dụng `explode()` trong pandas, xác nhận tổng số cặp (phim - thể loại) là $12.391$ dòng và ghi chú rõ ràng cảnh báo không cộng gộp số lượng giữa các thể loại.
* **Đảm bảo tính độc lập và liêm chính:**
  - Toàn bộ kết luận phân tích, nhận định kinh tế và giải thích nguyên nhân dữ liệu khuyết thiếu (MNAR, đại dịch COVID-19, phát hành streaming) đều do nhóm tự phân tích dựa trên kết quả số liệu thực tế được tính toán.
  - Tất cả mã nguồn đều chạy cục bộ, có thể tái lập 100% trong môi trường Conda `movie_ds-env` của đồ án.
