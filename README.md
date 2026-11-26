# Điều gì làm nên một bộ phim nổi tiếng? (What Makes Movies Popular?)

Đồ án cuối kỳ môn **CSC17104 – Lập trình cho Khoa học Dữ liệu**, Khoa Công nghệ Thông tin, Trường Đại học Khoa học Tự nhiên, ĐHQG-HCM (fit@hcmus).

Nhóm thực hiện một quy trình khoa học dữ liệu hoàn chỉnh, có thể tái lập trên một bộ dữ liệu phim công khai: thu thập và ghi chép nguồn dữ liệu, khám phá và làm sạch dữ liệu, đặt câu hỏi, rồi trả lời bằng phân tích, trực quan hoá và học máy. Chủ đề xuyên suốt là **những đặc điểm nào đi cùng độ nổi tiếng, điểm đánh giá của khán giả và doanh thu phòng vé của một bộ phim**: thể loại, ngân sách, ngôn ngữ, thời lượng, giai đoạn phát hành, hãng sản xuất và nhiều yếu tố khác.

Công cụ: Python 3.15, NumPy, pandas, SciPy, scikit-learn, Matplotlib, Seaborn, JupyterLab, Conda, Git & GitHub.

## Nhóm thực hiện

| MSSV | Họ và tên | Vai trò |
|---|---|---|
| 24120238 | Phạm Anh Tuấn | Nhóm trưởng |
| 24120236 | Bùi Đặng Khả Tuân | Thành viên |
| 24120164 | Nguyễn Thế Anh | Thành viên |

### Phân công câu hỏi và công việc

Môn học yêu cầu **2 × n câu hỏi** (n = 3 thành viên → 6 câu hỏi), mỗi câu có một người phụ trách, mỗi thành viên phụ trách hai câu, và có ít nhất một câu được trả lời bằng mô hình học máy. Bảng được cập nhật theo tiến độ thống nhất và triển khai của nhóm.

| # | Câu hỏi | Người phụ trách | Loại & Tiêu chí chiều sâu |
|---|---|---|---|
| # | Câu hỏi | Người phụ trách | Loại & Tiêu chí chiều sâu |
|---|---|---|---|
| 1 | Việc thiếu dữ liệu ngân sách và doanh thu có liên quan đến đặc điểm của phim hay không, và lọc complete-case làm thay đổi cơ cấu mẫu như thế nào? | Bùi Đặng Khả Tuân | Phân tích (Non-ML): **D3, D4, D5, D6** |
| 2 | Số lượng thể loại được gắn cho một phim có liên hệ với `popularity` trên TMDB hay không, và mối liên hệ này thay đổi thế nào giữa các giai đoạn phát hành? | Nguyễn Thế Anh | Phân tích (Non-ML): **D2, D3, D4, D5, D6** |
| 3 | Chênh lệch điểm đánh giá giữa các nhóm ngôn ngữ gốc có còn đáng kể khi chỉ xét phim đủ lượt bình chọn và so sánh trong cùng giai đoạn phát hành hay không? | Nguyễn Thế Anh | Phân tích (Non-ML): **D4, D5, D6** |
| 4 | Mối liên hệ giữa thời lượng và điểm đánh giá, có xét thể loại, thời kỳ và lượt bình chọn | Phạm Anh Tuấn | Phân tích (Non-ML): **D3, D4, D5, D6** |
| 5 | Mối liên hệ giữa ngân sách và doanh thu theo thể loại và thời kỳ phát hành | Bùi Đặng Khả Tuân | Phân tích (Non-ML): **D2, D3, D4, D5, D6** |
| 6 | Phân loại hồi cứu phim có popularity cao trong snapshot TMDB | Phạm Anh Tuấn | Học máy (ML mục 4.3; kết hợp **D2, D3, D5**) |

## Dữ liệu

**9500+ Popular Movies TMDB**, được đăng trên Kaggle bởi tài khoản `tushargoel04`.

- Trang Kaggle: https://www.kaggle.com/datasets/tushargoel04/9500plus-popular-movies-tmdb
- Nguồn gốc được khai báo: TMDB (The Movie Database), https://www.themoviedb.org/
- Giấy phép hiển thị trên Kaggle: **CC BY-NC-SA 4.0** (chỉ dùng phi thương mại; áp dụng yêu cầu ghi nguồn và chia sẻ tương tự)
- Tệp cục bộ: `9616 UNIQUE IMDB.csv` (tên tệp gây nhầm lẫn: dữ liệu đến từ TMDB chứ không phải IMDb, và có 9.961 `id` phim khác nhau chứ không phải 9.616)

Nguồn gốc, các lưu ý về giấy phép và những điều chưa thể xác minh (tác giả gốc, phương pháp thu thập, thời điểm thu thập) được ghi trong [DATA_SOURCES.md](DATA_SOURCES.md). Phương thức thu thập và thời điểm snapshot chưa được xác minh.

- **Khai báo về công trình công khai (Declare existing work):** Tại thời điểm kiểm tra trên Kaggle, bộ dữ liệu có mục Code = 0 (chưa có public notebook nào liên quan được công bố). Toàn bộ 6 câu hỏi nghiên cứu, quy trình tiền xử lý và mã nguồn phân tích trong đồ án này đều do nhóm tự thiết kế và triển khai độc lập từ đầu.

### Quy trình và đơn vị phân tích

CSV gốc gồm 83.739 dòng, 14 cột và 9.961 phim phát hành từ 1920 đến 2023. Một ID có thể lặp theo tổ hợp thể loại và hãng. Cleaning V2 bỏ 61 dòng trùng hoàn toàn, gom nhãn theo ID và chuẩn hóa giá trị thiếu.

| Notebook | Vai trò |
|---|---|
| [01 · Nguồn và chất lượng dữ liệu](notebooks/01_collection_exploration.ipynb) | Kiểm toán CSV gốc và đọc báo cáo Cleaning V2 |
| [02 · Phân tích Q1–Q5](notebooks/02_analysis.ipynb) | Phân tích độ bao phủ, popularity, điểm đánh giá và tài chính |
| [03 · Học máy Q6](notebooks/03_ml_question.ipynb) | Phân loại hồi cứu bằng metadata và đánh giá trên cohort phát hành muộn hơn |

## Kết quả chính

Trình bày theo thứ tự nghiên cứu chuẩn hóa Q1 – Q6:

- **Q1 — Thiếu dữ liệu tài chính & nguy cơ thiên lệch chọn mẫu:** Complete-case filtering chỉ giữ 4.487/9.961 phim (45,05%) và loại 54,95%. Tỷ trọng phim tiếng Anh tăng từ 72,29% lên 90,97% (+18,68 điểm phần trăm), còn giai đoạn 2020–2023 giảm từ 24,93% xuống 7,04%. Financial completeness liên hệ với nhóm ngôn ngữ (Chi-square = 1.452,30; Cramér's V = 0,382), giai đoạn phát hành rộng (Chi-square = 1.666,66; Cramér's V = 0,409) và phân phối popularity (rank-biserial = 0,182). Các pattern quan sát được chống lại một giả định MCAR đơn giản nhưng không phân biệt MAR với MNAR, cũng không xác định hướng hay độ lớn bias trong các ước lượng Q5.
- **Q2 — Số thể loại và popularity:** Trong 9.899 phim có thể loại hợp lệ, liên hệ dương rất yếu (Spearman ρ = 0,0974, CI bootstrap 95% [0,0782; 0,1167], epsilon² = 0,0110). Trung vị nhóm 1 và 2 gần như bằng nhau, còn nhóm 3 nhỉnh hơn nhóm ≥4. Sau khi loại phim trên P99, ρ = 0,0961. Các ước lượng theo thời kỳ có khoảng tin cậy riêng và chưa có kiểm định trực tiếp giữa các thập niên. Popularity đo tại một snapshot TMDB, còn số nhãn có thể phản ánh cách gắn thẻ.
- **Q3 — Ngôn ngữ và điểm đánh giá:** Mẫu chính có 8.615 phim thuộc 10 nhóm ngôn ngữ (Kruskal–Wallis H = 418,239, p = 1,75 × 10⁻⁸⁴, epsilon² = 0,0476). Khi nâng ngưỡng từ trên 0 lên ít nhất 20 phiếu, chênh lệch trung vị Korean so với English đổi từ −0,10 thành +0,70 điểm. Mẫu mới giữ 45,33% phim Korean và 97,08% phim English trong mẫu có phiếu. Các so sánh cùng thập niên dùng khoảng tin cậy khám phá, chưa hiệu chỉnh cho nhiều phép so sánh.
- **Q4 — Thời lượng và điểm đánh giá:** Trên 9.665 phim, Spearman ρ = 0,3007 (CI bootstrap 95% [0,2823; 0,3193]). Trung vị điểm theo nhóm thời lượng không tăng đều. Hệ số theo thể loại và thập niên khác nhau; ba kịch bản chọn mẫu vẫn cho liên hệ dương. Đây là liên hệ quan sát được, không phải tác động nhân quả.
- **Q5 — Ngân sách, doanh thu và approximate ROI:** Trên 4.487 phim complete-case (coverage 45,05%), Pearson log10 = 0,6407 và Spearman = 0,6748. Median approximate ROI là 153,74%. Median ROI theo thể loại và thời kỳ được trình bày cùng CI bootstrap và độ bao phủ. OLS log10 doanh thu theo log10 ngân sách, 9 cờ thể loại và cờ thời kỳ có hệ số ngân sách 0,8756, R² = 0,4459 và Adjusted R² = 0,4441; mô hình đơn biến trên cùng mẫu có R² = 0,4105 và Adjusted R² = 0,4103. Bỏ 7 phim có ngân sách dưới 10.000 USD làm mean ROI thay đổi nhiều hơn median ROI. USD là giá danh nghĩa và approximate ROI không phải lợi nhuận ròng.
- **Q6 — Phân loại hồi cứu popularity:** Random Forest với metadata và ngân sách được chọn trên Development (AP CV 0,6520). Trên cohort 2018–2023, AP là 0,5556, so với 0,3953 của Dummy và 0,5148 của Logistic chỉ dùng năm. Logistic metadata đạt 0,5600 trên Holdout. PR #29 tích hợp đóng góp từ #20 và #28, hai phiên bản đã quan sát cohort này. Xem [kiểm chứng PR #29](https://github.com/ahtuan171/what-makes-movies-popular/blob/9884c3a8e90765b43b2ab3a5598c2332875e1aea/docs/Q6_FINAL_QA.md).

## Cấu trúc kho mã nguồn

```
what-makes-movies-popular/
├── README.md
├── DATA_SOURCES.md
├── LLM_USAGE.md
├── Project-Description.pdf
├── LICENSE
├── environment.yml
├── 00_environment_smoke_test.ipynb
├── data/
│   ├── raw/                     # CSV tải về
│   └── processed/               # đầu ra Cleaning V2
├── notebooks/
│   ├── 01_collection_exploration.ipynb
│   ├── 02_analysis.ipynb        # Q1–Q5
│   └── 03_ml_question.ipynb     # Q6
├── src/
└── tests/
```

## Cách chạy

1. **Clone kho mã nguồn**
   ```bash
   git clone https://github.com/ahtuan171/what-makes-movies-popular.git
   cd what-makes-movies-popular
   ```
2. **Tạo và kích hoạt môi trường** (tên môi trường là `movie_ds-env`, gồm Python 3.15.0, JupyterLab, IPyKernel, NumPy, pandas, SciPy, scikit-learn, Matplotlib và Seaborn với phiên bản cố định trong `environment.yml`)
   ```bash
   conda env create -f environment.yml
   conda activate movie_ds-env
   ```
3. **Đăng ký kernel** (chỉ cần nếu JupyterLab chưa hiện kernel của môi trường)
   ```bash
   python -m ipykernel install --user --name movie_ds-env --display-name "Python (movie_ds-env)"
   ```
4. **Kiểm tra môi trường.** Chạy `jupyter lab`, mở `00_environment_smoke_test.ipynb`, chọn kernel thuộc `movie_ds-env` rồi chọn **Kernel → Restart Kernel and Run All Cells**. Cả 9 mục phải có `✅ PASS` và không có `⚠️`. Nếu sửa phiên bản trong `environment.yml`, nhớ cập nhật phiên bản mong đợi trong notebook này.
5. **Tải dữ liệu.** Các tệp dữ liệu lớn và *không* được commit (xem `.gitignore`). Tải tệp CSV từ [trang Kaggle](https://www.kaggle.com/datasets/tushargoel04/9500plus-popular-movies-tmdb) và đặt vào `data/raw/` (tên tệp: `9616 UNIQUE IMDB.csv`).
6. **Sinh dữ liệu đã làm sạch.** Sau khi kích hoạt môi trường và tải CSV, chạy từ thư mục repo:
   ```bash
   python src/cleaning.py
   ```
   Lệnh tái tạo ba tệp trong `data/processed/`:
   - `movies.csv`: một dòng mỗi phim, kiểm tra đủ **9.961 ID duy nhất**. Hai cột `genres` và `production_companies` là danh sách không trùng được lưu bằng chuỗi JSON; Danh sách rỗng nghĩa là không có nhãn được ghi nhận.
   - `movies_long.csv`: giữ các tổ hợp thể loại/hãng sản xuất có trong dữ liệu gốc sau khi bỏ **61 dòng trùng hoàn toàn**, còn **83.678 dòng**;
   - `cleaning_report.json`: số dòng đầu vào/đầu ra, số dòng trùng và số giá trị thiếu theo cột ở cấp phim.
   
7. **Chạy theo thứ tự 01 → 02 → 03** để theo dõi luồng phân tích. Chọn kernel `movie_ds-env` và dùng **Restart Kernel and Run All Cells** cho từng notebook. Notebook 01 đọc CSV gốc và báo cáo Cleaning V2. Notebook 02 và 03 chạy độc lập từ `movies.csv`.
8. **Chạy kiểm thử** từ thư mục gốc bằng `python -m unittest discover -s tests -q`.

## Tổng kết và Đánh giá cá nhân (Summary and Reflection)

### 1. Các phát hiện chính (Key Findings)
1. **Thiên lệch chọn mẫu từ dữ liệu tài chính (Q1):** Việc chỉ lọc các phim có đầy đủ số liệu ngân sách và doanh thu (`complete-case`) loại bỏ tới **54,95%** số phim trong mẫu. Tỷ trọng phim tiếng Anh tăng vọt từ 72,29% lên 90,97%, đồng thời tỷ trọng các phim giai đoạn 2020–2023 giảm từ 24,93% xuống chỉ còn 7,04%. Mọi phân tích tài chính đều phải đặt trong bối cảnh mẫu bị lệch mạnh về phía Hollywood và các thập niên trước.
2. **Kinh phí lớn đi cùng doanh thu cao, nhưng không đảm bảo ROI và điểm đánh giá (Q4, Q5):** Ngân sách tương quan tuyến tính rất mạnh với doanh thu ($r = 0,712$), nhưng gần như độc lập với điểm đánh giá của khán giả ($r = -0,003$). Phim bom tấn kinh phí lớn có doanh thu danh nghĩa khổng lồ nhưng trung vị tỷ suất sinh lời ($ROI$) cao nhất lại thuộc về các thể loại kinh phí vừa và nhỏ như *Music* (194,55%) và *Romance* (190,75%).
3. **Hiện tượng đảo chiều điểm đánh giá do ngưỡng tham gia (Q3):** Điểm đánh giá thô của phim tiếng Hàn cao hơn tiếng Anh, nhưng khi áp ngưỡng tối thiểu $\ge 20$ lượt bình chọn thì mức chênh lệch trung vị đảo chiều (từ $-0,10$ thành $+0,70$ điểm), chứng minh vai trò then chốt của việc kiểm soát quy mô bình chọn để tránh thiên lệch từ nhóm khán giả ngách.
4. **Phát hiện bất ngờ nhất (Most Surprising Finding - Q2 & Q6):**
   - Số lượng nhãn thể loại gắn cho một bộ phim hầu như không có liên hệ với độ phổ biến ($
ho($\rho = 0,0974$)).
   - Trong mô hình học máy phân loại độ phổ biến (Q6), **thử nghiệm bóc tách (Ablation Study) cho thấy việc loại bỏ đặc trưng ngân sách (`budget`) lại giúp hiệu năng trên tập kiểm thử 2018–2023 tăng lên** (PR-AUC tăng từ 0,5556 lên 0,5676). Lý do: các phim gần đây thiếu ngân sách tới gần 75%, biến này trở thành nguồn nhiễu khi ngoại suy theo thời gian.

### 2. Các giới hạn (Limitations)
- **Về dữ liệu:** Snapshot tĩnh TMDB chỉ thu thập các phim có `popularity \ge 7,4`, không phải mẫu ngẫu nhiên toàn bộ phim. Thời điểm ghi nhận popularity không được công bố, khiến bài toán ML mang tính phân loại hồi cứu hơn là dự báo tương lai thực thụ trước công chiếu.
- **Về phương pháp:** Các phân tích phần lớn phản ánh tương quan quan sát, không khẳng định quan hệ nhân quả. Giá trị tiền tệ tính bằng USD danh nghĩa chưa điều chỉnh lạm phát. Thể loại phim mang tính đa nhãn chồng lấn.
- **Về phạm vi:** Chưa thu thập được chi phí marketing/phát hành (P&A), thông tin dàn diễn viên/đạo diễn danh tiếng, và điểm đánh giá của giới phê bình chuyên môn (Rotten Tomatoes, Metacritic).

### 3. Hướng phát triển tương lai (Future Work)
- **Thu thập chuỗi thời gian thực (Time-series data):** Thu thập các snapshot biến thiên trước và sau ngày công chiếu để xây dựng bài toán dự báo phòng vé và độ phổ biến theo thời gian thực.
- **Khai thác văn bản bằng NLP/LLM:** Ứng dụng kỹ thuật Sentence-Transformers hoặc TF-IDF để trích xuất đặc trưng ngữ nghĩa từ tóm tắt nội dung (`overview`) và khẩu hiệu (`tagline`).
- **Bổ sung dữ liệu nhân sự & mạng lưới:** Đưa vào các chỉ số danh tiếng của đạo diễn, diễn viên chính và phân tích mạng lưới hợp tác giữa các hãng sản xuất.

### 4. Đánh giá và phản tư cá nhân (Individual Reflection)

- **Phạm Anh Tuấn (24120238 - Nhóm trưởng, phụ trách Q4, Q6, điều phối & pipeline):**
  - *Khó khăn & cách vượt qua:* Thách thức lớn nhất là tránh rò rỉ dữ liệu (data leakage) và hiện tượng concept drift giữa dữ liệu quá khứ và giai đoạn 2018–2023 trong bài toán ML; việc đồng bộ pipeline hồi quy Q4 và phân loại Q6 đòi hỏi kiểm soát chặt chẽ cross-validation. Em đã giải quyết bằng cách áp dụng TimeSeriesSplit, đóng gói toàn bộ tiền xử lý vào `sklearn.pipeline.Pipeline` và viết unit test xác thực.
  - *Bài học rút ra:* Hiểu sâu sắc rằng chia tập ngẫu nhiên (random K-Fold) rất nguy hiểm khi dữ liệu có yếu tố thời gian; nắm vững cách diễn giải sai số thực tế và tầm quan trọng của tính tái lập (reproducibility) trong làm việc nhóm qua Git.
  - *Sử dụng công cụ LLM:* Sử dụng LLM như gia sư để rà soát kiến trúc Pipeline, kiểm tra các giả định hồi quy OLS (heteroskedasticity, VIF) và gợi ý các kỹ thuật chẩn đoán mô hình ML (Permutation Importance, Precision-Recall Curve). Mọi code và số liệu thực nghiệm đều được em tự chạy và đối chiếu trực tiếp trên kernel `movie_ds-env`.

- **Bùi Đặng Khả Tuân (24120236 - Thành viên, phụ trách Q1, Q5, tiền xử lý & làm sạch dữ liệu):**
  - *Khó khăn & cách vượt qua:* Đối mặt với dữ liệu tài chính bị thiếu nặng nề (gần 55%) và bị che giấu dưới dạng số 0; phân phối ngân sách và doanh thu bị lệch phải cực đoan với các bom tấn doanh thu hàng tỷ USD. Em đã vượt qua bằng cách xây dựng quy trình kiểm toán missingness chặt chẽ (Q1), tính toán Approximate ROI và sử dụng Bootstrap 95% CI cho trung vị thay vì trung bình cộng số học.
  - *Bài học rút ra:* Nhận thức rõ ràng về nguy cơ thiên lệch chọn mẫu (selection bias) khi phân tích complete-case; học được cách sử dụng kiểm định phi tham số và kỹ thuật bootstrap để đo lường độ bất định khi dữ liệu vi phạm giả định phân phối chuẩn.
  - *Sử dụng công cụ LLM:* Sử dụng LLM để giải thích các thuật toán kiểm định tính độc lập (Chi-square test, Cramér's V) và hỗ trợ debug hàm làm sạch dữ liệu đa nhãn trong `src/cleaning.py`. Em tự kiểm tra logic và đối chiếu từng bảng số dòng đầu vào/đầu ra.

- **Nguyễn Thế Anh (24120164 - Thành viên, phụ trách Q2, Q3, kiểm định giả thuyết thống kê):**
  - *Khó khăn & cách vượt qua:* Xử lý đa nhãn thể loại phức tạp khi mỗi phim có thể mang từ 1 đến 6 thể loại (Q2) và hiện tượng nghịch lý/đảo dấu tương quan khi so sánh điểm đánh giá giữa các ngôn ngữ có quy mô số lượt bình chọn chênh lệch quá lớn (Q3). Em đã vượt qua bằng cách phân tầng theo thập niên, thực hiện kiểm định Kruskal–Wallis kèm kiểm định hậu nghiệm Dunn-Bonferroni và tiến hành phân tích độ nhạy (sensitivity analysis) trên nhiều ngưỡng vote khác nhau.
  - *Bài học rút ra:* Hiểu được bản chất của việc kiểm soát biến gây nhiễu (confounding variables) và các bẫy thống kê khi so sánh hai nhóm có cỡ mẫu hoặc mức độ quan tâm quá chênh lệch (Simpson's paradox / participation bias).
  - *Sử dụng công cụ LLM:* Sử dụng LLM để tra cứu cú pháp và cách diễn giải các chỉ số kích thước hiệu ứng (epsilon-squared $\epsilon^2$, rank-biserial), cũng như tinh chỉnh cách trình bày biểu đồ violin và boxplot trên Seaborn. Mọi kết quả kiểm định đều được em tự chạy kiểm chứng trực tiếp bằng thư viện SciPy.


## Liêm chính học thuật và việc sử dụng LLM

Đề bài quy định vai trò gia sư cho LLM. [Nhật ký LLM](LLM_USAGE.md) ghi các lần hỗ trợ đáng kể, gồm chỉnh code, trình bày và QA. Thành viên chịu trách nhiệm tự kiểm chứng và giải thích nội dung bài nộp.

## Giấy phép và ghi nguồn

- Mã nguồn và tài liệu của dự án: [Giấy phép MIT](LICENSE).
- Dữ liệu: © những người tạo ra nó. Bộ dữ liệu được hiển thị trên Kaggle theo giấy phép CC BY-NC-SA 4.0 và được khai báo là đến từ TMDB; nhóm chỉ dùng cho mục đích giáo dục, phi thương mại. Sản phẩm này sử dụng dữ liệu TMDB do người đăng bộ dữ liệu khai báo nhưng không được TMDB bảo trợ hay chứng nhận. Xem [DATA_SOURCES.md](DATA_SOURCES.md) để biết chi tiết và các lưu ý.
