# Hồ sơ nguồn dữ liệu — 9500+ Popular Movies TMDB

**Ngày kiểm tra nguồn:** 2026-10-12  
**Mục đích:** Ghi nhận nguồn gốc, tác giả/người đăng, giấy phép và phương thức thu thập dữ liệu để phục vụ việc sử dụng dữ liệu có trách nhiệm và có thể truy xuất.

## 1\. Thông tin nhận diện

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

## 2\. Đánh giá phương thức thu thập

### 2.1. Bằng chứng từ phần About Dataset

Phần About Dataset do người dùng cung cấp mô tả TMDB là nguồn thông tin về phim và chương trình truyền hình, liệt kê các trường như tên, ngày phát hành, thể loại, ngôn ngữ gốc, điểm đánh giá, số lượt đánh giá, độ phổ biến, tóm tắt, ngân sách, hãng sản xuất, doanh thu và thời lượng. Phần này cũng tuyên bố bộ dữ liệu có **hơn 9.500 tiêu đề duy nhất** và nêu các trường hợp sử dụng như phân tích xu hướng, hệ thống gợi ý và phân tích cảm xúc.

Đây là bằng chứng rằng **mô tả của uploader tuyên bố dữ liệu có liên quan đến TMDB**; bản thân đoạn mô tả chưa đủ để xác minh độc lập nguồn gốc của từng trường dữ liệu.

### 2.2. Phần mô tả có công bố cách thu thập hay không?

Trong đoạn About Dataset đã kiểm tra, tác giả **không nêu rõ**:

* Dữ liệu được lấy bằng TMDB API, web scraping hay tải từ nguồn trung gian;
* Endpoint/API cụ thể, mã thu thập hoặc notebook dùng để tạo tập dữ liệu;
* Ngày hoặc khoảng thời gian thu thập;
* Các bước lọc, làm sạch, hợp nhất hoặc loại bỏ trùng lặp.

Theo kết quả người dùng quan sát trên trang Kaggle ngày 2026-10-12, mục Code hiển thị `0` và tiêu chí Public Notebook trong phần `Usability → Credibility` hiển thị dấu ✗. Đây là ghi nhận trạng thái hiển thị trên trang tại thời điểm kiểm tra, không phải bằng chứng rằng mã nguồn không tồn tại ở bất kỳ nơi nào khác.

Tài liệu chính thức của TMDB xác nhận TMDB API là một phương thức lập trình để truy xuất dữ liệu và hình ảnh phim/chương trình truyền hình \[2, 4]. Tuy nhiên, sự tồn tại của API không chứng minh uploader đã sử dụng API để tạo ra bộ dữ liệu Kaggle này.

**Kết luận:** Trong những mục đã kiểm tra (About Dataset và trạng thái Code/Public Notebook trên trang Kaggle), chưa tìm thấy công bố hoặc bằng chứng đủ để xác định phương thức thu thập dữ liệu ban đầu. Có thể ghi “phương thức thu thập chưa được công bố trong các tài liệu đã kiểm tra/chưa xác minh được”; không nên tự kết luận là API hoặc scraping.

### 2.3. Đối chiếu với tệp CSV

Theo xác nhận của người thực hiện, phần kiểm tra CSV đã hoàn tất và kết quả được xác nhận là đúng. Vì vậy, hồ sơ này không yêu cầu kiểm tra lại CSV. Phần cần kết luận ở đây là nguồn gốc, giấy phép và cách thu thập dữ liệu. Lưu ý rằng phần About Dataset mô tả cả phim và chương trình truyền hình, trong khi tên bộ dữ liệu nhấn mạnh “Popular Movies”; phạm vi dữ liệu được sử dụng trong dự án nên được mô tả theo CSV thực tế đã kiểm tra, không chỉ dựa vào phần giới thiệu.

## 3\. Điều kiện sử dụng và ghi công

Giấy phép được hiển thị cho bản phân phối trên Kaggle là **CC BY-NC-SA 4.0** (Attribution-NonCommercial-ShareAlike 4.0 International) \[6]. Theo giấy phép này, khi sử dụng/chia sẻ tài liệu trong phạm vi được cấp phép, cần ghi công phù hợp, dẫn liên kết giấy phép, nêu các thay đổi; không được sử dụng cho mục đích thương mại; và khi chia sẻ tài liệu chuyển thể thuộc phạm vi giấy phép thì phải áp dụng giấy phép tương thích theo điều kiện ShareAlike. Xem toàn văn tại [Creative Commons BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).

* Không xem việc tải được tệp từ Kaggle hoặc việc trường License hiển thị CC BY-NC-SA 4.0 là bằng chứng rằng uploader có đủ quyền để cấp phép cho mọi trường dữ liệu/hình ảnh của bên thứ ba trong tập dữ liệu. Giấy phép Kaggle được ghi nhận ở đây là giấy phép được hiển thị trên trang phân phối, không phải xác nhận độc lập về quyền sở hữu hay thẩm quyền cấp phép.
* Xác minh riêng giấy phép của bản phân phối Kaggle và điều khoản áp dụng cho nội dung TMDB. Điều khoản API của TMDB quy định việc ghi công và có các hạn chế sử dụng; trang điều khoản cũng nêu hạn chế đối với ứng dụng AI/ML \[5]. Nếu dự án dùng dữ liệu này để huấn luyện, đánh giá hoặc vận hành hệ thống AI/ML, cần đọc điều khoản hiện hành và xác nhận quyền sử dụng phù hợp trước khi triển khai.
* FAQ của TMDB yêu cầu ghi nhận TMDB là nguồn dữ liệu/hình ảnh, đồng thời nêu yêu cầu hiển thị thông báo ghi công trong ứng dụng sử dụng API \[2]. Nếu áp dụng TMDB API/nội dung TMDB, hãy đối chiếu thông báo và logo theo hướng dẫn chính thức, không tự suy diễn rằng chỉ cần trích dẫn trong báo cáo là đủ.
* Không khẳng định TMDB là tác giả hoặc chủ sở hữu của mọi trường trong tệp Kaggle nếu chưa có tài liệu xác nhận phạm vi dữ liệu và quyền sở hữu tương ứng.

## 4\. Mẫu ghi công tạm thời trong báo cáo

> Bộ dữ liệu “9500+ Popular Movies TMDB” được lấy từ trang Kaggle do tài khoản `tushargoel04` đăng tải. Trường License trên Kaggle được ghi nhận là **CC BY-NC-SA 4.0**. Phần About Dataset nêu TMDB (*The Movie Database*) là nguồn dữ liệu được khai báo, nhưng chưa xác minh độc lập việc trích xuất trực tiếp, phương thức thu thập, tác giả gốc và thẩm quyền cấp phép đối với toàn bộ dữ liệu nguồn. Nguồn: [Kaggle dataset page](https://www.kaggle.com/datasets/tushargoel04/9500plus-popular-movies-tmdb), truy cập ngày 2026-10-12. Giấy phép được hiển thị: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Tài liệu chính thức TMDB: [Developer FAQ](https://developer.themoviedb.org/docs/faq) và [API Terms of Use](https://www.themoviedb.org/api-terms-of-use?language=en-CA).

**Lưu ý:** Đây là bản ghi nhận nguồn gốc có bảo lưu đối với thông tin chưa xác minh, không phải kết luận pháp lý rằng bộ dữ liệu được phép tái phân phối hoặc sử dụng trong mọi loại dự án.

## 5\. Kết luận tổng hợp

Dựa trên các bằng chứng đã kiểm tra và thông tin hiển thị trên trang Kaggle, có thể kết luận như sau:

1. **Nguồn phân phối và uploader:** Bộ dữ liệu được đăng trên Kaggle tại [9500+ Popular Movies TMDB](https://www.kaggle.com/datasets/tushargoel04/9500plus-popular-movies-tmdb), dưới tài khoản `tushargoel04`. Chưa xác minh độc lập được tên pháp lý của người đăng hoặc liệu tài khoản này có phải tác giả ban đầu duy nhất hay không.
2. **Nguồn gốc được khai báo:** Phần About Dataset nêu TMDB là nguồn dữ liệu. Đây là tuyên bố của người đăng; chưa có bằng chứng đủ để xác nhận dữ liệu được trích xuất trực tiếp từ TMDB hoặc mọi trường dữ liệu đều do TMDB cung cấp.
3. **Giấy phép:** Trang Kaggle hiển thị CC BY-NC-SA 4.0. Khi sử dụng bản phân phối này, cần ghi công, dẫn liên kết giấy phép, nêu thay đổi nếu có, không sử dụng cho mục đích thương mại theo giấy phép và tuân thủ điều kiện ShareAlike khi chia sẻ bản chuyển thể thuộc phạm vi giấy phép \[6]. Việc Kaggle hiển thị giấy phép không tự nó xác minh rằng người đăng có quyền cấp phép đối với mọi dữ liệu của bên thứ ba.
4. **Phương thức thu thập:** Trong phần About Dataset mà người dùng cung cấp, không có quy trình thu thập cụ thể. Theo kết quả người dùng quan sát, mục Code hiển thị `0` và `Public Notebook` có dấu ✗. Do đó, phương thức thu thập chưa được công bố trong các mục đã kiểm tra hoặc chưa xác minh được. Không đủ bằng chứng để kết luận dữ liệu được lấy bằng API, web scraping hay nguồn trung gian.
5. **Tình trạng CSV:** Phần kiểm tra CSV đã được người thực hiện xác nhận là đúng; kết luận này không thay thế việc xác minh nguồn gốc và quyền sử dụng dữ liệu.

**Kết luận chung:** Hồ sơ đã ghi nhận được URL Kaggle, tài khoản uploader, nguồn TMDB được khai báo, giấy phép hiển thị và kết quả kiểm tra về notebook/mã công khai. Tuy nhiên, nguồn gốc trực tiếp của từng trường dữ liệu, danh tính/tư cách tác giả gốc, phương thức thu thập và thẩm quyền cấp phép đối với dữ liệu TMDB vẫn chưa được xác minh độc lập. Với thông tin hiện có, nên mô tả phương thức thu thập là “chưa xác minh được từ các tài liệu công khai đã kiểm tra”, thay vì khẳng định API hoặc scraping. Nếu dự án sẽ được công bố rộng rãi, dùng thương mại hoặc dùng dữ liệu cho AI/ML, hãy kiểm tra điều khoản TMDB hiện hành và xin xác nhận/quyền cần thiết trước khi triển khai \[2, 5].

## 6\. Tài liệu tham khảo

\[1] Kaggle. *9500+ Popular Movies TMDB*. https://www.kaggle.com/datasets/tushargoel04/9500plus-popular-movies-tmdb (truy cập 2026-10-12).

\[2] The Movie Database (TMDB). *FAQ — API access and attribution requirements*. https://developer.themoviedb.org/docs/faq (truy cập 2026-10-12).

\[3] The Movie Database (TMDB). *Official website*. https://www.themoviedb.org/ (truy cập 2026-10-12).

\[4] The Movie Database (TMDB). *Getting Started — API documentation*. https://developer.themoviedb.org/docs/getting-started (truy cập 2026-10-12).

\[5] The Movie Database (TMDB). *API Terms of Use*. https://www.themoviedb.org/api-terms-of-use?language=en-CA (điều khoản được truy cập/đối chiếu ngày 2026-10-12).

\[6] Creative Commons. *Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)*. https://creativecommons.org/licenses/by-nc-sa/4.0/ (truy cập 2026-10-12).



## Cleaning V2 và kiểm tra đầu ra

Chạy `python src/cleaning.py` từ thư mục gốc sau khi đặt CSV vào `data/raw/`. Pipeline giữ nguyên nhãn ngôn ngữ gốc, loại 61 dòng trùng hoàn toàn và gom các nhãn thể loại/hãng hợp lệ theo ID. Danh sách nhãn được bỏ trùng và sắp xếp tất định. Nhãn trống và `Unspecified` được loại sau khi cắt khoảng trắng. Pipeline cũng chuẩn hóa khoảng trắng và xuống dòng trước khi nhận diện `Not provided` và `No Tagline`.

Giá trị 0 ở ngân sách, doanh thu và thời lượng được biểu diễn là thiếu. Trong 212 phim có điểm và số phiếu cùng bằng 0, điểm được đặt thành thiếu. Hai phim có điểm 0 và số phiếu dương (ID 854661 và 1040861) giữ nguyên điểm và được ghi nhận trong cảnh báo.

`movies.csv` có 9.961 ID duy nhất, gồm 4.487 phim đủ ngân sách và doanh thu. `movies_long.csv` có 83.678 dòng và cùng tập ID. `cleaning_report.json` ghi số lượng, dữ liệu thiếu và kết quả xác thực. SHA-256 của `movies.csv` dùng để kiểm chứng Q5 và Q6 là `8cae1a889381a30b3218d753318b8e63c24a611ac666b3f18a2008b989e44d18`.
