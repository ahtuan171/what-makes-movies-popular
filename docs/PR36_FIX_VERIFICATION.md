# Trạng thái triển khai các sửa đổi review PR #36

Ngày kiểm tra: 26/11/2026. Nhánh: `feat/spec-compliance-restoration`.

| ID | Trạng thái | Bằng chứng / giới hạn |
|---|---|---|
| F01 | Đã sửa | Q2 mô tả `genre_count`, Spearman, Kruskal–Wallis, epsilon², bootstrap, thời kỳ và P99; Q3 có nhãn riêng cho phân tầng và ba ngưỡng phiếu. Bảng truy vết rubric nằm ở `docs/PR36_RUBRIC_TRACEABILITY.md`. |
| F02 | Đã sửa trong repository | README liên kết tới mục 13 Notebook 03 và nêu hướng phát triển ngắn. Mô tả PR trên GitHub chưa được thay đổi trong lượt triển khai cục bộ này. |
| F03 | Đã sửa | Notebook 01 gọi Q6 là phân loại/xếp hạng hồi cứu bằng metadata tại snapshot và giữ giới hạn thời điểm ghi nhận. |
| F04 | Đã sửa | Notebook 03 dùng đúng nhóm “ngôn ngữ gốc tiếng Anh”, không đồng nhất với Hollywood. |
| F05 | Đã sửa | Tách Q4/Q5; Pearson gần 0 được diễn giải là liên hệ tuyến tính quan sát được rất yếu, không phải tính độc lập. Notebook 01 cũng được sửa cùng nguyên tắc. |
| F06 | Đã sửa | Phân biệt quy ước zero-to-missing với cơ chế missingness; nêu giới hạn MCAR/MAR/MNAR. |
| F07 | Đã sửa và chạy lại | Cell hãng sản xuất loại NaN/rỗng/`Unspecified`, đếm ID duy nhất, xử lý tập rỗng và dùng nhãn biểu đồ trung tính. Kết quả mới: 9.880 hãng hợp lệ; 6.409 hãng một phim (64,87%); 190 hãng xuất hiện trong trên 20 phim. |
| F08 | Đã xác nhận ngày 26/11/2026 | Ba thành viên đã đọc, chỉnh và xác nhận phần reflection mang tên mình; Notebook 03 đã ghi nhận trạng thái này. |
| V01 | Đã chạy kiểm chứng local | Đã đọc rubric, chạy cleaning, unit test, smoke test và lần lượt Notebook 01–03 trên CSV local. Không có error output. GitHub CI/check vẫn nằm ngoài lần kiểm chứng local này. |

## Kết quả kiểm tra đã chạy

- `python -m unittest discover -s tests -v` trong `movie_ds-env`: **16/16 PASS**.
- `00_environment_smoke_test.ipynb` qua `nbconvert --execute`: **9 PASS, 0 error**.
- Fixture F07 gồm NaN, chuỗi rỗng, biến thể `Unspecified`, tên hợp lệ và ID lặp: **PASS**.
- `python -m compileall -q src tests`: **PASS**.
- Ba notebook là JSON hợp lệ; không còn conflict marker; `git diff --check`: **PASS**.
- Cleaning: **PASS**, 83.739 dòng đầu vào → bỏ 61 dòng trùng → 83.678 dòng long và 9.961 phim.
- Notebook 01: **22/22** code cells chạy, 0 error; Notebook 02: **41/41**, 0 error; Notebook 03: **16/16**, 0 error.
- CSV gốc SHA-256: `44c54cfe7a7bc3c6b50d396c38bb19b5945d3d61a86f6bfca3c5938d174321f5`.

## Việc còn lại trước khi đóng review

1. Trước khi nộp, đối chiếu lần cuối reflection đã xác nhận với `LLM_USAGE.md`.

## Kiểm chứng sau code review vòng 2

- R2-01 đến R2-05 đã được xác nhận và sửa trong Notebook 01: thống kê CSV thô, diễn giải Pearson, zero-to-missing/MAR–MNAR, phạm vi mẫu và ký tự BEL trong LaTeX.
- `LLM_USAGE.md` đã bổ sung mục “Rà soát và hoàn thiện PR #36” phản ánh đúng đợt hỗ trợ (mục 24 tại thời điểm bổ sung, nay là mục 26).
- Cleaning và unit test chạy lại: **16/16 PASS**.
- Smoke notebook: **9 PASS, 0 error**.
- Notebook 01/02/03 chạy lại lần lượt **22/22**, **41/41**, **16/16** code cells, không có error output.
- Quét toàn bộ source notebook không còn ký tự điều khiển ngoài newline, carriage return và tab.
- R2-06 đã **RESOLVED ngày 26/11/2026** sau khi ba thành viên xác nhận reflection mang tên mình.
