# Q3 QA — Ngôn ngữ gốc và điểm đánh giá

Q3 lấy bản sao các cột cần thiết từ bảng phim dùng chung, gồm năm và thập niên từ Q1. CSV hiện tại trùng từng byte với bản Cleaning V2 sinh trong thư mục tạm. Mẫu chính có cùng tập ID với tiêu chí gốc.

| Kiểm tra | Kết quả |
|---|---:|
| Tổng phim | 9.961 |
| Thiếu điểm do chưa được chấm / ngoài miền 0–10 | 212 / 0 |
| Điểm 0 có phiếu được giữ trong mẫu trên 0 phiếu | 2 |
| Sau ngưỡng 20 phiếu / sau ngưỡng 50 phim mỗi ngôn ngữ | 8.897 / 8.615 |
| Số nhóm ngôn ngữ | 10 |
| Kruskal–Wallis H / p / epsilon² | 418,239 / 1,75 × 10⁻⁸⁴ / 0,0476 |
| Trung vị English / Korean / Japanese | 6,50 / 7,20 / 7,10 |
| Korean trừ English, CI bootstrap 95% | +0,70 [0,60; 0,80] |
| Mẫu trên 0 / ít nhất 100 phiếu | 9.372 / 7.590 |
| So sánh trong cùng thời kỳ đủ mẫu | 23 |
| Giữ lại ở ngưỡng 20, Korean / English | 45,33% / 97,08% |

Các kết quả khớp tham chiếu ở độ chính xác yêu cầu. Korean trừ English đổi từ −0,10 sang +0,70 điểm và Italian đổi từ −0,20 sang +0,10 khi đổi ngưỡng từ trên 0 lên ít nhất 20 phiếu. Đây là các phép so sánh trên mẫu đã lọc. Khoảng tin cậy bootstrap phục vụ khám phá và chưa hiệu chỉnh cho nhiều phép so sánh. `Chinese` và `cn` giữ nguyên theo metadata.

Q3 đã chạy từ kernel sạch trong `movie_ds-env` và lưu sáu hình. Toàn bộ 47 ô code của Notebook 02 chạy thành công trên bản sao tạm. So với lần chạy `main`, 80 ô ngoài Q3 khớp về nội dung và kết quả dạng văn bản. Tái lập bằng **Restart Kernel and Run All** với CSV do `python src/cleaning.py` sinh ra.

Khi tự rà soát phần diễn giải, người phụ trách cần giải thích mẫu còn lại thay đổi ra sao theo ngưỡng phiếu, liên hệ với cơ cấu mẫu ở Q1, và nêu giới hạn do nhóm người bình chọn, các yếu tố ngoài thập niên và thời điểm snapshot.

Follow-up PR #25 hiển thị lại bảng tổng hợp hướng chênh lệch theo thời kỳ, bổ sung trung vị phiếu và điểm cho `Chinese` và `cn`, và đánh dấu cỡ mẫu nhỏ ở ngưỡng 100 phiếu. Lần chạy đối chiếu với commit trước xác nhận đúng cùng 8.615 ID theo cùng thứ tự và các bảng kết quả thống kê khớp. Sáu hình được lưu lại, và 80 ô ngoài Q3 khớp với `main` cả nội dung lẫn đầu ra đã lưu.
