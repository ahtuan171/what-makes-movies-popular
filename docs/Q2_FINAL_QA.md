# Q2 QA — Số nhãn thể loại và popularity

Q2 dùng bản sao các cột cần thiết từ bảng đủ 9.961 phim và kế thừa `release_year`, `decade` từ Q1. CSV đang dùng trùng từng byte với bản tái tạo bằng Cleaning V2 trong thư mục tạm. Kiểm toán ghi nhận 62 phim có danh sách thể loại rỗng, 0 trường thiếu và 0 JSON lỗi hoặc sai cấu trúc. Ca kiểm tra riêng bao phủ JSON rỗng, JSON lỗi, giá trị JSON sai kiểu, nhãn trùng và placeholder.

| Chỉ số | Kết quả |
|---|---:|
| Mẫu phân tích | 9.899 |
| Spearman ρ và CI bootstrap 95% | 0,0974 [0,0782; 0,1167] |
| Kruskal–Wallis H và epsilon² | 111,017 và 0,0110 |
| Trung vị nhóm 1 / 2 / 3 / ≥4 | 16,782 / 16,790 / 18,491 / 18,296 |
| Spearman sau khi loại 99 phim trên P99 | 0,0961 |

Các chỉ số khớp tham chiếu ở độ chính xác đã nêu. Phân tích chính giữ nhóm 1/2/≥3, với chênh lệch trung vị so với nhóm 1 là 0,008 cho nhóm 2 (CI 95% [−0,503; 0,555]) và 1,646 cho nhóm ≥3 ([1,169; 2,160]). Kết quả cho thấy liên hệ tổng thể rất yếu.

Sáu thời kỳ đáp ứng ngưỡng tối thiểu 30 phim trong từng nhóm thể loại. Với 1.000 mẫu bootstrap theo cặp mỗi thời kỳ, ρ của thập niên 1970 là −0,0969 [−0,2008; 0,0273] và của 2020–2023 là 0,2000 [0,1580; 0,2361]. Khoảng tin cậy là riêng lẻ và chưa hiệu chỉnh cho nhiều so sánh. Chênh lệch giữa các thời kỳ chưa được kiểm định trực tiếp. Số nhãn có thể phản ánh cách gắn thẻ và popularity là giá trị tại một snapshot TMDB.

Q2 đã chạy từ kernel sạch trong `movie_ds-env` và lưu năm hình trong Notebook 02. Toàn bộ 46 ô code của Notebook 02 chạy thành công trên bản sao trong bộ nhớ. Đối chiếu với `main` xác nhận các ô ngoài Q2 trong tệp chính thức giữ nguyên, kể cả đầu ra đã lưu. Tái lập bằng **Restart Kernel and Run All** với CSV do `python src/cleaning.py` sinh ra.
