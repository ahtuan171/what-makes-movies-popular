# Điều gì làm nên một bộ phim nổi tiếng? (What Makes Movies Popular?)

[Kho mã nguồn trên GitHub](https://github.com/ahtuan171/what-makes-movies-popular)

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
| 1 | Mức độ đầy đủ của dữ liệu ngân sách và doanh thu khác nhau thế nào theo ngôn ngữ gốc và thời kỳ phát hành, và chỉ giữ phim có đầy đủ dữ liệu tài chính làm thay đổi cơ cấu mẫu như thế nào? | Bùi Đặng Khả Tuân | Phân tích thống kê: **D3, D4, D5, D6** |
| 2 | Số lượng thể loại được gắn cho một phim có liên hệ với `popularity` trên TMDB hay không, và mối liên hệ này thay đổi thế nào giữa các giai đoạn phát hành? | Bùi Đặng Khả Tuân | Phân tích thống kê: **D2, D3, D4, D5, D6** |
| 3 | Chênh lệch điểm đánh giá giữa các ngôn ngữ gốc thay đổi thế nào khi xét thêm ngưỡng số phiếu và thời kỳ phát hành? | Nguyễn Thế Anh | Phân tích thống kê: **D4, D5, D6** |
| 4 | Thời lượng phim liên hệ với điểm đánh giá thế nào trong toàn mẫu, theo thể loại và thập niên? | Nguyễn Thế Anh | Phân tích thống kê: **D3, D4, D5, D6** |
| 5 | Trong các phim có đủ dữ liệu tài chính, ngân sách liên hệ với doanh thu thế nào, và tỷ suất sinh lời gần đúng khác ra sao theo thể loại và thời kỳ? | Phạm Anh Tuấn | Phân tích thống kê: **D2, D3, D4, D5, D6** |
| 6 | Các đặc trưng của phim có giúp nhận diện và xếp hạng những phim có độ phổ biến cao trên TMDB tốt hơn các mô hình cơ sở hay không? | Phạm Anh Tuấn | Học máy, mục 4.3; Notebook 03 |

Theo mục 5 của đề bài, mỗi thành viên trình bày hai câu mình phụ trách và cần giải thích được cả những phần khác của bài nộp khi được hỏi.

## Dữ liệu

**9500+ Popular Movies TMDB**, được đăng trên Kaggle bởi tài khoản `tushargoel04`.

- Trang Kaggle: https://www.kaggle.com/datasets/tushargoel04/9500plus-popular-movies-tmdb
- Nguồn gốc được khai báo: TMDB (The Movie Database), https://www.themoviedb.org/
- Giấy phép hiển thị trên Kaggle: **CC BY-NC-SA 4.0** (chỉ dùng phi thương mại; áp dụng yêu cầu ghi nguồn và chia sẻ tương tự)
- Tệp cục bộ: `9616 UNIQUE IMDB.csv` (tên tệp gây nhầm lẫn: dữ liệu đến từ TMDB chứ không phải IMDb, và có 9.961 `id` phim khác nhau chứ không phải 9.616)

<details>
<summary><strong>Thông tin nguồn dữ liệu</strong> — bấm để xem hồ sơ đầy đủ</summary>

**Ngày kiểm tra nguồn:** 2026-10-12

**Mục đích:** Ghi nhận nguồn gốc, tác giả/người đăng, giấy phép và phương thức thu thập dữ liệu để phục vụ việc sử dụng dữ liệu có trách nhiệm và có thể truy xuất.

#### 1\. Thông tin nhận diện

|Trường|Kết quả kiểm tra|Trạng thái / ghi chú|
|-|-|-|
|Tên bộ dữ liệu|`9500+ Popular Movies TMDB`|Theo tiêu đề trang Kaggle \[1]. Con số thực tế cần được đối chiếu với tệp dữ liệu đã tải; không suy ra số bản ghi chính xác chỉ từ tên.|
|Nền tảng lưu trữ / nơi đăng lại|Kaggle|Đã xác định từ URL \[1].|
|Tài khoản uploader trên Kaggle|`tushargoel04`|Xác định được từ slug trong URL. Đây là tên tài khoản, chưa đủ bằng chứng để khẳng định danh tính pháp lý hoặc tên đầy đủ của người đăng.|
|Creator / author của bộ dữ liệu|Chưa xác minh độc lập|Người tạo bộ dữ liệu có thể là uploader, nhưng không nên coi hai vai trò này là một nếu trang dữ liệu hoặc tài liệu đi kèm không xác nhận.|
|Nguồn gốc dữ liệu ban đầu|Phần About Dataset nêu TMDB (*The Movie Database*) là nguồn thông tin|Đây là tuyên bố nguồn gốc trong phần mô tả của uploader; chưa có bằng chứng độc lập xác nhận từng trường dữ liệu trong tệp đều được lấy trực tiếp từ TMDB. TMDB cung cấp API để truy xuất dữ liệu phim/chương trình TV \[2].|
|URL bản phân phối trên Kaggle|https://www.kaggle.com/datasets/tushargoel04/9500plus-popular-movies-tmdb|Nguồn phân phối đang được kiểm toán \[1].|
|URL nguồn gốc TMDB|https://www.themoviedb.org/|Trang chính thức của TMDB \[3].|
|URL tài liệu API TMDB|https://developer.themoviedb.org/docs/getting-started|Tài liệu API chính thức \[4].|
|Giấy phép được hiển thị trên Kaggle|CC BY-NC-SA 4.0|Theo trường License kiểm tra trên trang Kaggle. Liên kết giấy phép chính thức: https://creativecommons.org/licenses/by-nc-sa/4.0/. Hồ sơ này ghi nhận giấy phép được nền tảng hiển thị; chưa xác minh độc lập rằng uploader có quyền cấp phép cho tất cả nội dung TMDB có trong bộ dữ liệu.|
|Phương thức thu thập dữ liệu|Chưa xác minh được|Chưa tìm được bằng chứng đủ tin cậy để kết luận bộ dữ liệu được tạo bằng TMDB API, web scraping, nguồn trung gian hay kết hợp nhiều nguồn. Cũng chưa xác minh được tác giả có công bố mã thu thập, endpoint API, thời điểm truy vấn hoặc quy trình làm sạch dữ liệu hay không. Vì trang Kaggle có nội dung động và thông tin chi tiết không đọc được đầy đủ trong lần kiểm tra này, kết luận chính xác là “chưa xác minh được”, không phải khẳng định chắc chắn rằng tác giả không công bố.|
|Phiên bản / ngày thu thập dữ liệu gốc|Chưa xác minh được|Ghi lại ngày tải và phiên bản khi nhóm lấy dữ liệu thực tế.|

#### 2\. Đánh giá phương thức thu thập

##### 2.1. Bằng chứng từ phần About Dataset

Phần About Dataset do người dùng cung cấp mô tả TMDB là nguồn thông tin về phim và chương trình truyền hình, liệt kê các trường như tên, ngày phát hành, thể loại, ngôn ngữ gốc, điểm đánh giá, số lượt đánh giá, độ phổ biến, tóm tắt, ngân sách, hãng sản xuất, doanh thu và thời lượng. Phần này cũng tuyên bố bộ dữ liệu có **hơn 9.500 tiêu đề duy nhất** và nêu các trường hợp sử dụng như phân tích xu hướng, hệ thống gợi ý và phân tích cảm xúc.

Đây là bằng chứng rằng **mô tả của uploader tuyên bố dữ liệu có liên quan đến TMDB**; bản thân đoạn mô tả chưa đủ để xác minh độc lập nguồn gốc của từng trường dữ liệu.

##### 2.2. Phần mô tả có công bố cách thu thập hay không?

Trong đoạn About Dataset đã kiểm tra, tác giả **không nêu rõ**:

* Dữ liệu được lấy bằng TMDB API, web scraping hay tải từ nguồn trung gian;
* Endpoint/API cụ thể, mã thu thập hoặc notebook dùng để tạo tập dữ liệu;
* Ngày hoặc khoảng thời gian thu thập;
* Các bước lọc, làm sạch, hợp nhất hoặc loại bỏ trùng lặp.

Theo kết quả người dùng quan sát trên trang Kaggle ngày 2026-10-12, mục Code hiển thị `0` và tiêu chí Public Notebook trong phần `Usability → Credibility` hiển thị dấu ✗. Đây là ghi nhận trạng thái hiển thị trên trang tại thời điểm kiểm tra, không phải bằng chứng rằng mã nguồn không tồn tại ở bất kỳ nơi nào khác.

Tài liệu chính thức của TMDB xác nhận TMDB API là một phương thức lập trình để truy xuất dữ liệu và hình ảnh phim/chương trình truyền hình \[2, 4]. Tuy nhiên, sự tồn tại của API không chứng minh uploader đã sử dụng API để tạo ra bộ dữ liệu Kaggle này.

**Kết luận:** Trong những mục đã kiểm tra (About Dataset và trạng thái Code/Public Notebook trên trang Kaggle), chưa tìm thấy công bố hoặc bằng chứng đủ để xác định phương thức thu thập dữ liệu ban đầu. Có thể ghi “phương thức thu thập chưa được công bố trong các tài liệu đã kiểm tra/chưa xác minh được”; không nên tự kết luận là API hoặc scraping.

##### 2.3. Đối chiếu với tệp CSV

Theo xác nhận của người thực hiện, phần kiểm tra CSV đã hoàn tất và kết quả được xác nhận là đúng. Vì vậy, hồ sơ này không yêu cầu kiểm tra lại CSV. Phần cần kết luận ở đây là nguồn gốc, giấy phép và cách thu thập dữ liệu. Lưu ý rằng phần About Dataset mô tả cả phim và chương trình truyền hình, trong khi tên bộ dữ liệu nhấn mạnh “Popular Movies”; phạm vi dữ liệu được sử dụng trong dự án nên được mô tả theo CSV thực tế đã kiểm tra, không chỉ dựa vào phần giới thiệu.

#### 3\. Điều kiện sử dụng và ghi công

Giấy phép được hiển thị cho bản phân phối trên Kaggle là **CC BY-NC-SA 4.0** (Attribution-NonCommercial-ShareAlike 4.0 International) \[6]. Theo giấy phép này, khi sử dụng/chia sẻ tài liệu trong phạm vi được cấp phép, cần ghi công phù hợp, dẫn liên kết giấy phép, nêu các thay đổi; không được sử dụng cho mục đích thương mại; và khi chia sẻ tài liệu chuyển thể thuộc phạm vi giấy phép thì phải áp dụng giấy phép tương thích theo điều kiện ShareAlike. Xem toàn văn tại [Creative Commons BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).

* Không xem việc tải được tệp từ Kaggle hoặc việc trường License hiển thị CC BY-NC-SA 4.0 là bằng chứng rằng uploader có đủ quyền để cấp phép cho mọi trường dữ liệu/hình ảnh của bên thứ ba trong tập dữ liệu. Giấy phép Kaggle được ghi nhận ở đây là giấy phép được hiển thị trên trang phân phối, không phải xác nhận độc lập về quyền sở hữu hay thẩm quyền cấp phép.
* Xác minh riêng giấy phép của bản phân phối Kaggle và điều khoản áp dụng cho nội dung TMDB. Điều khoản API của TMDB quy định việc ghi công và có các hạn chế sử dụng; trang điều khoản cũng nêu hạn chế đối với ứng dụng AI/ML \[5]. Nếu dự án dùng dữ liệu này để huấn luyện, đánh giá hoặc vận hành hệ thống AI/ML, cần đọc điều khoản hiện hành và xác nhận quyền sử dụng phù hợp trước khi triển khai.
* FAQ của TMDB yêu cầu ghi nhận TMDB là nguồn dữ liệu/hình ảnh, đồng thời nêu yêu cầu hiển thị thông báo ghi công trong ứng dụng sử dụng API \[2]. Nếu áp dụng TMDB API/nội dung TMDB, hãy đối chiếu thông báo và logo theo hướng dẫn chính thức, không tự suy diễn rằng chỉ cần trích dẫn trong báo cáo là đủ.
* Không khẳng định TMDB là tác giả hoặc chủ sở hữu của mọi trường trong tệp Kaggle nếu chưa có tài liệu xác nhận phạm vi dữ liệu và quyền sở hữu tương ứng.

#### 4\. Mẫu ghi công tạm thời trong báo cáo

> Bộ dữ liệu “9500+ Popular Movies TMDB” được lấy từ trang Kaggle do tài khoản `tushargoel04` đăng tải. Trường License trên Kaggle được ghi nhận là **CC BY-NC-SA 4.0**. Phần About Dataset nêu TMDB (*The Movie Database*) là nguồn dữ liệu được khai báo, nhưng chưa xác minh độc lập việc trích xuất trực tiếp, phương thức thu thập, tác giả gốc và thẩm quyền cấp phép đối với toàn bộ dữ liệu nguồn. Nguồn: [Kaggle dataset page](https://www.kaggle.com/datasets/tushargoel04/9500plus-popular-movies-tmdb), truy cập ngày 2026-10-12. Giấy phép được hiển thị: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Tài liệu chính thức TMDB: [Developer FAQ](https://developer.themoviedb.org/docs/faq) và [API Terms of Use](https://www.themoviedb.org/api-terms-of-use?language=en-CA).

**Lưu ý:** Đây là bản ghi nhận nguồn gốc có bảo lưu đối với thông tin chưa xác minh, không phải kết luận pháp lý rằng bộ dữ liệu được phép tái phân phối hoặc sử dụng trong mọi loại dự án.

#### 5\. Kết luận tổng hợp

Dựa trên các bằng chứng đã kiểm tra và thông tin hiển thị trên trang Kaggle, có thể kết luận như sau:

1. **Nguồn phân phối và uploader:** Bộ dữ liệu được đăng trên Kaggle tại [9500+ Popular Movies TMDB](https://www.kaggle.com/datasets/tushargoel04/9500plus-popular-movies-tmdb), dưới tài khoản `tushargoel04`. Chưa xác minh độc lập được tên pháp lý của người đăng hoặc liệu tài khoản này có phải tác giả ban đầu duy nhất hay không.
2. **Nguồn gốc được khai báo:** Phần About Dataset nêu TMDB là nguồn dữ liệu. Đây là tuyên bố của người đăng; chưa có bằng chứng đủ để xác nhận dữ liệu được trích xuất trực tiếp từ TMDB hoặc mọi trường dữ liệu đều do TMDB cung cấp.
3. **Giấy phép:** Trang Kaggle hiển thị CC BY-NC-SA 4.0. Khi sử dụng bản phân phối này, cần ghi công, dẫn liên kết giấy phép, nêu thay đổi nếu có, không sử dụng cho mục đích thương mại theo giấy phép và tuân thủ điều kiện ShareAlike khi chia sẻ bản chuyển thể thuộc phạm vi giấy phép \[6]. Việc Kaggle hiển thị giấy phép không tự nó xác minh rằng người đăng có quyền cấp phép đối với mọi dữ liệu của bên thứ ba.
4. **Phương thức thu thập:** Trong phần About Dataset mà người dùng cung cấp, không có quy trình thu thập cụ thể. Theo kết quả người dùng quan sát, mục Code hiển thị `0` và `Public Notebook` có dấu ✗. Do đó, phương thức thu thập chưa được công bố trong các mục đã kiểm tra hoặc chưa xác minh được. Không đủ bằng chứng để kết luận dữ liệu được lấy bằng API, web scraping hay nguồn trung gian.
5. **Tình trạng CSV:** Phần kiểm tra CSV đã được người thực hiện xác nhận là đúng; kết luận này không thay thế việc xác minh nguồn gốc và quyền sử dụng dữ liệu.

**Kết luận chung:** Hồ sơ đã ghi nhận được URL Kaggle, tài khoản uploader, nguồn TMDB được khai báo, giấy phép hiển thị và kết quả kiểm tra về notebook/mã công khai. Tuy nhiên, nguồn gốc trực tiếp của từng trường dữ liệu, danh tính/tư cách tác giả gốc, phương thức thu thập và thẩm quyền cấp phép đối với dữ liệu TMDB vẫn chưa được xác minh độc lập. Với thông tin hiện có, nên mô tả phương thức thu thập là “chưa xác minh được từ các tài liệu công khai đã kiểm tra”, thay vì khẳng định API hoặc scraping. Nếu dự án sẽ được công bố rộng rãi, dùng thương mại hoặc dùng dữ liệu cho AI/ML, hãy kiểm tra điều khoản TMDB hiện hành và xin xác nhận/quyền cần thiết trước khi triển khai \[2, 5].

#### 6\. Tài liệu tham khảo

\[1] Kaggle. *9500+ Popular Movies TMDB*. https://www.kaggle.com/datasets/tushargoel04/9500plus-popular-movies-tmdb (truy cập 2026-10-12).

\[2] The Movie Database (TMDB). *FAQ — API access and attribution requirements*. https://developer.themoviedb.org/docs/faq (truy cập 2026-10-12).

\[3] The Movie Database (TMDB). *Official website*. https://www.themoviedb.org/ (truy cập 2026-10-12).

\[4] The Movie Database (TMDB). *Getting Started — API documentation*. https://developer.themoviedb.org/docs/getting-started (truy cập 2026-10-12).

\[5] The Movie Database (TMDB). *API Terms of Use*. https://www.themoviedb.org/api-terms-of-use?language=en-CA (điều khoản được truy cập/đối chiếu ngày 2026-10-12).

\[6] Creative Commons. *Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)*. https://creativecommons.org/licenses/by-nc-sa/4.0/ (truy cập 2026-10-12).



#### Cleaning V2 và kiểm tra đầu ra

Chạy `python src/cleaning.py` từ thư mục gốc sau khi đặt CSV vào `data/raw/`. Pipeline giữ nguyên nhãn ngôn ngữ gốc, loại 61 dòng trùng hoàn toàn và gom các nhãn thể loại/hãng hợp lệ theo ID. Danh sách nhãn được bỏ trùng và sắp xếp tất định. Nhãn trống và `Unspecified` được loại sau khi cắt khoảng trắng. Pipeline cũng chuẩn hóa khoảng trắng và xuống dòng trước khi nhận diện `Not provided` và `No Tagline`.

Giá trị 0 ở ngân sách, doanh thu và thời lượng được biểu diễn là thiếu. Trong 212 phim có điểm và số phiếu cùng bằng 0, điểm được đặt thành thiếu. Hai phim có điểm 0 và số phiếu dương (ID 854661 và 1040861) giữ nguyên điểm và được ghi nhận trong cảnh báo.

`movies.csv` có 9.961 ID duy nhất, gồm 4.487 phim đủ ngân sách và doanh thu. `movies_long.csv` có 83.678 dòng và cùng tập ID. `cleaning_report.json` ghi số lượng, dữ liệu thiếu và kết quả xác thực. SHA-256 của `movies.csv` dùng để kiểm chứng Q5 và Q6 là `8cae1a889381a30b3218d753318b8e63c24a611ac666b3f18a2008b989e44d18`.

</details>

---

### Quy trình và đơn vị phân tích

CSV gốc gồm 83.739 dòng, 14 cột và 9.961 phim phát hành từ 1920 đến 2023. Một ID có thể lặp theo tổ hợp thể loại và hãng. Bước tiền xử lý ở Notebook 01 bỏ 61 dòng trùng hoàn toàn, gom nhãn theo ID và chuẩn hóa giá trị thiếu.

| Notebook | Vai trò |
|---|---|
| [01 · Nguồn và chất lượng dữ liệu](notebooks/01_collection_exploration.ipynb) | Kiểm tra CSV gốc và giải thích các bước tiền xử lý |
| [02 · Phân tích Q1–Q5](notebooks/02_analysis.ipynb) | Phân tích độ bao phủ, độ phổ biến, điểm đánh giá và tài chính |
| [03 · Học máy Q6 và tổng kết đồ án](notebooks/03_ml_question.ipynb) | Phân loại hồi cứu và tổng kết Q1–Q6 |

## Kết quả chính

- **Q1 — Thiếu dữ liệu tài chính và thiên lệch chọn mẫu:** Việc chỉ giữ phim đủ dữ liệu tài chính để lại 4.487/9.961 phim (45,05%) và loại 54,95%. Tỷ trọng phim tiếng Anh tăng từ 72,29% lên 90,97% (+18,68 điểm phần trăm), còn giai đoạn 2020–2023 giảm từ 24,93% xuống 7,04%. Mức độ đầy đủ của dữ liệu tài chính liên hệ với nhóm ngôn ngữ (Chi-square = 1.452,30, Cramér's V = 0,382) và thời kỳ phát hành (Chi-square = 1.666,66, Cramér's V = 0,409). Dữ liệu không phân biệt được MAR với MNAR và chưa xác định hướng hoặc độ lớn sai lệch trong các ước lượng Q5.
- **Q2 — Số lượng thể loại và mức độ phổ biến:** Trong 9.899 phim có thể loại hợp lệ, liên hệ dương rất yếu (Spearman ρ = 0,0974, CI bootstrap 95% [0,0782; 0,1167], epsilon² = 0,0110). Trung vị nhóm 1 và 2 gần như bằng nhau, còn nhóm 3 nhỉnh hơn nhóm ≥4. Sau khi loại phim trên P99, ρ = 0,0961. Các ước lượng theo thời kỳ có khoảng tin cậy riêng và chưa có kiểm định trực tiếp giữa các thập niên. Popularity đo tại một snapshot TMDB, còn số nhãn có thể phản ánh cách gắn thẻ.
- **Q3 — Ngôn ngữ gốc và điểm đánh giá:** Chênh lệch điểm đổi chiều theo ngưỡng số phiếu: trung vị Korean − English lần lượt là −0,10; +0,70; +0,70 điểm ở các ngưỡng >0, ≥20 và ≥100 phiếu. Italian − English đổi từ −0,20 lên +0,10 rồi +0,30 điểm. Tại ngưỡng 20, Korean giữ 45,33% phim có phiếu, còn English giữ 97,08%, cho thấy điều kiện lọc thay đổi thành phần mẫu không đồng đều. Trong cùng thời kỳ ở ngưỡng này, Korean cao hơn English ở 3/3 kỳ đủ mẫu, Japanese ở 5/5 kỳ (mức chênh +0,2 đến +0,9 điểm); các CI mang tính khám phá, chưa hiệu chỉnh nhiều phép so sánh. Khác biệt tổng thể trên 8.615 phim có epsilon² = 0,0476. Kết quả không mô tả điểm của từng phim thay đổi khi nhận thêm phiếu.
- **Q4 — Thời lượng phim và điểm đánh giá:** Trên 9.665 phim, Spearman ρ = 0,3007 (CI bootstrap 95% [0,2823; 0,3193]). Trung vị điểm theo nhóm thời lượng không tăng đều. Hệ số theo thể loại và thập niên khác nhau; ba kịch bản chọn mẫu vẫn cho liên hệ dương. Đây là liên hệ quan sát được, không phải tác động nhân quả.
- **Q5 — Ngân sách, doanh thu và tỷ suất sinh lời gần đúng:** Trên 4.487 phim có đầy đủ dữ liệu tài chính (45,05% toàn bộ phim), Pearson log10 = 0,6407 và Spearman = 0,6748. Trung vị ROI gần đúng là 153,74%. Trung vị ROI theo thể loại và thời kỳ được trình bày cùng CI bootstrap và độ bao phủ. OLS log10 doanh thu theo log10 ngân sách, 9 biến chỉ báo thể loại và các biến chỉ báo thời kỳ có hệ số ngân sách 0,8756, R² = 0,4459 và Adjusted R² = 0,4441; mô hình đơn biến trên cùng mẫu có R² = 0,4105 và Adjusted R² = 0,4103. Bỏ 7 phim có ngân sách dưới 10.000 USD làm ROI trung bình thay đổi nhiều hơn ROI trung vị. USD là giá danh nghĩa và ROI gần đúng không phải lợi nhuận ròng.
- **Q6 — Phân loại hồi cứu phim có độ phổ biến cao:** Random Forest với các đặc trưng mô tả và ngân sách được chọn trên tập phát triển (AP CV 0,6520). Thêm ngân sách làm AP CV của Random Forest tăng 0,0696, nhưng thí nghiệm chưa tách được giá trị ngân sách khỏi tình trạng thiếu dữ liệu. Trên nhóm phim 2018–2023, AP là 0,5556, so với 0,3953 của Dummy và 0,5148 của Logistic Regression chỉ dùng năm. Logistic Regression với các đặc trưng mô tả đạt 0,5600 trên tập kiểm tra theo thời gian.

## Cấu trúc kho mã nguồn

```
what-makes-movies-popular/
├── README.md
├── slides.pdf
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

[Notebook 03](notebooks/03_ml_question.ipynb) tổng kết các kết quả và giới hạn của đồ án. Để đánh giá tiếp, nhóm cần thu thập nhiều snapshot có mốc thời gian rõ ràng, thử mô hình trên một nhóm phim chưa dùng trong quá trình phát triển và xác minh thời điểm từng trường metadata có thể được biết đến.

## Phản tư cá nhân

- **Phạm Anh Tuấn (24120238 - Nhóm trưởng, phụ trách Q5, Q6, điều phối & pipeline):**
  - *Khó khăn và cách giải quyết:* Với bài toán ML, em cần tránh rò rỉ dữ liệu giữa các giai đoạn phát hành và kiểm tra sự thay đổi của dữ liệu theo thời gian. Em chia các fold theo năm phát hành với cửa sổ mở rộng, đưa bước tiền xử lý vào `sklearn.pipeline.Pipeline` và viết unit test để kiểm tra pipeline.
  - *Bài học rút ra:* Chia tập ngẫu nhiên bằng K-Fold có thể cho kết quả lạc quan khi dữ liệu gắn với thời gian. Em cũng học cách xem xét sai số của mô hình và dùng Git để giữ các bước phân tích có thể tái lập.
  - *Sử dụng LLM:* Em hỏi LLM về cấu trúc Pipeline, các giả định của hồi quy OLS (heteroskedasticity, VIF) và cách chẩn đoán mô hình bằng Permutation Importance, Precision-Recall Curve. Em chạy và đối chiếu code, số liệu trên kernel `movie_ds-env`.

- **Bùi Đặng Khả Tuân (24120236 - Thành viên, phụ trách Q1, Q2, tiền xử lý & làm sạch dữ liệu):**
  - *Khó khăn và cách giải quyết:* Gần 55% phim không có đủ dữ liệu tài chính; một số giá trị thiếu được ghi là 0. Ngân sách và doanh thu cũng lệch phải do có những phim đạt doanh thu hàng tỷ USD. Em kiểm tra mức độ thiếu dữ liệu ở Q1, tính ROI gần đúng và dùng khoảng tin cậy bootstrap 95% cho trung vị thay vì dựa vào trung bình.
  - *Bài học rút ra:* Chỉ phân tích phim có đủ dữ liệu tài chính có thể làm lệch mẫu. Em dùng kiểm định phi tham số và bootstrap để đánh giá độ bất định khi phân phối dữ liệu không đáp ứng giả định chuẩn.
  - *Sử dụng LLM:* Em hỏi LLM cách đọc kết quả Chi-square và Cramér's V, rồi dùng gợi ý của LLM khi sửa hàm làm sạch dữ liệu đa nhãn trong `src/cleaning.py`. Em kiểm tra lại logic và số dòng đầu vào, đầu ra.

- **Nguyễn Thế Anh (24120164 - Thành viên, phụ trách Q3, Q4, kiểm định giả thuyết thống kê):**
  - *Khó khăn và cách giải quyết:* Mỗi phim có thể mang từ 1 đến 9 thể loại (Q2), còn số lượt bình chọn khác nhau nhiều giữa các nhóm ngôn ngữ (Q3). Em phân tầng theo thập niên, dùng Kruskal–Wallis kèm epsilon² và khoảng tin cậy bootstrap chưa hiệu chỉnh. Với Q3, em kiểm tra thêm các ngưỡng trên 0, ít nhất 20 và ít nhất 100 phiếu.
  - *Bài học rút ra:* Phân tầng giúp em thấy kết quả thay đổi khi so sánh các nhóm có cỡ mẫu và số lượt bình chọn khác nhau. Việc chênh lệch đổi dấu khi thay ngưỡng phiếu chưa đủ để kết luận có Simpson's paradox hay đã kiểm soát hết biến gây nhiễu.
  - *Sử dụng LLM:* Em tra cứu cú pháp và cách diễn giải epsilon-squared $\epsilon^2$, rank-biserial, cùng cách trình bày biểu đồ violin và boxplot trong Seaborn. Em chạy lại các kiểm định bằng SciPy để đối chiếu kết quả.

## Liêm chính học thuật và việc sử dụng LLM

Đề bài quy định vai trò gia sư cho LLM. [Nhật ký LLM](LLM_USAGE.md) ghi các lần hỗ trợ đáng kể, gồm chỉnh code, trình bày và QA. Thành viên chịu trách nhiệm tự kiểm chứng và giải thích nội dung bài nộp.

## Giấy phép và ghi nguồn

- Mã nguồn và tài liệu của dự án: Giấy phép MIT bên dưới.
- Dữ liệu: © những người tạo ra nó. Bộ dữ liệu được hiển thị trên Kaggle theo giấy phép CC BY-NC-SA 4.0 và được khai báo là đến từ TMDB; nhóm chỉ dùng cho mục đích giáo dục, phi thương mại. Sản phẩm này sử dụng dữ liệu TMDB do người đăng bộ dữ liệu khai báo nhưng không được TMDB bảo trợ hay chứng nhận.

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
