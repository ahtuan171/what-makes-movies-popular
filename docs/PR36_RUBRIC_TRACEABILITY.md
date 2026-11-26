# Truy vết rubric cho PR #36

Nguồn rubric: `Project-Description.pdf`, mục 3.3–3.5. Bảng này đối chiếu tĩnh nội dung repository sau khi sửa review; trạng thái thực thi chỉ được chuyển thành PASS sau khi chạy lại notebook với CSV xác định.

## Định nghĩa tiêu chí non-ML

| Mã | Định nghĩa trong đề cương |
|---|---|
| D1 | Kết hợp bảng hoặc dataset khác và kiểm tra phép merge. |
| D2 | Reshape hoặc phân tích thời gian: pivot/melt, resampling, rolling, lag hoặc so sánh giữa các giai đoạn. |
| D3 | Biến dẫn xuất mới, có giải thích, được tạo từ cột thô. |
| D4 | Kiểm tra mẫu hình trong nhóm con hoặc sau khi xét biến thứ ba. |
| D5 | Định lượng bất định bằng CI, kiểm định hoặc effect size. |
| D6 | Kiểm tra kết luận dưới một lựa chọn hợp lý khác như rule làm sạch, ngưỡng ngoại lai hoặc cửa sổ thời gian. |

Mỗi câu non-ML phải dùng ít nhất hai tiêu chí; toàn bộ các câu phải phủ ít nhất bốn trong sáu tiêu chí.

## Bảng truy vết Q1–Q5

| Câu | Nhãn | Bằng chứng tĩnh trong Notebook 02 | Trạng thái |
|---|---|---|---|
| Q1 | D3, D4, D5, D6 | Tạo `financial_complete`; so sánh theo ngôn ngữ và giai đoạn; Chi-square, Cramér's V, rank-biserial; kiểm tra gộp nhóm/thay ngưỡng và chuyển dịch complete-case. | Đã chạy lại, không có error output. |
| Q2 | D2, D3, D4, D5, D6 | Tạo `genre_count`; so sánh các giai đoạn; Spearman, Kruskal–Wallis, epsilon² và bootstrap CI; phân tầng theo thời kỳ; bỏ popularity trên P99. | Nhãn đã sửa và notebook đã chạy lại. |
| Q3 | D4, D5, D6 | So sánh trong cùng thời kỳ; Kruskal–Wallis, epsilon² và bootstrap CI khám phá; ngưỡng `> 0`, `≥ 20`, `≥ 100` phiếu. | Nhãn đã bổ sung và notebook đã chạy lại. |
| Q4 | D3, D4, D5, D6 | Nhóm thời lượng/biến thời kỳ; phân tích theo thể loại và thập niên; Spearman và bootstrap CI; các kịch bản `≥ 50` phiếu, `runtime ≤ P99`, `runtime ≥ 40`. | Đã chạy lại, không có error output. |
| Q5 | D2, D3, D4, D5, D6 | Tạo log10 và approximate ROI; so sánh thời kỳ; phân tích theo thể loại/thời kỳ và mô hình có biến kiểm soát; bootstrap CI/OLS; độ nhạy khi bỏ ngân sách dưới 10.000 USD. | Đã chạy lại, không có error output. |

Không có câu nào khai báo D1 vì repository không dùng dataset thứ hai cho các câu phân tích. Các nhãn trên mô tả bằng chứng hiện có, không thay thế việc chấm rubric hoặc chạy lại output.

## Q6 và yêu cầu ML

| Yêu cầu | Bằng chứng tĩnh trong Notebook 03 | Trạng thái |
|---|---|---|
| Bài toán, người dùng, đặc trưng lúc chấm và leakage | Mục 6.1–6.3 định nghĩa phân loại/xếp hạng hồi cứu, tình huống sử dụng, đầu vào bị loại và giới hạn thời điểm metadata. | Có; giới hạn snapshot được nêu rõ. |
| Split phù hợp | Mục 6.2.1–6.2.2: Development trước 2018, tập kiểm tra 2018–2023 và CV theo cửa sổ thời gian mở rộng. | Có; tập kiểm tra từng được quan sát khi so sánh đặc trưng. |
| Ít nhất hai mô hình và baseline | Mục 6.4–6.6: Dummy, Logistic Regression và Random Forest trong pipeline. | Có. |
| Tune/CV và metric | Mục 6.4–6.6: AP là metric chính; chọn mô hình bằng CV trên Development; ngưỡng từ OOF. | Đã chạy lại, không có error output. |
| Phân tích lỗi | Mục 6.7: FNR/FPR theo năm, tình trạng ngân sách, ngôn ngữ và thể loại. | Có. |
| Giải thích mô hình và trả lời câu hỏi | Mục 6.8–6.9: permutation importance, ablation, kết luận và giới hạn. | Có. |

Các mã D2, D3, D5 ghi cạnh Q6 chỉ là mô tả kỹ thuật bổ sung; rubric ML được đánh giá theo sáu yêu cầu riêng ở trên.

## Mục 3.5 và README

Notebook 03 mục 13 có Key Findings, Limitations, Future Work và Individual Reflection. README bắt buộc chứa key findings và cách chạy theo mục 4 của đề cương; README đã liên kết tới phần tổng kết chi tiết. Ba thành viên đã xác nhận phần phản tư mang tên mình ngày 26/11/2026.

## Bằng chứng chạy

- Commit nền: `70088f994beacc1a7ae82cdc34dda4ee451ab26d`.
- SHA-256 CSV gốc: `44c54cfe7a7bc3c6b50d396c38bb19b5945d3d61a86f6bfca3c5938d174321f5`.
- Cleaning hoàn tất; unit test **16/16 PASS**; smoke notebook **9 PASS, 0 error**.
- Notebook 01: **22/22** code cells chạy, 0 error; Notebook 02: **41/41**, 0 error; Notebook 03: **16/16**, 0 error.
- Sau khi loại placeholder: 9.880 hãng hợp lệ; 6.409 hãng xuất hiện trong một phim (64,87%); 190 hãng xuất hiện trong trên 20 phim.
