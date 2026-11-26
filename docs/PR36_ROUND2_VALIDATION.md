# Xác minh Code Review PR #36 — Lần 2

Đối chiếu trên nhánh `feat/spec-compliance-restoration` sau commit `dcfbaca`, với source và output notebook local.

| ID | Kết luận xác minh | Cách xử lý |
|---|---|---|
| R2-01 | **Đúng.** Cell 17 dùng số cấp phim để diễn giải bảng 83.739 dòng CSV thô. | Viết lại toàn bộ nhận xét bằng số từ cell 16 và ghi rõ đơn vị cấp dòng/chưa chuẩn hóa. |
| R2-02 | **Đúng.** Cell 30 nói Pearson phát hiện “biến độc lập”. | Sửa thành liên hệ tuyến tính mạnh/yếu; Pearson gần 0 không chứng minh độc lập. |
| R2-03 | **Đúng.** Cell 0/17 và bullet dẫn tới Q1 vẫn có câu vượt quá bằng chứng. | Ghi zero-to-missing là quy ước, nêu ý nghĩa từng bản ghi chưa xác minh và giữ giới hạn MAR/MNAR. |
| R2-04 | **Đúng.** Cell 39 tính từng cột trên mẫu không thiếu riêng, không phải cùng mẫu 4.487 phim. | Ghi rõ 5.133 phim cho ngân sách, 5.424 phim cho doanh thu và mẫu complete-case 4.487 phim. |
| R2-05 | **Đúng.** Source cell 30 chứa `U+0007` trước `pprox`. | Thay bằng LaTeX `\\approx`; quét ký tự điều khiển ở cả ba notebook. |
| R2-06 | **Đúng, đã được con người xác nhận.** | Ba thành viên xác nhận phần mang tên mình ngày 26/11/2026; Notebook 03 đã cập nhật trạng thái. |
| R2-07 | **Đúng theo công việc thực tế.** PR #36 đã dùng Codex nhưng log dừng ở mục 23 tại thời điểm review vòng 2. | Đã bổ sung mục “Rà soát và hoàn thiện PR #36” trong `LLM_USAGE.md` (mục 24 tại thời điểm vòng 2, nay là mục 26 sau khi hợp nhất các lượt biên tập). |
| V02 | **Khoảng trống bằng chứng CI, không phải lỗi runtime.** | Chạy lại local sau sửa; CI vẫn là tùy chọn, không phải yêu cầu rubric đã xác nhận. |

## Điều kiện kiểm tra sau sửa

- **PASS:** Cell 16 in rõ phạm vi CSV thô; các số trong cell 17 được assert khớp output.
- **PASS:** Mục 6.1 phân biệt 5.133 phim có ngân sách, 5.424 phim có doanh thu và 4.487 complete-case.
- **PASS:** Không còn ký tự điều khiển bất thường trong source của cả ba notebook.
- **PASS:** Cleaning hoàn tất; unit test 16/16; smoke notebook 9 PASS, 0 error.
- **PASS:** Notebook 01 chạy 22/22 code cells, Notebook 02 chạy 41/41, Notebook 03 chạy 16/16; không có error output.
- **RESOLVED ngày 26/11/2026:** Ba thành viên đã xác nhận reflection mang tên mình.
