# Điều gì làm nên một bộ phim nổi tiếng? (What Makes Movies Popular?)

Đồ án cuối kỳ môn **CSC17104 – Lập trình cho Khoa học Dữ liệu**, Khoa Công nghệ Thông tin, Trường Đại học Khoa học Tự nhiên, ĐHQG-HCM (fit@hcmus).

Đồ án dùng một bộ dữ liệu phim công khai để thực hành quy trình khoa học dữ liệu có thể tái lập: ghi nguồn, khám phá và làm sạch dữ liệu, đặt câu hỏi, phân tích, trực quan hoá và xây dựng mô hình học máy. Nhóm tập trung vào mối liên hệ giữa độ phổ biến, điểm đánh giá, doanh thu với thể loại, ngân sách, ngôn ngữ, thời lượng, giai đoạn phát hành và hãng sản xuất.

Công cụ: Python 3.15, NumPy, pandas, SciPy, scikit-learn, Matplotlib, Seaborn, JupyterLab, Conda, Git & GitHub.

## Nhóm thực hiện

| MSSV | Họ và tên | Vai trò |
|---|---|---|
| 24120238 | Phạm Anh Tuấn | Nhóm trưởng |
| 24120236 | Bùi Đặng Khả Tuân | Thành viên |
| 24120164 | Nguyễn Thế Anh | Thành viên |

### Phân công câu hỏi và công việc

Môn học yêu cầu **2 × n câu hỏi** (n = 3 thành viên → 6 câu hỏi), mỗi câu có một người phụ trách, mỗi thành viên phụ trách hai câu, và có ít nhất một câu được trả lời bằng mô hình học máy. Bảng thể hiện người phụ trách cuối cùng; lịch sử commit và các ghi nhận trong `LLM_USAGE.md` phản ánh cả những đóng góp trước khi đổi phân công.

| # | Câu hỏi | Người phụ trách | Loại & tiêu chí chiều sâu |
|---|---|---|---|
| 1 | Mức độ đầy đủ của dữ liệu ngân sách và doanh thu khác nhau thế nào theo ngôn ngữ gốc và thời kỳ phát hành, và chỉ giữ phim có đầy đủ dữ liệu tài chính làm thay đổi cơ cấu mẫu như thế nào? | Bùi Đặng Khả Tuân | Phân tích non-ML: **D3, D4, D5, D6** |
| 2 | Số lượng thể loại được gắn cho một phim có liên hệ với `popularity` trên TMDB hay không, và mối liên hệ này thay đổi thế nào giữa các giai đoạn phát hành? | Bùi Đặng Khả Tuân | Phân tích non-ML: **D2, D3, D4, D5, D6** |
| 3 | Chênh lệch điểm đánh giá giữa các nhóm ngôn ngữ gốc có còn đáng kể khi chỉ xét phim đủ lượt bình chọn và so sánh trong cùng giai đoạn phát hành hay không? | Nguyễn Thế Anh | Phân tích non-ML: **D4, D5, D6** |
| 4 | Thời lượng phim liên hệ với điểm đánh giá thế nào trong toàn mẫu, theo thể loại và thập niên? | Nguyễn Thế Anh | Phân tích non-ML: **D3, D4, D5, D6** |
| 5 | Ngân sách liên hệ với doanh thu thế nào, và tỷ suất sinh lời gần đúng khác ra sao theo thể loại và thời kỳ? | Phạm Anh Tuấn | Phân tích non-ML: **D2, D3, D4, D5, D6** |
| 6 | Các đặc trưng của phim có giúp nhận diện và xếp hạng những phim có độ phổ biến cao trên TMDB tốt hơn các mô hình cơ sở hay không? | Phạm Anh Tuấn | Học máy, mục 4.3; Notebook 03 |

Theo mục 5 của đề bài, mỗi thành viên trình bày hai câu mình phụ trách và cần giải thích được cả những phần khác của bài nộp khi được hỏi.

## Dữ liệu

**9500+ Popular Movies TMDB**, được đăng trên Kaggle bởi tài khoản `tushargoel04`.

- Trang Kaggle: https://www.kaggle.com/datasets/tushargoel04/9500plus-popular-movies-tmdb
- Nguồn gốc được khai báo: TMDB (The Movie Database), https://www.themoviedb.org/
- Giấy phép hiển thị trên Kaggle: **CC BY-NC-SA 4.0** (chỉ dùng phi thương mại; áp dụng yêu cầu ghi nguồn và chia sẻ tương tự)
- Tệp cục bộ: `9616 UNIQUE IMDB.csv` (tên tệp gây nhầm lẫn: dữ liệu đến từ TMDB chứ không phải IMDb, và có 9.961 `id` phim khác nhau chứ không phải 9.616)

Nguồn gốc, giấy phép và những điều chưa thể xác minh (tác giả gốc, phương pháp thu thập, thời điểm thu thập) được ghi trong [DATA_SOURCES.md](https://github.com/ahtuan171/what-makes-movies-popular/blob/850a86f39561c0e8b3373b8b60e8f8170d7597db/DATA_SOURCES.md). Trong các mục Kaggle đã kiểm tra, chưa tìm thấy notebook công khai liên quan; kết luận này không bao quát mọi nơi có thể đăng phân tích. Phương thức thu thập và thời điểm ghi nhận từng trường chưa được xác minh.

### Quy trình và đơn vị phân tích

CSV gốc gồm 83.739 dòng, 14 cột và 9.961 phim phát hành từ 1920 đến 2023. Một ID có thể lặp theo tổ hợp thể loại và hãng. Bước tiền xử lý ở Notebook 01 bỏ 61 dòng trùng hoàn toàn, gom nhãn theo ID và chuẩn hóa giá trị thiếu.

| Notebook | Vai trò |
|---|---|
| [01 · Nguồn và chất lượng dữ liệu](notebooks/01_collection_exploration.ipynb) | Kiểm tra CSV gốc và giải thích các bước tiền xử lý |
| [02 · Phân tích Q1–Q5](notebooks/02_analysis.ipynb) | Phân tích độ bao phủ, độ phổ biến, điểm đánh giá và tài chính |
| [03 · Học máy Q6 và tổng kết đồ án](notebooks/03_ml_question.ipynb) | Phân loại hồi cứu và tổng kết Q1–Q6 |

## Kết quả chính

Trình bày theo thứ tự nghiên cứu chuẩn hóa Q1 – Q6:

- **Q1 — Thiếu dữ liệu tài chính và thiên lệch chọn mẫu:** Việc chỉ giữ phim đủ dữ liệu tài chính để lại 4.487/9.961 phim (45,05%) và loại 54,95%. Tỷ trọng phim tiếng Anh tăng từ 72,29% lên 90,97% (+18,68 điểm phần trăm), còn giai đoạn 2020–2023 giảm từ 24,93% xuống 7,04%. Mức độ đầy đủ của dữ liệu tài chính liên hệ với nhóm ngôn ngữ (Chi-square = 1.452,30, Cramér's V = 0,382) và thời kỳ phát hành (Chi-square = 1.666,66, Cramér's V = 0,409). Dữ liệu không phân biệt được MAR với MNAR và chưa xác định hướng hoặc độ lớn sai lệch trong các ước lượng Q5.
- **Q2 — Số lượng thể loại và mức độ phổ biến:** Trong 9.899 phim có thể loại hợp lệ, liên hệ dương rất yếu (Spearman ρ = 0,0974, CI bootstrap 95% [0,0782; 0,1167], epsilon² = 0,0110). Trung vị nhóm 1 và 2 gần như bằng nhau, còn nhóm 3 nhỉnh hơn nhóm ≥4. Sau khi loại phim trên P99, ρ = 0,0961. Các ước lượng theo thời kỳ có khoảng tin cậy riêng và chưa có kiểm định trực tiếp giữa các thập niên. Popularity đo tại một snapshot TMDB, còn số nhãn có thể phản ánh cách gắn thẻ.
- **Q3 — Ngôn ngữ gốc và điểm đánh giá:** Mẫu chính có 8.615 phim thuộc 10 nhóm ngôn ngữ (Kruskal–Wallis H = 418,239, p = 1,75 × 10⁻⁸⁴, epsilon² = 0,0476). Phim tiếng Hàn có trung vị thấp hơn phim tiếng Anh 0,10 điểm ở mẫu có trên 0 phiếu, rồi cao hơn 0,70 điểm ở mẫu có ít nhất 20 phiếu. Đây là thay đổi quan sát được khi đổi điều kiện chọn mẫu. Mẫu mới giữ 45,33% phim Korean và 97,08% phim English trong mẫu có phiếu. Các so sánh cùng thập niên dùng khoảng tin cậy khám phá, chưa hiệu chỉnh cho nhiều phép so sánh.
- **Q4 — Thời lượng phim và điểm đánh giá:** Trên 9.665 phim, Spearman ρ = 0,3007 (CI bootstrap 95% [0,2823; 0,3193]). Trung vị điểm theo nhóm thời lượng không tăng đều. Hệ số theo thể loại và thập niên khác nhau; ba kịch bản chọn mẫu vẫn cho liên hệ dương. Đây là liên hệ quan sát được, không phải tác động nhân quả.
- **Q5 — Ngân sách, doanh thu và tỷ suất sinh lời gần đúng:** Trên 4.487 phim có đầy đủ dữ liệu tài chính (45,05% toàn bộ phim), Pearson log10 = 0,6407 và Spearman = 0,6748. Trung vị ROI gần đúng là 153,74%. Trung vị ROI theo thể loại và thời kỳ được trình bày cùng CI bootstrap và độ bao phủ. OLS log10 doanh thu theo log10 ngân sách, 9 biến chỉ báo thể loại và các biến chỉ báo thời kỳ có hệ số ngân sách 0,8756, R² = 0,4459 và Adjusted R² = 0,4441; mô hình đơn biến trên cùng mẫu có R² = 0,4105 và Adjusted R² = 0,4103. Bỏ 7 phim có ngân sách dưới 10.000 USD làm ROI trung bình thay đổi nhiều hơn ROI trung vị. USD là giá danh nghĩa và ROI gần đúng không phải lợi nhuận ròng.
- **Q6 — Phân loại hồi cứu phim có độ phổ biến cao:** Random Forest với các đặc trưng mô tả và ngân sách được chọn trên tập phát triển (AP CV 0,6520). Thêm ngân sách làm AP CV của Random Forest tăng 0,0696, nhưng thí nghiệm chưa tách được giá trị ngân sách khỏi tình trạng thiếu dữ liệu. Trên nhóm phim 2018–2023, AP là 0,5556, so với 0,3953 của Dummy và 0,5148 của Logistic Regression chỉ dùng năm. Logistic Regression với các đặc trưng mô tả đạt 0,5600 trên tập kiểm tra theo thời gian. PR #29 tích hợp đóng góp từ #20 và #28, hai phiên bản đã quan sát nhóm phim này. Xem [kiểm chứng PR #29](https://github.com/ahtuan171/what-makes-movies-popular/blob/9884c3a8e90765b43b2ab3a5598c2332875e1aea/docs/Q6_FINAL_QA.md).

## Cấu trúc kho mã nguồn

```
what-makes-movies-popular/
├── README.md
├── environment.yml
├── LLM_USAGE.md
├── data/
│   ├── raw/
│   └── processed/
├── src/
└── notebooks/
    ├── 01_collection_exploration.ipynb
    ├── 02_analysis.ipynb
    └── 03_ml_question.ipynb
```

## Cách chạy

1. **Clone kho mã nguồn**
   ```bash
   git clone --branch submission/final-project https://github.com/ahtuan171/what-makes-movies-popular.git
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
4. **Mở JupyterLab.** Chạy `jupyter lab` trong môi trường `movie_ds-env`.
5. **Tải dữ liệu.** Để tệp CSV và các đầu ra tiền xử lý ở máy cục bộ. Khi commit, chỉ stage tệp cần nộp. Tải tệp CSV từ [trang Kaggle](https://www.kaggle.com/datasets/tushargoel04/9500plus-popular-movies-tmdb) và đặt vào `data/raw/` (tên tệp: `9616 UNIQUE IMDB.csv`).
6. **Sinh dữ liệu đã làm sạch.** Sau khi kích hoạt môi trường và tải CSV, chạy từ thư mục repo:
   ```bash
   python src/cleaning.py
   ```
   Lệnh tái tạo ba tệp trong `data/processed/`:
   - `movies.csv`: một dòng mỗi phim, kiểm tra đủ **9.961 ID duy nhất**. Hai cột `genres` và `production_companies` là danh sách không trùng được lưu bằng chuỗi JSON; Danh sách rỗng nghĩa là không có nhãn được ghi nhận.
   - `movies_long.csv`: giữ các tổ hợp thể loại/hãng sản xuất có trong dữ liệu gốc sau khi bỏ **61 dòng trùng hoàn toàn**, còn **83.678 dòng**;
   - `cleaning_report.json`: số dòng đầu vào/đầu ra, số dòng trùng và số giá trị thiếu theo cột ở cấp phim.
   
7. **Chạy theo thứ tự 01 → 02 → 03** để theo dõi luồng phân tích. Chọn kernel `movie_ds-env` và dùng **Restart Kernel and Run All Cells** cho từng notebook. Notebook 01 đọc CSV gốc và ghi lại quá trình tiền xử lý. Notebook 02 và 03 chạy độc lập từ `movies.csv`.

## Giới hạn

Snapshot TMDB chứa các phim được chọn theo tiêu chí chưa xác minh. Điểm popularity phản ánh thời điểm ghi nhận. Điều kiện lọc ảnh hưởng thành phần mẫu đánh giá và tài chính. Số tiền tính bằng USD danh nghĩa. Q6 đo phân loại hồi cứu trên dữ liệu TMDB tại thời điểm thu thập, không kiểm chứng dự báo trước phát hành. Nhóm phim 2018–2023 từng được quan sát trong quá trình phát triển; đánh giá độc lập cần dữ liệu chưa từng dùng và giao thức cố định trước khi xem kết quả.

## Kết luận và hướng phát triển

Các phát hiện chính, giới hạn và hướng phát triển được trình bày tại [phần tổng kết của Notebook 03](notebooks/03_ml_question.ipynb). Phản tư của từng thành viên nằm trong README bên dưới. Các hướng phát triển ưu tiên là thu thập nhiều snapshot có mốc thời gian rõ ràng, đánh giá trên một cohort chưa từng được dùng trong quá trình phát triển và bổ sung metadata có thời điểm khả dụng được xác minh.

## Phản tư cá nhân

> Mỗi thành viên cần tự sửa và xác nhận phần phản tư mang tên mình trước khi nộp. Các đoạn dựa trên phân công cũ và các tuyên bố về phần tự thực hiện vẫn cần đối chiếu; xem `LLM_USAGE.md`.

- **Phạm Anh Tuấn (24120238 - Nhóm trưởng, phụ trách Q5, Q6, điều phối & pipeline):**
  - *Khó khăn và cách giải quyết:* Thách thức lớn nhất là tránh rò rỉ dữ liệu (data leakage) và hiện tượng concept drift giữa dữ liệu quá khứ và giai đoạn 2018–2023 trong bài toán ML; việc đồng bộ pipeline hồi quy Q4 và phân loại Q6 đòi hỏi kiểm soát chặt chẽ cross-validation. Em đã giải quyết bằng cách chia fold thủ công theo năm phát hành với các cửa sổ thời gian mở rộng, đóng gói toàn bộ tiền xử lý vào `sklearn.pipeline.Pipeline` và viết unit test xác thực.
  - *Bài học rút ra:* Hiểu sâu sắc rằng chia tập ngẫu nhiên (random K-Fold) rất nguy hiểm khi dữ liệu có yếu tố thời gian; nắm vững cách diễn giải sai số thực tế và tầm quan trọng của tính tái lập (reproducibility) trong làm việc nhóm qua Git.
  - *Sử dụng LLM:* Sử dụng LLM như gia sư để rà soát kiến trúc Pipeline, kiểm tra các giả định hồi quy OLS (heteroskedasticity, VIF) và gợi ý các kỹ thuật chẩn đoán mô hình ML (Permutation Importance, Precision-Recall Curve). Mọi code và số liệu thực nghiệm đều được em tự chạy và đối chiếu trực tiếp trên kernel `movie_ds-env`.

- **Bùi Đặng Khả Tuân (24120236 - Thành viên, phụ trách Q1, Q2, tiền xử lý & làm sạch dữ liệu):**
  - *Khó khăn và cách giải quyết:* Đối mặt với dữ liệu tài chính bị thiếu nặng nề (gần 55%) và bị che giấu dưới dạng số 0; phân phối ngân sách và doanh thu bị lệch phải cực đoan với các bom tấn doanh thu hàng tỷ USD. Em đã vượt qua bằng cách xây dựng quy trình kiểm toán missingness chặt chẽ (Q1), tính toán Approximate ROI và sử dụng Bootstrap 95% CI cho trung vị thay vì trung bình cộng số học.
  - *Bài học rút ra:* Nhận thức rõ ràng về nguy cơ thiên lệch chọn mẫu (selection bias) khi phân tích complete-case; học được cách sử dụng kiểm định phi tham số và kỹ thuật bootstrap để đo lường độ bất định khi dữ liệu vi phạm giả định phân phối chuẩn.
  - *Sử dụng LLM:* Sử dụng LLM để giải thích các thuật toán kiểm định tính độc lập (Chi-square test, Cramér's V) và hỗ trợ debug hàm làm sạch dữ liệu đa nhãn trong `src/cleaning.py`. Em tự kiểm tra logic và đối chiếu từng bảng số dòng đầu vào/đầu ra.

- **Nguyễn Thế Anh (24120164 - Thành viên, phụ trách Q3, Q4, kiểm định giả thuyết thống kê):**
  - *Khó khăn và cách giải quyết:* Xử lý đa nhãn thể loại phức tạp khi mỗi phim có thể mang từ 1 đến 6 thể loại (Q2) và chênh lệch điểm đánh giá thay đổi khi các ngôn ngữ có quy mô số lượt bình chọn rất khác nhau (Q3). Em đã vượt qua bằng cách phân tầng theo thập niên, dùng Kruskal–Wallis kèm epsilon², bootstrap CI khám phá chưa hiệu chỉnh và phân tích độ nhạy ở các ngưỡng trên 0, ít nhất 20 và ít nhất 100 phiếu.
  - *Bài học rút ra:* Hiểu được vai trò của phân tầng theo biến quan sát và nguy cơ participation bias khi các nhóm có cỡ mẫu hoặc mức độ quan tâm rất khác nhau. Sự đổi dấu khi thay ngưỡng chọn mẫu không tự chứng minh Simpson's paradox hoặc cho thấy đã kiểm soát hết biến gây nhiễu.
  - *Sử dụng LLM:* Sử dụng LLM để tra cứu cú pháp và cách diễn giải các chỉ số kích thước hiệu ứng (epsilon-squared $\epsilon^2$, rank-biserial), cũng như tinh chỉnh cách trình bày biểu đồ violin và boxplot trên Seaborn. Mọi kết quả kiểm định đều được em tự chạy kiểm chứng trực tiếp bằng thư viện SciPy.

## Liêm chính học thuật và việc sử dụng LLM

Đề bài quy định vai trò gia sư cho LLM. [Nhật ký LLM](LLM_USAGE.md) ghi các lần hỗ trợ đáng kể, gồm chỉnh code, trình bày và QA. Thành viên chịu trách nhiệm tự kiểm chứng và giải thích nội dung bài nộp.

## Giấy phép và ghi nguồn

- Mã nguồn và tài liệu của dự án: Giấy phép MIT bên dưới.
- Dữ liệu: © những người tạo ra nó. Bộ dữ liệu được hiển thị trên Kaggle theo giấy phép CC BY-NC-SA 4.0 và được khai báo là đến từ TMDB; nhóm chỉ dùng cho mục đích giáo dục, phi thương mại. Sản phẩm này sử dụng dữ liệu TMDB do người đăng bộ dữ liệu khai báo nhưng không được TMDB bảo trợ hay chứng nhận. Xem [DATA_SOURCES.md](https://github.com/ahtuan171/what-makes-movies-popular/blob/850a86f39561c0e8b3373b8b60e8f8170d7597db/DATA_SOURCES.md) để biết chi tiết và các lưu ý.

<details>
<summary>Toàn văn giấy phép MIT</summary>

```text
MIT License

Copyright (c) 2026 Ah Tuấn

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

</details>
