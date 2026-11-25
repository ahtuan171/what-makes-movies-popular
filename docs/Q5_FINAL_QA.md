# Q5 QA — Ngân sách, doanh thu và approximate ROI

**Trạng thái: ĐẠT — đã chạy và đối chiếu trên Cleaning V2 ngày 25/11/2026 bằng `movie_ds-env`.** PR chỉ được chuyển khỏi draft sau khi toàn bộ kiểm tra dưới đây đạt; chưa merge.

**Kiểm chứng sau commit `da1b2d9`: ĐẠT.** Commit loại dependency ẩn của cell tương quan pooled bằng cách gọi trực tiếp `stats.spearmanr` với cùng guard kiểm tra biến thiên; không đổi mẫu, phép đo hay phương pháp thống kê.

## Thay đổi

- Dùng `df_movies` và `is_complete_case` từ Q1; kiểm tra ID duy nhất, số phim, ngân sách/doanh thu hữu hạn và dương.
- Dùng `parse_q2_genres` từ Q2, không mã hóa `Unspecified`, giữ phim có danh sách rỗng trong mẫu tổng thể/hồi quy; loại cặp ID–genre lặp. JSON hỏng được báo lỗi thay vì âm thầm thay đổi mẫu.
- Dùng năm phát hành từ Q1; giữ định nghĩa era gốc của Q5 trên bản sao, không thêm cột era vào bảng phim chung.
- Giữ Pearson log10, Spearman, bootstrap 1.000 lần seed 42, ngưỡng 30 phim theo genre, ngưỡng 20 cho ô phân tầng, phân khúc 15/50 triệu USD, chín cờ genre, era tham chiếu 2010–2019, OLS và kịch bản bỏ ngân sách dưới 10.000 USD.
- Giữ bảng thống kê tài chính, top ROI, CI, cỡ mẫu, bảng phân tầng, hệ số hồi quy và bảng độ nhạy thứ hạng/hồi quy. Thêm kiểm tra thẳng hàng, hữu hạn, hạng ma trận. Thiếu hạng hoặc target không biến thiên phải báo lỗi.
- Thêm hình mean/median, tương quan theo genre, heatmap (che ô n < 20), hệ số trước/sau lọc; tách scatter và forest plot thành hình riêng; dùng ba panel riêng cho số tiền, multiplier và coverage thay cho trục đôi. Annotation phim lấy tọa độ từ dữ liệu. Thêm bảng phát hiện động.
- Sửa số mục 5.x, tham chiếu Q1 thay Q3, bỏ số cặp genre ghi cứng; sửa tổng kết Q5 cuối notebook và README vì không khớp kết quả lịch sử (era trước 1980 cao nhất trong bảng gốc, không phải 1980–1999; Animation/Mystery không phải hai genre dẫn đầu).
- Giữ nguyên 87 cell trước Q5 (nội dung, metadata, execution count, output); chỉ chỉnh đoạn Q5 của cell tổng kết chung. Đã lưu output Q5 mới từ lần chạy sạch; không xóa notebook tham chiếu, không sửa `cleaning.py` hay dataset.
- Sau kiểm tra trực quan, tách vị trí ba annotation trên scatter để nhãn không chồng nhau; đây là sửa lỗi đọc hình duy nhất, không thay đổi số liệu hay phương pháp.

## Đối chiếu thực tế

| Chỉ số | Q5 gốc trên V2 | Q5 mới trên V2 |
|---|---:|---:|
| Cỡ mẫu / coverage | 4.487 / 45,05% | 4.487 / 45,05% |
| Pearson log10 / Spearman | 0,6407 / 0,6748 | 0,6407 / 0,6748 |
| Median ROI / multiplier | 1,5374 / 2,5374x | 1,5374 / 2,5374x |
| Mean ROI trước/sau lọc | 8,6885 / 4,9840 | 8,6885 / 4,9840 |
| Số phim bỏ thử / mẫu còn lại | 7 / 4.480 | 7 / 4.480 |
| Hệ số log-budget trước/sau | 0,8756 / 0,8848 | 0,8756 / 0,8848 |
| R² trước/sau | 0,4459 / 0,4217 | 0,4459 / 0,4217 |

Tập 4.487 ID và thứ tự ID khớp tuyệt đối. Cùng khớp 12.361 cặp ID–genre, 19 thể loại, toàn bộ bảng genre/era, bootstrap percentile CI 95% (1.000 lần, seed 42), các ô phân tầng và cỡ mẫu, 15 hệ số hồi quy, thứ hạng 17/17 thể loại và mọi kết quả sensitivity. Không có chênh lệch số học giữa Q5 gốc và Q5 mới.

Kết quả nổi bật: Music và Romance có median ROI cao nhất trong 17 thể loại đủ mẫu (1,9455 và 1,9075). Pre-1980 có median multiplier 6,00x với coverage 48,13%; coverage 2020–2023 là 12,73%. Science Fiction có Spearman genre cao nhất (0,781). Mean ROI giảm mạnh khi bỏ 7 ngân sách cực nhỏ, trong khi median đổi từ 1,5374 xuống 1,5370 và toàn bộ thứ hạng genre giữ nguyên.

## Nghiệm thu đã thực hiện

1. CSV chính thức có SHA-256 `8cae1a889381a30b3218d753318b8e63c24a611ac666b3f18a2008b989e44d18`, khớp từng byte với bản tái tạo từ `src/cleaning.py`: 9.961 ID duy nhất, 4.487 complete cases.
2. Q5 gốc trên `main` và Q5 mới chạy từ kernel sạch trên cùng CSV trong `movie_ds-env`; các đối chiếu liệt kê phía trên đều đạt.
3. Cả bảy figure render đủ. Đã kiểm tra title, legend, axis, annotation, nhãn cỡ mẫu, heatmap che ô n < 20 và bố cục ở ảnh PNG thực; sau sửa annotation, không còn chồng nhãn đáng kể.
4. Toàn bộ Notebook 02 chạy thành công trên bản sao tạm. Notebook chính chỉ nhận output mới của Q5; 87 cell Q1–Q4, gồm source, metadata, execution count và output, khớp nguyên trạng với head PR trước QA.
5. Sau commit `da1b2d9`, chạy lại toàn bộ notebook từ kernel sạch: 48/48 code cell thành công, không traceback và đủ 7/7 hình Q5. Sáu cell output thống kê Q5 khớp nguyên văn với commit trước sửa dependency, gồm Pearson 0,6407, Spearman 0,6748, các bảng/CI, hệ số và sensitivity. So sánh Git xác nhận 87/87 cell Q1–Q4 không đổi giữa parent và commit này; lần render lại chỉ sinh ID HTML và địa chỉ object tạm khác nhau trong `pandas.Styler`, không thay đổi số liệu.

## Giới hạn

Complete-case sample có selection bias tiềm tàng; số tiền là USD danh nghĩa, không phải đã điều chỉnh lạm phát; genre chồng lấn; chưa hiệu chỉnh nhiều so sánh; CI bootstrap của median không phải kiểm định cặp; chưa có CI cho hệ số OLS. R² là in-sample. Approximate ROI không phải lợi nhuận ròng; các hệ số là liên hệ mô tả, không phải nhân quả.
