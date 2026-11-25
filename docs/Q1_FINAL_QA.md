# Q1 Final QA — Financial Missingness & Selection-Bias Risk

**Ngày kiểm định:** 2026-11-25

**Nhánh:** `refactor/q1-financial-missingness`

**Notebook chính thức:** `notebooks/02_analysis.ipynb`

**Môi trường:** `movie_ds-env`

## 1. Câu hỏi và phạm vi

> Việc thiếu dữ liệu ngân sách và doanh thu có liên quan đến đặc điểm của phim hay không, và việc chỉ sử dụng các phim có đầy đủ dữ liệu tài chính làm thay đổi cơ cấu mẫu phân tích như thế nào?

Q1 là phân tích non-ML trên `data/processed/movies.csv` do Cleaning V2 sinh ra. Q1 đánh giá coverage, composition shift và selection-bias risk; không điền khuyết tài chính, không thay đổi Cleaning V2 và không ước lượng tác động nhân quả. Q5 kế thừa đúng mặt nạ complete-case của Q1.

## 2. Vấn đề của phiên bản trước

- Chỉ báo ba trạng thái riêng lẻ nhưng chưa đối soát đầy đủ bốn trạng thái tài chính.
- Wilson interval trả về 0% cho nhóm rỗng, dễ gây diễn giải sai.
- Heatmap không hiện đồng thời tỷ lệ và cỡ mẫu, không phân biệt ô rỗng với 0 complete cases và không cảnh báo ô nhỏ.
- Composition shift chủ yếu trực quan hóa theo ngôn ngữ; phân tích thời kỳ và nhãn động chưa đầy đủ.
- Chưa có Chi-square assumptions, Cramér's V hoặc sensitivity analysis thực thi thật dù tài liệu từng nhắc robustness.
- Mann–Whitney chưa báo quartiles và probability of superiority.
- Kết luận chưa tạo handoff Q1 → Q5 đủ rõ.
- Notebook tích hợp thiếu interface `movies` có biến `decade` và thiếu import `spearmanr`, `kruskal`, khiến chạy tuần tự dừng ở Q2.

## 3. Cải tiến đã triển khai

Q1 được tổ chức lại thành tám mục: đặt vấn đề; kiểm toán bốn trạng thái; coverage theo ngôn ngữ/thời gian; heatmap kết hợp; composition shift; kiểm định/effect size; robustness; kết luận/handoff. Sáu code cells Q1 tạo bảy figure có mục đích riêng, các bảng chi tiết và assertions hồi quy.

Các thay đổi kỹ thuật chính:

- Giữ nguyên `df_movies`, `release_year`, `decade`, `has_valid_budget`, `has_valid_revenue`, `is_complete_case`.
- Kiểm tra bốn trạng thái loại trừ lẫn nhau, bao phủ đủ ID và đối soát 9.961 phim/4.487 complete cases.
- Wilson 95% CI trả `NaN` cho đầu vào rỗng hoặc không hợp lệ.
- Heatmap hiện `coverage + n`, dùng thang 0–100%, ký hiệu ô rỗng và gạch ô `n < 20` mà không lọc dữ liệu.
- Thêm composition trước/sau và shift bằng điểm phần trăm cho ngôn ngữ lẫn thời kỳ.
- Thêm Chi-square diagnostics, Cramér's V, Mann–Whitney quartiles, rank-biserial và probability of superiority.
- Thực thi ba nhóm sensitivity analysis, không thay đổi mặt nạ Q5.
- Bỏ suppression warnings toàn cục; giữ style học thuật xanh navy/gold/terracotta.
- Bổ sung interface cuối Q1 `movies = df_movies.copy()` và hai import dùng bởi source Q2 cũ. Source cells Q2–Q5 giữ nguyên 79/79.

## 4. Phương pháp thống kê

- **Coverage:** budget hợp lệ, revenue hợp lệ và giao của hai điều kiện.
- **Wilson 95% CI:** lượng hóa bất định của tỷ lệ, phù hợp hơn normal approximation ở mẫu nhỏ/tỷ lệ cực đoan; CI không loại sampling bias.
- **Chi-square independence test:** kiểm tra liên hệ giữa completeness và nhóm phân loại. Báo minimum expected frequency và tỷ lệ expected cells dưới 5 trước diễn giải.
- **Cramér's V:** độ lớn liên hệ trên contingency table; không dùng ngưỡng tùy ý như quy luật phổ quát.
- **Mann–Whitney U:** so sánh ranks/phân phối popularity, không trình bày như pure median test.
- **Sensitivity:** thay cách gộp ngôn ngữ, thời gian và ngưỡng cảnh báo ô nhỏ; tiêu chí tài chính không đổi.

## 5. Kết quả chính trên Cleaning V2

| Chỉ số | Kết quả |
|---|---:|
| Tổng phim duy nhất | 9.961 |
| Đủ budget và revenue | 4.487 (45,05%) |
| Chỉ có budget | 646 (6,49%) |
| Chỉ có revenue | 937 (9,41%) |
| Thiếu cả hai | 3.891 (39,06%) |
| Bị loại khi complete-case | 5.474 (54,95%) |
| English coverage | 56,69% (4.082/7.201) |
| Japanese coverage | 8,66% (62/716) |
| Korean coverage | 10,91% (43/394) |
| 2020–2023 coverage | 12,73% (316/2.483) |

English tăng từ 72,29% toàn bộ mẫu lên 90,97% complete cases (+18,68 pp). Japanese giảm từ khoảng 7,19% xuống 1,38%. Tỷ trọng 2020–2023 giảm từ 24,93% xuống 7,04%, trong khi 2000–2009 tăng từ 18,23% lên 27,21%.

## 6. Kiểm định và effect size

| Kiểm định | N | Statistic | df | p-value | Min expected | Expected < 5 | Effect size |
|---|---:|---:|---:|---:|---:|---:|---:|
| Top 5 language + Other × completeness | 9.961 | Chi-square = 1.452,30 | 5 | < 1e-300 | 134,24 | 0% | Cramér's V = 0,382 |
| Broad period × completeness | 9.961 | Chi-square = 1.666,66 | 4 | < 1e-300 | 277,03 | 0% | Cramér's V = 0,409 |

Các expected counts đều đạt điều kiện xấp xỉ. Statistical significance rất mạnh do cả pattern và cỡ mẫu lớn; Cramér's V được báo để người đọc đánh giá practical association.

Popularity của complete cases có Q1/median/Q3 = 14,70/19,10/29,47; nhóm thiếu ít nhất một trường là 12,81/16,39/24,75. Mann–Whitney U = 14.521.697; p = 1,7085e-55; rank-biserial = 0,182; probability of superiority (ties có nửa trọng số) = 0,591. Đây là association khiêm tốn, không phải bằng chứng popularity gây financial reporting.

## 7. Kết quả sensitivity analysis

English coverage là 56,69% (Wilson 95% CI [55,54%; 57,83%]); Non-English là 14,67% ([13,40%; 16,04%]), chênh +42,01 pp. Quan sát này giữ nguyên trong cả Top 5 + Other, Top 3 + Other và English/Non-English. Cramér's V tương ứng 0,382; 0,381; 0,378, nhưng không so sánh chúng như độ mạnh causal effect giữa các bảng có cấu trúc khác nhau.

Broad-period coverage: Pre-1980 48,13%; 1980–1999 64,54%; 2000–2009 67,24%; 2010–2019 46,87%; 2020–2023 12,73%. Kết luận về coverage thấp gần đây không phụ thuộc các thập niên lịch sử thưa.

| Ngưỡng cảnh báo heatmap | Ô đạt ngưỡng | Tỷ lệ phim được đại diện | Coverage gộp |
|---:|---:|---:|---:|
| 10 | 38 | 99,64% | 45,12% |
| 20 | 33 | 98,97% | 45,39% |
| 30 | 28 | 97,76% | 45,57% |

Do đó các quan sát chính không chỉ đến từ các ô rất nhỏ. Ngưỡng chỉ điều khiển cảnh báo trực quan; không phim nào bị loại khỏi Q1/Q5.

## 8. Regression và tương thích Q1 → Q5

Tất cả regression references được tái lập: missing budget 4.828; missing revenue 4.537; valid budget 5.133; valid revenue 5.424; complete 4.487; incomplete 5.474. Mặt nạ trước/sau sensitivity được so bằng exact `frozenset(id)` và giống nhau hoàn toàn.

Q5 tiếp tục chạy:

```python
df_fin = df_movies[df_movies['is_complete_case']].copy()
```

Full notebook chạy thành công 98/98 cells trên bản sao tạm từ kernel sạch. Outputs Q1 được lưu vào notebook chính thức; outputs Q2–Q5 trong tệp chính thức không bị ghi đè bởi lần kiểm thử toàn bộ.

## 9. Giới hạn còn lại

- Snapshot TMDB không cho biết quy trình và thời điểm báo cáo budget/revenue.
- Không có biến quan sát trực tiếp cho Hollywood, loại phát hành, streaming, COVID-19 hay lý do thiếu.
- Pattern quan sát được chống lại một giả định MCAR đơn giản nhưng không phân biệt MAR với MNAR.
- Composition shift không cho biết hướng/độ lớn bias của correlation hoặc approximate ROI trong Q5.
- Confidence intervals phản ánh sampling uncertainty theo mô hình nhị thức, không sửa lỗi coverage hoặc selection.

## 10. Tái lập

Từ thư mục gốc repository:

```bash
conda env create -f environment.yml   # bỏ qua nếu movie_ds-env đã tồn tại
conda activate movie_ds-env
python src/cleaning.py
jupyter notebook notebooks/02_analysis.ipynb
```

Chọn **Restart Kernel and Run All**. Dữ liệu raw/processed không được commit. Kiểm tra tự động trong Q1 sẽ dừng nếu số ID hoặc complete cases lệch regression reference.

## 11. Câu hỏi cần bảo vệ được

1. Vì sao không điền budget/revenue thiếu bằng mean hoặc median?
2. Coverage, composition shift và selection bias khác nhau thế nào?
3. Vì sao dùng Wilson interval, và CI không giải quyết vấn đề gì?
4. Chi-square kiểm tra điều gì; vì sao cần expected-frequency diagnostics và Cramér's V?
5. Vì sao Mann–Whitney không đơn thuần là median test?
6. Rank-biserial 0,182 và probability of superiority 0,591 được hiểu thế nào?
7. Robustness scenarios thay đổi gì và tuyệt đối không thay đổi gì?
8. Vì sao dữ liệu chống lại MCAR đơn giản nhưng không xác định MAR hay MNAR?
9. Q1 chứng minh sample shift nhưng chưa chứng minh bias của một ước lượng Q5 cụ thể ra sao?
10. Q5 kế thừa mặt nạ nào, cỡ mẫu nào và phạm vi khái quát nào?

Mọi thành viên cần tự đọc, chạy và giải thích được code/diễn giải. Nội dung có hỗ trợ của LLM phải được nhóm kiểm tra và phê duyệt trước khi nộp.
