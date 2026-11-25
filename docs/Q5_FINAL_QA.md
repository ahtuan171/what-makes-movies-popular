# Q5 QA — Ngân sách, doanh thu và approximate ROI

**Trạng thái: STATIC REVIEW ONLY — CHƯA CHẠY CLEANING V2.** Không dùng báo cáo này như chứng nhận kết quả đã chạy. PR là draft để kiểm tra kỹ thuật; không merge trước khi kiểm chứng.

## Thay đổi

- Dùng `df_movies` và `is_complete_case` từ Q1; kiểm tra ID duy nhất, số phim, ngân sách/doanh thu hữu hạn và dương.
- Dùng `parse_q2_genres` từ Q2, không mã hóa `Unspecified`, giữ phim có danh sách rỗng trong mẫu tổng thể/hồi quy; loại cặp ID–genre lặp. JSON hỏng được báo lỗi thay vì âm thầm thay đổi mẫu.
- Dùng năm phát hành từ Q1; giữ định nghĩa era gốc của Q5 trên bản sao, không thêm cột era vào bảng phim chung.
- Giữ Pearson log10, Spearman, bootstrap 1.000 lần seed 42, ngưỡng 30 phim theo genre, ngưỡng 20 cho ô phân tầng, phân khúc 15/50 triệu USD, chín cờ genre, era tham chiếu 2010–2019, OLS và kịch bản bỏ ngân sách dưới 10.000 USD.
- Giữ bảng thống kê tài chính, top ROI, CI, cỡ mẫu, bảng phân tầng, hệ số hồi quy và bảng độ nhạy thứ hạng/hồi quy. Thêm kiểm tra thẳng hàng, hữu hạn, hạng ma trận. Thiếu hạng hoặc target không biến thiên phải báo lỗi.
- Thêm hình mean/median, tương quan theo genre, heatmap (che ô n < 20), hệ số trước/sau lọc; tách scatter và forest plot thành hình riêng; dùng ba panel riêng cho số tiền, multiplier và coverage thay cho trục đôi. Annotation phim lấy tọa độ từ dữ liệu. Thêm bảng phát hiện động.
- Sửa số mục 5.x, tham chiếu Q1 thay Q3, bỏ số cặp genre ghi cứng; sửa tổng kết Q5 cuối notebook và README vì không khớp kết quả lịch sử (era trước 1980 cao nhất trong bảng gốc, không phải 1980–1999; Animation/Mystery không phải hai genre dẫn đầu).
- Giữ nguyên 87 cell trước Q5 (nội dung, metadata, execution count, output); chỉ chỉnh đoạn Q5 của cell tổng kết chung. Các output Q5 cũ được xóa có chủ đích; chưa sinh output mới. Không xóa notebook tham chiếu, không sửa cleaning.py hay dataset.

## Đối chiếu cần thực hiện

| Chỉ số | Tham chiếu lịch sử (không phải kết quả PR) | Q5 gốc trên V2 / Q5 mới trên V2 |
|---|---:|---|
| Cỡ mẫu | 4.487 | Chưa chạy |
| Coverage | 45,05% | Chưa chạy |
| Pearson log10 / Spearman | 0,6407 / 0,6748 | Chưa chạy |
| Median ROI / multiplier | 1,54 / 2,54x | Chưa chạy |
| Mean ROI trước/sau | 8,69 / 4,98 | Chưa chạy |
| Số phim bỏ thử / mẫu còn lại | 7 / 4.480 | Chưa chạy |
| Hệ số log-budget trước/sau | 0,8756 / 0,8848 | Chưa chạy |
| R² trước/sau | 0,4459 / 0,4217 | Chưa chạy |

## Nghiệm thu

1. Dùng môi trường movie_ds-env và CSV Cleaning V2 đúng phiên bản; không commit raw/processed data.
2. Chạy notebook main trước thay đổi và notebook nhánh này trên cùng CSV, từ kernel sạch, lưu bản tạm để đối chiếu. So sánh ID và thứ tự, bảng genre/era, CI, cặp ID–genre, ô phân tầng, rank và hệ số OLS, R², thứ hạng và độ nhạy. Giải thích chênh lệch do chuẩn hóa nhãn nếu có; không ép kết quả bằng số lịch sử.
3. Kiểm tra bố cục bảy figure, nhãn, annotation, các ô nhỏ và khả năng đọc. Chỉ lưu lại output mới của Q5; giữ các cell và output khác.
4. Chạy toàn bộ Notebook 02 trên bản sao; kiểm tra kết quả downstream, cập nhật QA, README và phát hiện thực tế. Người phụ trách tự kiểm chứng và hoàn thiện diễn giải học thuật theo quy định môn học.

## Giới hạn

Complete-case sample có selection bias tiềm tàng; số tiền là USD danh nghĩa, không phải đã điều chỉnh lạm phát; genre chồng lấn; chưa hiệu chỉnh nhiều so sánh; CI bootstrap của median không phải kiểm định cặp; chưa có CI cho hệ số OLS. R² là in-sample. Approximate ROI không phải lợi nhuận ròng; các hệ số là liên hệ mô tả, không phải nhân quả.
