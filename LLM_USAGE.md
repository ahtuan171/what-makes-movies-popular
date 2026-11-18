# LLM Usage Documentation

Dự án sử dụng ChatGPT để hỗ trợ học tập, giải thích phương pháp và rà soát kết quả trong quá trình thực hiện đồ án CSC17104 – Lập trình cho Khoa học Dữ liệu.

## 1. Notebook 01 — Data Exploration

- Hỗ trợ rà soát cách diễn giải EDA, phân biệt dữ liệu thô và dữ liệu ở cấp phim.
- Giải thích các vấn đề về missing values, duplicate records, correlation và giới hạn của dữ liệu.
- Gợi ý cải thiện Markdown, cấu trúc notebook và kiểm tra cú pháp code.

## 2. Notebook 02 — Q5: Original Language & Ratings

- Hỗ trợ thiết kế quy tắc lọc theo `vote_count`, báo cáo cỡ mẫu và phân tích sự thay đổi thành phần mẫu khi thay đổi ngưỡng số phiếu.
- Hướng dẫn sử dụng Kruskal–Wallis, epsilon-squared và bootstrap confidence interval để mô tả khác biệt điểm giữa các nhóm ngôn ngữ.
- Hỗ trợ bổ sung so sánh với English trong cùng thập niên, rà soát vấn đề multiple comparisons và điều chỉnh cách diễn giải để không suy luận quan hệ nhân quả.
- Rà soát chất lượng nhãn `Chinese` và `cn`; giữ hai nhãn riêng khi dữ liệu chưa đủ bằng chứng để chuẩn hóa hoặc gộp.

## 3. Notebook 02 — Q6: Genre Count & Popularity

- Hỗ trợ giải mã danh sách thể loại, tạo `genre_count` và xây dựng các nhóm số lượng thể loại.
- Hướng dẫn triển khai Spearman correlation, Kruskal–Wallis, bootstrap confidence interval và phân tích theo thập niên.
- Hỗ trợ kiểm tra độ vững bằng cách thay đổi cách nhóm, winsorize tại P99 và loại 1% phim có `popularity` cao nhất.
- Rà soát kết luận theo độ lớn hiệu ứng, làm rõ mối liên hệ rất yếu, không tăng đều và giới hạn do cách gắn nhãn metadata.

## 4. Documentation & Code Review

- Hỗ trợ soạn và cập nhật `docs/Q5_Q6_PROPOSAL.md` theo phương pháp và kết quả thực tế đã triển khai.
- Hỗ trợ rà soát code review trên GitHub, kiểm tra cấu trúc JSON của notebook, phát hiện lỗi cú pháp và đối chiếu số liệu trong Markdown với output.
- Hỗ trợ viết các kiểm tra hồi quy cục bộ nhằm xác nhận những phần phân tích được yêu cầu trong review vẫn còn trong notebook.

## 5. Verification & Responsibility

LLM được sử dụng như công cụ hỗ trợ, không thay thế quá trình phân tích và đánh giá của nhóm.

Notebook Q5–Q6 đã được chạy lại toàn bộ bằng môi trường `movie_ds-env` trên `data/processed/movies.csv`. Nhóm chịu trách nhiệm kiểm tra code, đọc biểu đồ, xác minh kết quả và giải thích các quyết định kỹ thuật. Những nội dung do LLM đề xuất chỉ được sử dụng sau khi được nhóm xem xét và điều chỉnh phù hợp.

Các kết luận trong báo cáo phải dựa trên dữ liệu và kết quả thực nghiệm, không dựa vào nhận định chưa được kiểm chứng của LLM. Mỗi thành viên phải có khả năng giải thích phần code và phân tích mình phụ trách.
