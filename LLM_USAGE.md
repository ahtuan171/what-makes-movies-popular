# Sử dụng LLM trong quá trình EDA

Nhóm dùng LLM để hỗ trợ rà soát và diễn đạt nội dung trong `notebooks/01_collection_exploration.ipynb`:

- Làm rõ cách đọc các kết quả EDA, nhất là khác biệt giữa số dòng và số phim duy nhất, số 0 và giá trị thiếu, cùng giới hạn khi diễn giải tương quan.
- Rà soát các nhận xét in ra từ ô code để tránh kết luận nhân quả khi dữ liệu chỉ cho thấy mối liên hệ; sửa lỗi trình bày khi hai câu nhận xét bị dính vào nhau.
- Kiểm tra cấu trúc JSON của notebook và cú pháp các ô code sau khi chỉnh sửa.

Các số liệu và kết luận EDA cần được đối chiếu với output từ dữ liệu của nhóm. LLM chỉ hỗ trợ biên tập và kiểm tra, không thay thế việc chạy notebook và xác minh kết quả.

## Khung Notebook 02 cho Q2 và Q4

LLM hỗ trợ tạo bố cục ban đầu cho `notebooks/02_analysis_Q2_Q4.ipynb`, dựa trên cách tổ chức notebook Q1/Q3 và yêu cầu của issue #13. Nội dung mới chỉ gồm câu hỏi dẫn hướng, các mục cần hoàn thiện và ô code trống; nhóm tự viết code, thực hiện phân tích và xác minh kết luận.

Sau khi nhóm bổ sung Q4, LLM rà soát heading, cách mô tả phạm vi phân tích và lỗi kiểm tra đường dẫn dữ liệu `data/processed/movies.csv`. Nhóm cần kiểm tra lại các con số và diễn giải trước khi nộp bài.
