# Điều gì làm nên một bộ phim nổi tiếng? (What Makes Movies Popular?)

Đồ án cuối kỳ môn **CSC17104 – Lập trình cho Khoa học Dữ liệu**, Khoa Công nghệ Thông tin, Trường Đại học Khoa học Tự nhiên, ĐHQG-HCM (fit@hcmus).

Nhóm thực hiện một quy trình khoa học dữ liệu hoàn chỉnh, có thể tái lập trên một bộ dữ liệu phim công khai: thu thập và ghi chép nguồn dữ liệu, khám phá và làm sạch dữ liệu, đặt câu hỏi, rồi trả lời bằng phân tích, trực quan hoá và học máy. Chủ đề xuyên suốt là **điều gì quyết định độ nổi tiếng, điểm đánh giá của khán giả và doanh thu phòng vé của một bộ phim**: thể loại, ngân sách, ngôn ngữ, thời lượng, giai đoạn phát hành, hãng sản xuất và nhiều yếu tố khác.

Công cụ: Python 3.15, NumPy, pandas, SciPy, scikit-learn, Matplotlib, Seaborn, JupyterLab, Conda, Git & GitHub.

## Nhóm thực hiện

| MSSV | Họ và tên | Vai trò |
|---|---|---|
| 24120238 | Phạm Anh Tuấn | Nhóm trưởng |
| 24120236 | Bùi Đặng Khả Tuân | Thành viên |
| 24120164 | Nguyễn Thế Anh | Thành viên |

### Phân công câu hỏi và công việc

Môn học yêu cầu **2 × n câu hỏi** (n = 3 thành viên → 6 câu hỏi), mỗi câu có một người phụ trách, mỗi thành viên phụ trách hai câu, và có ít nhất một câu được trả lời bằng mô hình học máy. Bảng được cập nhật theo tiến độ thống nhất và triển khai của nhóm.

| # | Câu hỏi | Người phụ trách | Loại |
|---|---|---|---|
| 1 | Việc thiếu dữ liệu ngân sách và doanh thu có liên quan đến đặc điểm của phim hay không, và lọc complete-case làm thay đổi cơ cấu mẫu như thế nào? | Bùi Đặng Khả Tuân | Phân tích, non-ML |
| 2 | Số lượng thể loại được gắn cho một phim có liên hệ với `popularity` trên TMDB hay không, và mối liên hệ này thay đổi thế nào giữa các giai đoạn phát hành? | Nguyễn Thế Anh | Phân tích, non-ML (trước đây là Q6) |
| 3 | Chênh lệch điểm đánh giá giữa các nhóm ngôn ngữ gốc có còn đáng kể khi chỉ xét phim đủ lượt bình chọn và so sánh trong cùng giai đoạn phát hành hay không? | Nguyễn Thế Anh | Phân tích, non-ML (trước đây là Q5) |
| 4 | Mối liên hệ giữa thời lượng và điểm đánh giá, có xét thể loại, thời kỳ và lượt bình chọn | Phạm Anh Tuấn | Phân tích, non-ML (giữ nguyên Q4) |
| 5 | Mối liên hệ giữa ngân sách và doanh thu theo thể loại và thời kỳ phát hành | Bùi Đặng Khả Tuân | Phân tích, non-ML (trước đây là Q1) |
| 6 | Phân loại hồi cứu phim có popularity cao trong snapshot TMDB | Phạm Anh Tuấn | ML (trước đây là Q2; triển khai ở Notebook 03) |

## Dữ liệu

**9500+ Popular Movies TMDB**, được đăng trên Kaggle bởi tài khoản `tushargoel04`.

- Trang Kaggle: https://www.kaggle.com/datasets/tushargoel04/9500plus-popular-movies-tmdb
- Nguồn gốc được khai báo: TMDB (The Movie Database), https://www.themoviedb.org/
- Giấy phép hiển thị trên Kaggle: **CC BY-NC-SA 4.0** (chỉ dùng phi thương mại; áp dụng yêu cầu ghi nguồn và chia sẻ tương tự)
- Tệp cục bộ: `9616 UNIQUE IMDB.csv` (tên tệp gây nhầm lẫn: dữ liệu đến từ TMDB chứ không phải IMDb, và có 9.961 `id` phim khác nhau chứ không phải 9.616)

Nguồn gốc, các lưu ý về giấy phép và những điều chưa thể xác minh (tác giả gốc, phương pháp thu thập, thời điểm thu thập) được ghi trong [DATA_SOURCES.md](DATA_SOURCES.md). Tóm lại, người đăng **không công bố** phương pháp thu thập, vì vậy nhóm mô tả là **chưa xác minh** và không khẳng định việc dùng API hay cào dữ liệu.

### Lý do chọn bộ dữ liệu

Bản đầy đủ nằm ở mục 0 của [notebooks/01_collection_exploration.ipynb](notebooks/01_collection_exploration.ipynb); khi sửa ở đâu thì sửa cả hai nơi.

1. Chủ đề phim ảnh gần gũi, ai cũng có trải nghiệm riêng nên câu hỏi và kết quả dễ trình bày và dễ kiểm chứng bằng trực giác. Bộ dữ liệu có cả biến định lượng (`budget`, `revenue`, `runtime`, `vote_average`, `popularity`), biến phân loại (`genres`, `original_language`, `production_companies`) và biến thời gian (`release_date`, 1920–2023), đủ để đặt 6 câu hỏi ở nhiều góc độ, trong đó có một câu dùng học máy.
2. Dữ liệu thô: số 0 dùng thay cho giá trị thiếu, dạng long format lặp phim nhiều lần, chuỗi giữ chỗ như `Not provided`. Điều này phù hợp yêu cầu và buộc nhóm phải ghi lại từng quyết định tiền xử lý.
3. Kết quả có ý nghĩa thực tế: nhà sản xuất, hãng phát hành và nền tảng streaming quan tâm yếu tố nào đi cùng với độ nổi tiếng, điểm đánh giá và doanh thu.
4. Quy mô phù hợp (83.739 dòng, 9.961 phim, 14 cột) và giấy phép cho phép dùng trong học tập.

### Kích thước và cấu trúc

- **83.739 dòng × 14 cột**, gồm **9.961 phim khác nhau** (`id`), phát hành từ năm **1920 đến 2023**.
- Tệp ở dạng **long format**: với hầu hết các phim (9.942 trên 9.961) có một dòng cho mỗi tổ hợp *(thể loại, hãng sản xuất)*. 8.122 phim có nhiều hơn một thể loại, nên một phim có thể xuất hiện tới 105 lần với các cột còn lại bị lặp lại. Cần loại trùng về một dòng mỗi phim, hoặc gộp có chủ đích, trước khi tính bất kỳ thống kê nào.
- 61 dòng trùng khớp hoàn toàn với một dòng khác.

| Cột | Mô tả |
|---|---|
| `id` | Mã phim trên TMDB |
| `title` | Tên phim |
| `release_date` | Ngày và giờ phát hành, định dạng `dd-mm-YYYY HH:MM` |
| `genres` | Một nhãn thể loại mỗi dòng (ví dụ: Drama, Action, Comedy) |
| `original_language` | Ngôn ngữ gốc, dưới dạng tên (ví dụ: English, Japanese) |
| `vote_average` | Điểm đánh giá trung bình của khán giả, từ 0–10 |
| `vote_count` | Số lượt bình chọn làm nên `vote_average` |
| `popularity` | Điểm độ nổi tiếng của TMDB (chỉ là ảnh chụp tại một thời điểm, không phải thước đo ổn định) |
| `overview` | Tóm tắt nội dung (văn bản tự do) |
| `budget` | Ngân sách sản xuất, tính bằng USD |
| `production_companies` | Một hãng sản xuất mỗi dòng |
| `revenue` | Doanh thu phòng vé, tính bằng USD |
| `runtime` | Thời lượng, tính bằng phút |
| `tagline` | Khẩu hiệu quảng bá (văn bản tự do) |

### Các vấn đề chất lượng dữ liệu đã biết

Được phát hiện trong lần kiểm tra đầu tiên; phần xử lý đầy đủ nằm trong `notebooks/01_collection_exploration.ipynb`.

- **Số 0 được dùng để biểu thị dữ liệu thiếu**: trong 9.961 phim, 4.828 phim có `budget = 0`, 4.537 phim có `revenue = 0` và 147 phim có `runtime = 0`. Đây là các giá trị chưa biết chứ không phải số 0 thật, và phải được xử lý rõ ràng thay vì đưa vào tính trung bình. Các cột tiền tệ trải trên khoảng giá trị rất rộng (doanh thu lên tới khoảng 2,9 tỷ USD), nên bị lệch phải mạnh.
- **Có điểm đánh giá nhưng không có lượt bình chọn**: 212 phim có `vote_count = 0`, và 214 phim có `vote_average = 0`, nên điểm đánh giá của các phim này không mang thông tin.
- **Chuỗi giữ chỗ thay vì ô trống**: `overview` chứa `Not provided` và `tagline` chứa `No Tagline` (17.261 dòng).
- **Lệch về ngôn ngữ**: tiếng Anh chiếm ưu thế (7.201 trên 9.961 phim), tiếp theo là tiếng Nhật (716), tiếng Hàn (394), tiếng Tây Ban Nha (355) và tiếng Pháp (298).
- **Độ nổi tiếng chỉ là tại một thời điểm**: giá trị `popularity` nhỏ nhất vào khoảng 7,4, phản ánh cách chọn ra danh sách "phim nổi tiếng", nên dữ liệu không phải là mẫu ngẫu nhiên của mọi bộ phim.
- **Phạm vi**: mô tả trên Kaggle có nhắc tới cả chương trình truyền hình lẫn phim; phạm vi nhóm sử dụng sẽ được nêu dựa trên tệp dữ liệu thực tế.

## Câu hỏi

Thứ tự câu hỏi nghiên cứu được chuẩn hóa theo độ phức tạp phân tích tăng dần (từ kiểm toán mẫu, phân tích phân nhóm đến mô hình hóa và học máy):

- **Q1:** Việc thiếu dữ liệu ngân sách và doanh thu có liên quan đến đặc điểm của phim hay không, và việc chỉ sử dụng các phim có đầy đủ dữ liệu tài chính làm thay đổi cơ cấu mẫu phân tích như thế nào? (Bùi Đặng Khả Tuân)
- **Q2:** Số lượng thể loại được gắn cho một phim có liên hệ với `popularity` trên TMDB không, và mối liên hệ này thay đổi thế nào giữa các giai đoạn phát hành? (Nguyễn Thế Anh)
- **Q3:** Chênh lệch điểm đánh giá giữa các nhóm ngôn ngữ gốc có còn đáng kể khi chỉ xét phim đủ lượt bình chọn và so sánh trong cùng giai đoạn phát hành không? (Nguyễn Thế Anh)
- **Q4 (giữ nguyên Q4):** Thời lượng phim có liên hệ với điểm đánh giá như thế nào khi xét thể loại, giai đoạn phát hành và số lượt bình chọn? (Phạm Anh Tuấn)
- **Q5 (trước đây là Q1):** Trong các phim có đủ dữ liệu tài chính (kế thừa tập hợp con từ Q1), ngân sách và doanh thu liên hệ ra sao theo thể loại và giai đoạn phát hành? (Bùi Đặng Khả Tuân)
- **Q6 (trước đây là Q2):** Các metadata của phim có giúp phân loại hồi cứu phim thuộc nhóm popularity cao trong snapshot TMDB tốt hơn baseline không? (Phạm Anh Tuấn · ML được tổ chức tại `notebooks/03_ml_question.ipynb`).

## Kết quả chính

Trình bày theo thứ tự nghiên cứu chuẩn hóa Q1 – Q6:

- **Q1 — Thiếu dữ liệu tài chính & nguy cơ thiên lệch chọn mẫu:** Complete-case filtering chỉ giữ 4.487/9.961 phim (45,05%) và loại 54,95%. Tỷ trọng phim tiếng Anh tăng từ 72,29% lên 90,97% (+18,68 điểm phần trăm), còn giai đoạn 2020–2023 giảm từ 24,93% xuống 7,04%. Financial completeness liên hệ với nhóm ngôn ngữ (Chi-square = 1.452,30; Cramér's V = 0,382), giai đoạn phát hành rộng (Chi-square = 1.666,66; Cramér's V = 0,409) và phân phối popularity (rank-biserial = 0,182). Các pattern quan sát được chống lại một giả định MCAR đơn giản nhưng không phân biệt MAR với MNAR, cũng không xác định hướng hay độ lớn bias trong các ước lượng Q5.
- **Q2 — Số thể loại và popularity:** Trong 9.899 phim có thể loại hợp lệ, liên hệ dương rất yếu (Spearman ρ = 0,0974, CI bootstrap 95% [0,0782; 0,1167], epsilon² = 0,0110). Trung vị nhóm 1 và 2 gần như bằng nhau, còn nhóm 3 nhỉnh hơn nhóm ≥4. Sau khi loại phim trên P99, ρ = 0,0961. Các ước lượng theo thời kỳ có khoảng tin cậy riêng và chưa có kiểm định trực tiếp giữa các thập niên. Popularity đo tại một snapshot TMDB, còn số nhãn có thể phản ánh cách gắn thẻ.
- **Q3 — Ngôn ngữ và điểm đánh giá:** Mẫu chính có 8.615 phim thuộc 10 nhóm ngôn ngữ (Kruskal–Wallis H = 418,239, p = 1,75 × 10⁻⁸⁴, epsilon² = 0,0476). Khi nâng ngưỡng từ trên 0 lên ít nhất 20 phiếu, chênh lệch trung vị Korean so với English đổi từ −0,10 thành +0,70 điểm. Mẫu mới giữ 45,33% phim Korean và 97,08% phim English trong mẫu có phiếu. Các so sánh cùng thập niên dùng khoảng tin cậy khám phá, chưa hiệu chỉnh cho nhiều phép so sánh.
- **Q4 — Thời lượng và điểm đánh giá:** Trên 9.665 phim, Pearson r = 0,2622 và Spearman ρ = 0,3007. Hồi quy điều chỉnh có hệ số thời lượng 0,0678 điểm/10 phút (CI bootstrap 95% [0,0599; 0,0771]). Mô hình bậc hai tăng nhẹ R² trong mẫu từ 0,3734 lên 0,3757. Đây là các liên hệ quan sát được.
- **Q5 — Ngân sách, Doanh thu và Approximate ROI:** Trên 4.487 phim complete-case (coverage 45,05%), Pearson log-scale = 0,6407 và Spearman = 0,6748. Median revenue/budget là 2,54x (median approximate ROI 153,74%); Music và Romance có median ROI cao nhất trong các thể loại đủ mẫu, lần lượt 194,55% và 190,75%. Era trước 1980 có median multiplier 6,00x nhưng coverage chỉ 48,13%; era 2020–2023 chỉ đạt 12,73%. Hệ số log-budget của hồi quy là 0,8756 (R² trong mẫu 0,4459); sau khi bỏ thử 7 phim có budget dưới 10.000 USD, hệ số là 0,8848 và median ROI gần như không đổi. Đây là liên hệ mô tả trên USD danh nghĩa, không phải lợi nhuận ròng hay bằng chứng nhân quả.
- **Q6 — Phân loại hồi cứu popularity (trước đây là Q2):** Random Forest với metadata và ngân sách được chọn trên Development (AP CV 0,6520). Trên cohort 2018–2023, AP là 0,5556, so với 0,3953 của Dummy và 0,5148 của Logistic chỉ dùng năm. Logistic metadata đạt 0,5600 trên Holdout. PR #29 tích hợp đóng góp từ #20 và #28, hai phiên bản đã quan sát cohort này. Xem [QA Q6](docs/Q6_FINAL_QA.md).

## Cấu trúc kho mã nguồn

Cấu trúc thư mục (theo yêu cầu của môn học; các mục đánh dấu ⏳ chưa hoàn thành: còn để trống hoặc chưa được tạo):

```
what-makes-movies-popular/
├── README.md
├── DATA_SOURCES.md              # nguồn gốc, giấy phép và lưu ý về dữ liệu
├── Project-Description.pdf      # đề bài của môn học
├── LICENSE
├── environment.yml              # môi trường Conda `movie_ds-env`
├── 00_environment_smoke_test.ipynb   # kiểm tra môi trường (smoke test)
├── LLM_USAGE.md                 # ⏳ ghi chép việc sử dụng công cụ LLM
├── data/
│   ├── raw/                     # tệp CSV gốc (không commit)
│   └── processed/               # dữ liệu đã làm sạch (không commit)
├── src/                         # các module Python tái sử dụng
├── notebooks/
│   ├── 00_environment_smoke_test.ipynb   # kiểm tra môi trường (smoke test)
│   ├── 01_collection_exploration.ipynb   # khám phá và kiểm toán dữ liệu
│   ├── 02_analysis.ipynb                 # phân tích thống kê chuyên sâu 5 câu hỏi non-ML (Q1–Q5)
│   ├── 03_ml_question.ipynb              # câu hỏi học máy Q6 (phân loại hồi cứu popularity)
│   ├── 02_analysis_q3_q1.ipynb           # [Tham chiếu gốc] phân tích Q3 & Q1 cũ
│   ├── 02_analysis_Q2_Q4.ipynb           # [Tham chiếu gốc] phân tích Q4 & thiết kế ML cũ
│   └── 02_analysis_Q5_Q6.ipynb           # [Tham chiếu gốc] phân tích Q5 & Q6 cũ
└── slides.pdf                   # ⏳ chưa được tạo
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
   
7. **Chạy các notebook theo thứ tự** trong `notebooks/`: `01_collection_exploration` → `02_analysis` → `03_ml_question`.

## Liêm chính học thuật và việc sử dụng LLM

Công cụ LLM chỉ được dùng như một người hướng dẫn (giải thích khái niệm, lỗi và các hàm thư viện), không dùng để viết phần phân tích. Mỗi lần sử dụng đáng kể đều được ghi lại trong `LLM_USAGE.md`. Mọi thành viên phải có khả năng giải thích từng dòng của bài nộp.

## Giấy phép và ghi nguồn

- Mã nguồn và tài liệu của dự án: [Giấy phép MIT](LICENSE).
- Dữ liệu: © những người tạo ra nó. Bộ dữ liệu được hiển thị trên Kaggle theo giấy phép CC BY-NC-SA 4.0 và được khai báo là đến từ TMDB; nhóm chỉ dùng cho mục đích giáo dục, phi thương mại. Sản phẩm này sử dụng dữ liệu TMDB do người đăng bộ dữ liệu khai báo nhưng không được TMDB bảo trợ hay chứng nhận. Xem [DATA_SOURCES.md](DATA_SOURCES.md) để biết chi tiết và các lưu ý.
