# Sử dụng LLM trong quá trình EDA

Nhóm dùng LLM để hỗ trợ rà soát và diễn đạt nội dung trong `notebooks/01_collection_exploration.ipynb`:

- Làm rõ cách đọc các kết quả EDA, nhất là khác biệt giữa số dòng và số phim duy nhất, số 0 và giá trị thiếu, cùng giới hạn khi diễn giải tương quan.
- Rà soát các nhận xét in ra từ ô code để tránh kết luận nhân quả khi dữ liệu chỉ cho thấy mối liên hệ; sửa lỗi trình bày khi hai câu nhận xét bị dính vào nhau.
- Kiểm tra cấu trúc JSON của notebook và cú pháp các ô code sau khi chỉnh sửa.

Các số liệu và kết luận EDA cần được đối chiếu với output từ dữ liệu của nhóm. LLM chỉ hỗ trợ biên tập và kiểm tra, không thay thế việc chạy notebook và xác minh kết quả.
