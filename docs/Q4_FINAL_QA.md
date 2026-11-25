# Q4 QA — Thời lượng và điểm đánh giá

Q4 lấy bản sao từ bảng phim đầy đủ, dùng năm và thập niên của Q1 cùng bộ phân tích JSON của Q2. Mẫu loại 147 phim thiếu thời lượng rồi 149 phim không có phiếu, còn 9.665 phim. Mẫu giữ một điểm 0 có phiếu và 26 phim có danh sách thể loại rỗng. Các phim này vẫn tham gia tương quan và hồi quy, với cờ thể loại bằng 0 khi danh sách rỗng.

| Chỉ số | Q4 gốc trên V2 | Q4 mới trên V2 |
|---|---:|---:|
| Cỡ mẫu | 9.665 | 9.665 |
| Pearson / Spearman | 0,2622 / 0,3007 | 0,2622 / 0,3007 |
| CI bootstrap Spearman 95% | [0,2823; 0,3193] | [0,2823; 0,3193] |
| Hệ số thời lượng điều chỉnh, điểm/10 phút | 0,0678 | 0,0678 |
| CI bootstrap hệ số 95% | [0,0599; 0,0771] | [0,0599; 0,0771] |
| R² trong mẫu, tuyến tính / bậc hai | 0,3734 / 0,3757 | 0,3734 / 0,3757 |
| RMSE trong mẫu, tuyến tính / bậc hai | 0,7810 / 0,7796 | 0,7810 / 0,7796 |
| Hệ số thời lượng khi bỏ biến số phiếu | 0,1336 | 0,1336 |

Tập ID và thứ tự phim khớp tuyệt đối. Kết quả theo nhóm, CI, mô hình, phần dư và kịch bản độ nhạy cũng trùng. Đối chứng dùng nhãn thể loại V1 trên cùng tập phim trong bộ nhớ đã tái lập CI lịch sử [0,0593; 0,0775] và hệ số bỏ số phiếu 0,1322. V1 có 26 phim mang nhãn `Unspecified` trong mẫu Q4. V2 mã hóa các phim này bằng danh sách rỗng.

**Nội dung giữ và gộp.** Giữ tương quan toàn mẫu, bootstrap theo cặp, ba phân tầng, heatmap hai chiều, hồi quy đa nhãn, bootstrap hệ số, mô hình có/không có số phiếu, bậc hai tâm tại 100 phút, chẩn đoán phần dư và mọi kịch bản độ nhạy. Gộp phần giải thích theo phương pháp, bỏ bảng xem trước dữ liệu và thay đường độ nhạy theo ngưỡng phiếu bằng biểu đồ so sánh các kịch bản. Bảng ngưỡng phiếu vẫn có đủ năm ngưỡng. Hexbin ghi rõ phạm vi P99. Đường hồi quy dùng giá trị trung bình mẫu của các biến điều chỉnh.

**Kiểm chứng.** Q4 gốc và mới chạy từ kernel sạch trong `movie_ds-env` trên cùng CSV Cleaning V2. Đã kiểm tra mỗi phim một dòng trong hồi quy, cặp ID–thể loại duy nhất, sự thẳng hàng của đặc trưng và điểm, đầu vào hữu hạn, cùng mẫu giữa các mô hình và số phim trong từng kịch bản. Toàn bộ 47 ô code Notebook 02 chạy thành công trên bản sao. Chỉ lưu lại sáu hình và đầu ra của Q4. Các ô ngoài Q4 khớp hoàn toàn với `main`, kể cả đầu ra đã lưu.

**Giới hạn.** Các nhóm thể loại chồng lấn và các so sánh theo nhóm mang tính thăm dò. Hồi quy mô tả liên hệ có điều kiện. R²/RMSE đo độ khớp trong mẫu, và bootstrap theo phim vẫn chịu giới hạn của mẫu và đặc tả mô hình.
