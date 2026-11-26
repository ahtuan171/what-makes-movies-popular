# LLM Usage Documentation

Dự án sử dụng ChatGPT để hỗ trợ học tập, giải thích phương pháp và rà soát kết quả trong quá trình thực hiện đồ án CSC17104 – Lập trình cho Khoa học Dữ liệu.

## 1. Notebook 01 — Data Exploration

- Hỗ trợ rà soát cách diễn giải EDA, phân biệt dữ liệu thô và dữ liệu ở cấp phim.
- Giải thích các vấn đề về missing values, duplicate records, correlation và giới hạn của dữ liệu.
- Gợi ý cải thiện Markdown, cấu trúc notebook và kiểm tra cú pháp code.

## 2. Notebook 02 — Q3: Original Language & Ratings (Q5 cũ)

- Hỗ trợ thiết kế quy tắc lọc theo `vote_count`, báo cáo cỡ mẫu và phân tích sự thay đổi thành phần mẫu khi thay đổi ngưỡng số phiếu.
- Hướng dẫn sử dụng Kruskal–Wallis, epsilon-squared và bootstrap confidence interval để mô tả khác biệt điểm giữa các nhóm ngôn ngữ.
- Hỗ trợ bổ sung so sánh với English trong cùng thập niên, rà soát vấn đề multiple comparisons và điều chỉnh cách diễn giải để không suy luận quan hệ nhân quả.
- Rà soát chất lượng nhãn `Chinese` và `cn`; giữ hai nhãn riêng khi dữ liệu chưa đủ bằng chứng để chuẩn hóa hoặc gộp.

## 3. Notebook 02 — Q2: Genre Count & Popularity (Q6 cũ)

- Hỗ trợ giải mã danh sách thể loại, tạo `genre_count` và xây dựng các nhóm số lượng thể loại.
- Hướng dẫn triển khai Spearman correlation, Kruskal–Wallis, bootstrap confidence interval và phân tích theo thập niên.
- Hỗ trợ kiểm tra độ vững bằng cách thay đổi cách nhóm, winsorize tại P99 và loại 1% phim có `popularity` cao nhất.
- Rà soát kết luận theo độ lớn hiệu ứng, làm rõ mối liên hệ rất yếu, không tăng đều và giới hạn do cách gắn nhãn metadata.

## 4. Documentation & Code Review

- Hỗ trợ soạn và cập nhật `docs/Q5_Q6_PROPOSAL.md` theo phương pháp và kết quả thực tế đã triển khai.
- Hỗ trợ rà soát code review trên GitHub, kiểm tra cấu trúc JSON của notebook, phát hiện lỗi cú pháp và đối chiếu số liệu trong Markdown với output.
- Hỗ trợ viết các kiểm tra hồi quy cục bộ nhằm xác nhận những phần phân tích được yêu cầu trong review vẫn còn trong notebook.

## 5. Verification & Responsibility

LLM được sử dụng như công cụ hỗ trợ, không thay thế quá trình phân tích và đánh giá của nhóm.

Notebook Q5–Q6 đã được chạy lại toàn bộ bằng môi trường `movie_ds-env` trên `data/processed/movies.csv`. Nhóm chịu trách nhiệm kiểm tra code, đọc biểu đồ, xác minh kết quả và giải thích các quyết định kỹ thuật. Những nội dung do LLM đề xuất chỉ được sử dụng sau khi được nhóm xem xét và điều chỉnh phù hợp.

Các kết luận trong báo cáo phải dựa trên dữ liệu và kết quả thực nghiệm, không dựa vào nhận định chưa được kiểm chứng của LLM. Mỗi thành viên phải có khả năng giải thích phần code và phân tích mình phụ trách.

## 6. Notebook 02 — Q4: Runtime & Ratings (PR #18)

- LLM hỗ trợ rà soát Pearson/Spearman, Bootstrap CI, biểu đồ và hồi quy mô tả điều chỉnh đồng thời `genre`, `decade`, `log1p(vote_count)`; GitHub Copilot hỗ trợ kiểm tra cục bộ trước merge.
- Notebook được chạy lại từ kernel sạch bằng `movie_ds-env`: 21/21 cell chạy thành công, không có traceback; output đã lưu trong notebook. Kết quả gồm Pearson r = 0,2622, Spearman ρ = 0,3007, hồi quy tuyến tính R² trong mẫu = 0,3734 và bậc hai R² trong mẫu = 0,3757.
- Diễn giải nêu rõ chênh lệch R² nhỏ, không đo năng lực dự đoán ngoài mẫu; nhóm genre chồng lấn, nhiều so sánh subgroup chưa hiệu chỉnh, `vote_count` làm thay đổi liên hệ có điều kiện và không suy luận nhân quả.

## 7. Notebook 02 — Thiết kế ML cho Q6 (Q2 cũ, PR #18)

- ChatGPT hỗ trợ xác định bài toán phân loại hồi cứu trong TMDB snapshot, không trình bày như dự báo trước phát hành.
- Hỗ trợ thiết kế nhãn P75 cố định trên development, temporal folds, phát hiện data leakage, lựa chọn baseline và hai mô hình ở Notebook 03.
- Kiểm toán missingness của `genres` và `production_companies` giải mã JSON, loại `Unspecified` và các nhãn giữ chỗ; assertions bao phủ giá trị null/blank, danh sách rỗng, placeholder-only, nhãn hợp lệ và danh sách hỗn hợp.
- Trên CSV đã tạo bằng pipeline chính thức, development/holdout lần lượt có 6.543/3.418 phim; cutoff P75 = 24,036 chỉ tính từ development. Missing `genres`: 32/30; `production_companies`: 195/363. Ba cửa sổ temporal CV đề xuất đều có cả hai lớp.

### Triển khai ML tiền nhiệm trong PR #28 (Q2 cũ, nay là Q6)

- Hỗ trợ thiết kế và xây dựng module tái sử dụng `src/q2_ml.py` đóng gói toàn bộ quy trình tiền xử lý, ColumnTransformer, expanding-window temporal CV và hàm đánh giá holdout.
- Hỗ trợ rà soát các cột bị loại khỏi đầu vào và xử lý metadata thiếu. PR #28 học từ điển genre trên toàn Development. Bản tích hợp chuyển bước này vào pipeline để học lại theo train của từng fold.
- Hướng dẫn triển khai mô hình học máy: so sánh `DummyClassifier(strategy="prior")`, `Year-Only Logistic`, `LogisticRegression` và `RandomForestClassifier`.
- Tối ưu hóa ngưỡng xác suất (probability threshold) trên dự đoán Out-Of-Fold của tập Development để tối đa hóa F1-score thay vì dùng ngưỡng mặc định 0.5.
- Đánh giá trên tập Holdout (2018–2023) với PR-AUC (Average Precision), ROC-AUC, F1, Accuracy, Brier score, Confusion Matrix và Permutation Importance.
- Hỗ trợ triển khai ablation và phân tích sai số theo năm. PR #28 dùng Holdout cho ablation. Bản tích hợp dùng temporal CV trên Development.
- Notebook 03 đã được chạy thành công 23/23 cells trên kernel `movie_ds-env` với đầy đủ đồ thị trực quan hóa và báo cáo số liệu.
- Thời điểm snapshot TMDB chưa rõ. P75 khóa trên toàn Development trước CV, nên kết quả có phạm vi phân loại hồi cứu.

## 8. Notebook 02 — Q1: Financial Missingness & Sample Selection (Q3 cũ, PR #16)

- GitHub Copilot supported review of missingness coverage, complete-case sample shifts, the Mann–Whitney comparison, and appropriate effect-size and uncertainty reporting.
- The review led to cautious language: observed associations argue against a simple MCAR interpretation but do not distinguish MAR from MNAR; complete-case filtering may introduce selection bias. Contextual explanations such as COVID-19, streaming, and survivorship are treated as hypotheses, not findings identified by this dataset.
- The final notebook run used `movie_ds-env` and the official processed CSV: 13/13 code cells passed. It reproduced 9,961 total movies, 4,487 complete cases, English share 72.29% to 90.97%, and Mann–Whitney rank-biserial `r = 0.182` (n = 4,487 and 5,474; medians 19.10 and 16.39).

## 9. Notebook 02 — Q5: Budget, Revenue & Approximate ROI (Q1 cũ, PR #16)

- GitHub Copilot supported review of log-scale correlations, genre/era and budget stratification, descriptive regression, bootstrap intervals, and sensitivity analysis.
- `revenue / budget` is labeled a revenue-to-budget ratio; `approx_roi = (revenue - budget) / budget` is labeled approximate ROI. Neither is net accounting profit. The 2.0x–2.5x comparison is presented only as an illustrative scenario, not a universal break-even rule.
- Genre/era comparisons are descriptive and overlap because genres are multi-label. Financial amounts are nominal USD; findings do not establish causal genre effects or generalize beyond the selected sample.
- The final run verified log-budget/log-revenue Pearson `r = 0.641`, Spearman `rho = 0.675`, and the 4,487-film sample. Removing seven budgets below USD 10,000 left the full-sample median approximate ROI and all 17 eligible genre median-rank positions unchanged; the multivariable model was also refit on the trimmed sample and its changed in-sample R2 is reported with that sample-size caveat.

## 10. Pipeline làm sạch dữ liệu & Kiểm định hồi quy (Branch: fix/cleaning-consistency)

- Hỗ trợ rà soát các bất cập giữa quyết định tiền xử lý ở Notebook 01 và pipeline chính thức `src/cleaning.py`: chuẩn hóa `vote_average` khi `vote_count == 0` thành `NaN`, bảo toàn điểm 0 ở 2 phim có bình chọn dương, loại bỏ nhãn placeholder `'Unspecified'` khỏi danh sách thể loại và hãng sản xuất, chuẩn hóa khoảng trắng/dòng mới trước khi đối soát placeholder văn bản `overview` và `tagline`.
- Hỗ trợ xây dựng bộ 13 unit tests trong `tests/test_cleaning.py` trên dữ liệu tổng hợp (synthetic DataFrames) và hàm xác thực `validate_cleaning`.
- Hỗ trợ thiết kế quy trình kiểm định hồi quy so sánh V1 và V2 theo từng ID phim, xác nhận tính bất biến của các thuộc tính không thay đổi và kiểm tra tính tương thích của dữ liệu sau chuẩn hóa với các kết quả tham chiếu của Q1–Q6.
- Toàn bộ code, unit tests và kiểm định hồi quy trên tập dữ liệu chính thức đều được thực thi và xác nhận bằng script độc lập trước khi cập nhật dữ liệu và báo cáo chất lượng `docs/CLEANING_V2_QA.md`.

Notebook outputs and conclusions are checked against the project data by the team. LLM assistance does not replace execution, verification, or the team's responsibility for the submitted analysis.

## 11. Tái cấu trúc và Chuẩn hóa Thứ tự Câu hỏi Nghiên cứu (Branch: refactor/research-question-order)

- Hỗ trợ xây dựng chiến lược ánh xạ an toàn (collision-safe mapping) để chuyển đổi thứ tự 6 câu hỏi nghiên cứu theo độ phức tạp phân tích tăng dần:
  * Q1 mới (Q3 cũ): Thiếu dữ liệu tài chính & thiên lệch chọn mẫu (Bùi Đặng Khả Tuân).
  * Q2 mới (Q6 cũ): Số lượng thể loại & Độ phổ biến (Nguyễn Thế Anh).
  * Q3 mới (Q5 cũ): Ngôn ngữ gốc & Điểm đánh giá (Nguyễn Thế Anh).
  * Q4 mới (Q4 cũ): Thời lượng & Điểm đánh giá (Phạm Anh Tuấn).
  * Q5 mới (Q1 cũ): Ngân sách, Doanh thu & Tỷ suất ROI xấp xỉ (Bùi Đặng Khả Tuân).
  * Q6 mới (Q2 cũ): Học máy – Phân loại hồi cứu độ phổ biến (Phạm Anh Tuấn).
- Hỗ trợ tổng hợp `notebooks/02_analysis.ipynb` từ các notebook chuyên biệt của từng thành viên (`02_analysis_q3_q1.ipynb`, `02_analysis_Q5_Q6.ipynb`, `02_analysis_Q2_Q4.ipynb`), bảo toàn 100% nguyên văn 49 code cells (kèm toàn bộ output và biểu đồ đã lưu) và kiểm định không xung đột biến dùng chung giữa Q1 và Q5.
- Hỗ trợ di chuyển thiết kế nghiên cứu học máy sang `notebooks/03_ml_question.ipynb` và cập nhật tài liệu `docs/QUESTION_REORDERING.md`.
- Toàn bộ quá trình kiểm định mã hóa hash sha256 cho từng code cell và kiểm tra cấu trúc JSON của notebook đều được thực thi và xác nhận bằng script độc lập trước khi tạo PR.

## 12. Hoàn thiện Q1 — Financial Missingness & Selection-Bias Risk

- Codex hỗ trợ trực tiếp tái cấu trúc Markdown và code của Q1 trong `notebooks/02_analysis.ipynb`: kiểm toán bốn trạng thái tài chính, Wilson 95% CI, heatmap có cỡ mẫu, composition shift, Chi-square diagnostics, Cramér's V, Mann–Whitney effect size và ba nhóm sensitivity analysis. Đây là hỗ trợ tạo/chỉnh code và nội dung phân tích, không chỉ tư vấn khái niệm.
- Codex hỗ trợ chuẩn hóa hệ thống biểu đồ, viết `docs/Q1_FINAL_QA.md`, cập nhật README và kiểm tra tính thận trọng của diễn giải MCAR/MAR/MNAR. Nhóm phải độc lập review, chạy lại và có khả năng giải thích toàn bộ nội dung trước khi sử dụng.
- Q1 được chạy từ kernel sạch bằng `movie_ds-env` trên Cleaning V2 và tái lập 9.961 phim, 4.487 complete cases, bốn trạng thái tài chính, Mann–Whitney U = 14.521.697 và rank-biserial = 0,182. Full Notebook 02 cũng được chạy thành công 98/98 cells trên bản sao tạm.
- Kiểm định hồi quy xác nhận exact complete-case ID set không đổi và source của 79/79 cells Q2–Q5 giữ nguyên. Hai import còn thiếu và interface `movies = df_movies.copy()` ở cuối Q1 được bổ sung tối thiểu để notebook tích hợp chạy tuần tự; không thay đổi phương pháp phân tích downstream.

## 13. Rà soát Q2 — Genre Count & Popularity

- Yêu cầu Codex rà soát và chỉnh Q2 trên Cleaning V2. Codex trực tiếp sửa code, Markdown, biểu đồ và tài liệu QA, đồng thời thêm bootstrap theo cặp cho Spearman theo thập niên. Các phép kiểm định và quy tắc chọn mẫu gốc được giữ.
- Codex chạy kiểm tra từ kernel sạch, đối chiếu kết quả với tham chiếu và ghi lại các thay đổi trong `docs/Q2_FINAL_QA.md`. Đề bài giới hạn LLM ở vai trò gia sư. Nhóm cần đối chiếu quy định môn học và tự thực hiện, giải thích phần phân tích dùng để nộp.

## 14. Rà soát kỹ thuật Q3 — Original Language & Rating

- Codex chỉnh trực tiếp code dùng chung dữ liệu, kiểm toán lọc mẫu, bố cục và biểu đồ, đồng thời cập nhật tài liệu QA. Các phép kiểm định, công thức hiệu ứng, seed bootstrap và diễn giải chính hiện có của nhóm được giữ.
- Codex chạy notebook từ kernel sạch và đối chiếu mẫu, chỉ số tham chiếu cùng kết quả downstream. Đề bài giới hạn LLM ở vai trò gia sư. Người phụ trách cần tự kiểm chứng, hiểu và viết phần diễn giải học thuật sử dụng trong bài nộp.
- Trong follow-up PR #25, Codex chỉnh cách trình bày các kết quả hiện có, viết lại ngắn gọn các đoạn diễn giải, thêm bảng phát hiện sinh từ kết quả đã tính và chạy lại Q3 để đối chiếu mẫu cùng chỉ số thống kê.

## 15. Rà soát Q4 — Runtime & Audience Rating

- Codex trực tiếp chỉnh code dùng chung dữ liệu và bộ phân tích nhãn thể loại, sắp xếp lại notebook, cập nhật sáu biểu đồ và rút gọn phần diễn giải. Các ngưỡng, seed, số lần bootstrap và mô hình mô tả được giữ.
- Codex chạy Q4 gốc, Q4 mới và toàn bộ Notebook 02, đối chiếu mẫu cùng kết quả và kiểm tra riêng ảnh hưởng của nhãn thể loại V1. Người phụ trách cần tự kiểm chứng, giải thích mọi bước và tuân thủ quy định về AI của môn học khi chuẩn bị bài nộp.

## 16. Rà soát Q5 — Budget, Revenue & Approximate ROI

- Codex trực tiếp hỗ trợ chỉnh code, Markdown và biểu đồ Q5 trên nhánh riêng: dùng mặt nạ Q1, parser Q2, thêm assertions dữ liệu/alignment, sửa tổng kết sai hoặc lỗi thời và cải thiện khả năng đọc của annotation. Đặc tả thống kê gốc, bootstrap seed, ngưỡng mẫu, phân tầng, hồi quy và sensitivity được giữ nguyên.
- Codex phát hiện và sửa dependency ẩn khi cell tương quan pooled gọi helper Spearman ở cell trước. Commit `da1b2d9` gọi trực tiếp `stats.spearmanr` với cùng guard, nên cell không còn phụ thuộc helper; phương pháp và kết quả không đổi.
- Q5 gốc trên `main`, Q5 mới và toàn bộ Notebook 02 đã được chạy từ kernel sạch bằng `movie_ds-env` trên cùng CSV Cleaning V2. Lần kiểm chứng cuối sau `da1b2d9` chạy thành công 48/48 code cell, không traceback, đủ 7 hình; Pearson 0,6407, Spearman 0,6748, bảng genre/era, bootstrap CI, phân tầng, hệ số hồi quy và sensitivity khớp kết quả trước sửa dependency. So sánh Git xác nhận 87/87 cell Q1–Q4 không bị thay đổi.
- Nhóm chịu trách nhiệm đọc lại code và hình, hiểu các giới hạn complete-case/nominal USD/genre chồng lấn, và chỉ sử dụng nội dung sau khi tự xác nhận phù hợp quy định môn học về AI.

## 17. Tích hợp Q6 — Phân loại hồi cứu popularity (PR #29)

- Codex đối chiếu hai PR, đề xuất giao thức thống nhất và trực tiếp chuyển preprocessing theo fold, model selection, OOF threshold, chẩn đoán và bảng kết quả từ hai triển khai cũ vào Notebook 03 và module Q6. Codex cũng chạy kiểm tra trên Cleaning V2 và ghi kết quả kỹ thuật trong `docs/Q6_FINAL_QA.md`.
- Phần kết luận và reflection học thuật do nhóm tự viết sau khi kiểm chứng theo quy định môn học.
- Trong lượt hoàn thiện PR #29, Codex rà soát logic, bổ sung biểu đồ và bảng bằng chứng từ kết quả sẵn có, viết ba test hồi quy Q6 và đối chiếu lần chạy kernel sạch trước/sau.

## 18. Hoàn thiện trình bày và tái lập

- Codex hỗ trợ trực tiếp chỉnh cấu trúc, mạch kể, diễn giải dựa trên kết quả hiện có, nhãn biểu đồ và README. Codex thêm phần đọc báo cáo Cleaning V2 ở Notebook 01, tách các ô dài ở Q5 và giải thích thêm chỉ số Q6.
- Codex hỗ trợ tái tạo dữ liệu, chạy notebook độc lập, đối chiếu đầu ra và rà soát tệp. Nhóm cần tự kiểm chứng và chuẩn bị nội dung học thuật dùng trong bài nộp theo quy định môn học.

## 19. Dọn kho mã nguồn

Codex hỗ trợ kiểm tra phụ thuộc, xóa notebook phát triển và báo cáo QA đã được thay thế, cập nhật đường dẫn và chạy kiểm thử. Các tên tệp cũ trong nhật ký ghi lại công việc tại thời điểm thực hiện. Bản gốc còn trong lịch sử Git. [Tài liệu phát triển](https://github.com/ahtuan171/what-makes-movies-popular/tree/9884c3a8e90765b43b2ab3a5598c2332875e1aea/docs) · [Notebook tham chiếu](https://github.com/ahtuan171/what-makes-movies-popular/tree/9884c3a8e90765b43b2ab3a5598c2332875e1aea/notebooks)

## 20. Refactor và rà soát bản Q1–Q3 trong PR #34

- Nhóm yêu cầu Codex biên tập riêng Q1, Q2 và Q3 từ phân tích gốc, theo cách trình bày của Q4–Q5 trong PR #33. Codex trực tiếp chỉnh Markdown, mã chọn mẫu và mã hiển thị bảng, biểu đồ trong notebook submission. Các nhận xét định lượng được đối chiếu với kết quả chạy lại.
- Khi rà soát lần cuối, Codex thống nhất nhãn câu hỏi và tiêu đề hình, bỏ biến màu dư, đổi tên ba biến Q2 trùng với Q4–Q5 và làm mới output. Codex chạy lại notebook gốc để đối chiếu ID, ngưỡng lọc, kiểm định, CI và kết quả theo từng kịch bản trên Cleaning V2.
- Codex chạy bản submission từ kernel sạch rồi chạy tiếp nguyên các ô Q4–Q5 ở commit `6ec452135a1a856829e2fde979148117ff499a34` trong bộ nhớ. Q4 dùng 9.665 phim. Q5 nhận đúng 4.487 ID qua `is_complete_case`. Đây là kết quả kiểm tra kỹ thuật của Codex. Việc tự thẩm định nội dung và quyết định phần dùng để nộp thuộc về từng thành viên theo quy định môn học.

- Ở lượt tích hợp cuối, nhóm yêu cầu Codex chuẩn hóa trình bày, gộp các ô liên quan và chuyển Q1–Q3 vào Notebook 02 trên nền `main`. Codex giữ các kết luận của sinh viên, bỏ lặp khoảng cách độ bao phủ Anh so với các ngôn ngữ còn lại trong bảng kiểm tra độ vững, và giữ phép so sánh Cramér’s V giữa các cách gộp.
- Codex chạy toàn bộ notebook tích hợp từ kernel sạch, kiểm tra ID mẫu Q5, đối chiếu bảng kết quả và xem các hình đã lưu. Nhóm cần tự xác nhận đối tượng sử dụng và quyết định mà mỗi câu hỏi hỗ trợ, nhất là Q2 và Q3.

- Theo yêu cầu của nhóm, Codex rút gọn Q1 thành sáu mục, bỏ phân tích Mann–Whitney U và các bảng kiểm tra độ vững lặp lại, giữ kiểm tra cỡ ô và ba hình chính. Codex cập nhật các tham chiếu đến phạm vi Q1 trong tổng hợp và README, chạy lại Notebook 02 từ kernel sạch và đối chiếu output cùng ID mẫu. Chủ câu hỏi cần duyệt phần kết luận sau khi bỏ mệnh đề về popularity.

## 21. Biên tập cuối Notebook 02 trên PR #34

- Theo yêu cầu của nhóm, Codex chỉnh trực tiếp Markdown Q1–Q5: thêm mục Đặt vấn đề có đánh số, chuẩn hóa tiêu đề, sửa phần giới thiệu, thuật ngữ nội bộ và một số câu văn. README được đồng bộ thuật ngữ. Các đoạn động cơ và kết luận do sinh viên viết được giữ về nội dung; Codex không thêm kết luận phân tích mới.
- Codex đối chiếu source mã phân tích và output số với bản trước biên tập, chạy notebook từ kernel sạch, kiểm tra số ID tài chính Q1–Q5 và ghi kết quả trong PR #34. Các phần còn thiếu về đối tượng sử dụng và quyết định được hỗ trợ cần người phụ trách bổ sung trước khi nộp, theo quy định sử dụng LLM của môn học.

## 22. Biên tập cuối phần động cơ nghiên cứu và thuật ngữ Notebook 02

- Theo yêu cầu của nhóm, Codex đề xuất và chỉnh trực tiếp các mục Đặt vấn đề Q1–Q5, rà soát văn phong tiếng Việt, thuật ngữ và dấu câu trong Markdown Notebook 02, đồng thời đồng bộ một số tên gọi trong README. Các mô tả về đối tượng sử dụng và giá trị thực tiễn là **đề xuất biên tập của LLM**, cần từng người phụ trách xác nhận; chúng không được xem là nội dung do sinh viên tự viết hoặc động cơ đã được sinh viên xác nhận.
- Codex không thay đổi phép phân tích, mã nguồn, quy tắc lọc mẫu, số liệu hoặc kết luận học thuật của nhóm. Nhóm cần tự đọc lại, chỉnh sửa và xác nhận nội dung trước khi nộp theo quy định sử dụng LLM của môn học.

## 23. Rà soát văn phong AI trong Notebook 02

- Theo yêu cầu của nhóm, Codex rà soát dấu hiệu trình bày máy móc dựa trên ví dụ từ một cuộc trao đổi Gemini về tài liệu khác. Codex trực tiếp rút bớt nhãn in đậm lặp lại, sửa các câu động cơ nghiên cứu theo cùng khuôn và làm rõ một số câu diễn giải hồi quy Q5. Các đề xuất về đối tượng sử dụng trong mục Đặt vấn đề vẫn cần người phụ trách xác nhận.
- Chỉ Markdown của Notebook 02 được sửa. Mã phân tích, output, số liệu, biểu đồ và quy tắc chọn mẫu được giữ nguyên.

## 24. Chỉnh văn phong Notebook 02 bằng no-ai-slop

- Theo yêu cầu của nhóm, Codex dùng skill `no-ai-slop` để phát hiện nhãn mở đầu lặp lại, chữ đậm không cần thiết và câu chuyển ý máy móc trong Markdown của Notebook 02. Codex sửa các đoạn đã nêu và một số lỗi viết hoa, câu chữ tại kết luận Q2–Q3; mã phân tích, số liệu và output được giữ nguyên.
- Các thành viên phụ trách cần tự đọc lại diễn giải và chịu trách nhiệm về nội dung dùng để nộp theo quy định môn học.

## 25. Biên tập cuối Notebook 03 (Q6)

- Codex hỗ trợ biên tập lời mở đầu, mục Đặt vấn đề, hệ thống đề mục 6.1–6.9 và thuật ngữ tiếng Việt; giữ nguyên thứ tự và nội dung mã phân tích Q6. README được đồng bộ với câu hỏi nghiên cứu và phạm vi phân loại hồi cứu.
- Động cơ thực tiễn về việc ưu tiên hồ sơ thiếu điểm phổ biến là tình huống giả định do LLM đề xuất. Phạm Anh Tuấn cần tự xác nhận nhu cầu, đối tượng sử dụng và nội dung học thuật này trước khi nộp; không trình bày đề xuất chưa được xác nhận như phần tự viết của sinh viên.
- Mọi diễn giải và kết luận cuối cùng vẫn do người phụ trách câu hỏi tự kiểm chứng, điều chỉnh và chịu trách nhiệm theo quy định môn học.
- Theo yêu cầu tiếp theo của nhóm, Codex dùng skill `no-ai-slop` để rà soát và rút gọn các đoạn lặp ý, lời nhắc người đọc chung chung và câu chuyển bước theo khuôn trong Markdown Notebook 03. Codex không thay đổi mã phân tích hoặc kết quả.

## 26. Rà soát và hoàn thiện PR #36

- **Công cụ:** Codex được sử dụng để đọc hai báo cáo code review, đối chiếu các phát hiện với source/output notebook và đề cương, đề xuất rồi áp dụng các sửa đổi được nhóm yêu cầu.
- **Phạm vi hỗ trợ:** Sửa nhãn phương pháp Q2–Q3; hiệu chỉnh diễn giải về phạm vi Q6, tương quan Pearson, zero-to-missing và missingness; lọc placeholder khỏi thống kê hãng; phân biệt thống kê CSV thô, thống kê hợp lệ riêng theo biến và mẫu complete-case; sửa ký tự điều khiển trong công thức; cập nhật README và tài liệu truy vết/kiểm chứng.
- **Kiểm chứng kỹ thuật:** Codex chạy `src/cleaning.py`, 16 unit tests, smoke notebook và lần lượt Notebook 01–03 trong `movie_ds-env` trên CSV local. Nhóm cần đọc output và tự xác nhận các kết luận học thuật trước khi nộp.
- **Xác nhận nội dung:** Ba thành viên đã xác nhận phần Individual Reflection mang tên mình ngày 26/11/2026. Codex không viết thay hoặc xác nhận trải nghiệm cá nhân của thành viên.

## 27. Rà soát văn phong ngoài Notebook 02–03

- Theo yêu cầu của nhóm, Codex dùng bộ quy tắc `no-ai-slop` để rà README, Notebook 01, tài liệu và comment/docstring trong mã nguồn. Codex rút gọn các câu quảng bá, bỏ từ nhấn mạnh không cần thiết và giữ nguyên số liệu, phương pháp cùng kết luận.
- Notebook 02 và Notebook 03 nằm ngoài phạm vi chỉnh sửa của lượt này.

## 28. Review vòng 4 của PR #36

- Codex đối chiếu các nhận xét trong `PR36_CODE_REVIEW_ROUND_4.md` với source, output và trạng thái Git. Câu so sánh doanh thu theo thập niên được làm rõ là mức tăng tuyệt đối; tên phương pháp CV trong reflection được sửa cho khớp triển khai.
- Nhánh PR được hợp nhất với `origin/main`; xung đột nhật ký được giải quyết bằng cách giữ ghi nhận của cả hai lượt biên tập.

## 29. Review vòng 5 của PR #36

- Codex kiểm chứng các phát hiện trong `PR36_CODE_REVIEW_ROUND_5.md`, hợp nhất bản biên tập Notebook 03 từ `main` và giữ phần tổng kết, reflection đã được xác nhận của nhóm.
- Các giới hạn snapshot, nhãn rubric Q1–Q5 và tham chiếu lịch sử trong tài liệu kiểm chứng được đồng bộ; code và output phân tích không thay đổi.

## 30. Review vòng 6 của PR #36

- Codex kiểm chứng các nhận xét trong `PR36_CODE_REVIEW_ROUND_6.md`, làm rõ giới hạn về thời điểm ghi nhận từng trường trong snapshot Q6 và cập nhật bảng truy vết theo các heading 6.1–6.9.
- README giữ phát hiện mức tăng AP CV khi thêm ngân sách cùng cảnh báo chưa tách được giá trị ngân sách khỏi tình trạng thiếu dữ liệu. Code, output và phương pháp phân tích không thay đổi.
