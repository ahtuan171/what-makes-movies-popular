# LLM Usage Documentation

Dự án sử dụng ChatGPT để hỗ trợ học tập, giải thích phương pháp và rà soát kết quả trong quá trình thực hiện đồ án CSC17104 – Lập trình cho Khoa học Dữ liệu.

## 1. Notebook 01 — Data Exploration

- Hỗ trợ rà soát cách diễn giải EDA, phân biệt dữ liệu thô và dữ liệu ở cấp phim.
- Giải thích các vấn đề về missing values, duplicate records, correlation và giới hạn của dữ liệu.
- Gợi ý cải thiện Markdown, cấu trúc notebook và kiểm tra cú pháp code.

## 2. Notebook 02 — Q4: Runtime & Ratings

- Hướng dẫn triển khai các phương pháp thống kê như Pearson, Spearman, Bootstrap Confidence Interval và phân tích hồi quy điều chỉnh.
- Hỗ trợ rà soát code, biểu đồ, kết quả thống kê và cách diễn giải, tránh suy luận quan hệ nhân quả từ dữ liệu quan sát.

## 3. Notebook 02 — Q2: ML Research

- Hướng dẫn khám phá biến mục tiêu `popularity`, lựa chọn đặc trưng và nhận diện nguy cơ data leakage.
- Gợi ý chiến lược chia dữ liệu, baseline, mô hình và thước đo đánh giá.
- Hỗ trợ xây dựng tài liệu thiết kế `docs/Q2_ML_DESIGN.md` để chuẩn bị triển khai Notebook 03.

## 4. Verification & Responsibility

LLM được sử dụng như công cụ hỗ trợ, không thay thế quá trình phân tích và đánh giá của nhóm.

Nhóm chịu trách nhiệm kiểm tra code, chạy notebook trên dữ liệu thực tế, xác minh kết quả và giải thích các quyết định kỹ thuật. Những nội dung do LLM đề xuất chỉ được sử dụng sau khi được nhóm xem xét và điều chỉnh phù hợp.

Các kết luận trong báo cáo phải dựa trên dữ liệu và kết quả thực nghiệm, không dựa vào nhận định chưa được kiểm chứng của LLM.


## 5. PR #18 — Rà soát bổ sung theo comment (11/11/2026)

- ChatGPT hỗ trợ phân tích review và đề xuất chỉnh phần Q4: so sánh hồi quy tuyến tính/phi tuyến bậc hai, có và không điều chỉnh `log1p(vote_count)`, kiểm tra residual; nhắc giới hạn subgroup chồng lấn và multiple comparisons.
- ChatGPT hỗ trợ thiết kế lại phần Q2 theo retrospective classification của một TMDB snapshot: cutoff P75 development cố định, các temporal folds, bảng kiểm tra missingness/feature availability, kế hoạch Notebook 03, tránh dùng test để thiết kế mô hình.
- Mã và văn bản bổ sung được triển khai trực tiếp vào branch PR #18 bằng GitHub connector. **Các cell mới chưa được chạy thực nghiệm trên `data/processed/movies.csv`; output cũ chỉ là kết quả từ phiên bản trước.** Nhóm chịu trách nhiệm `Restart & Run All`, kiểm tra kết quả và tự giải thích các quyết định.
