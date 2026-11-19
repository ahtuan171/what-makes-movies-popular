
## Q5 — Ngôn ngữ gốc và điểm đánh giá của khán giả

### Câu hỏi nghiên cứu

> Chênh lệch điểm đánh giá giữa các nhóm ngôn ngữ gốc có còn đáng kể khi
> chỉ xét phim đủ lượt bình chọn và so sánh trong cùng giai đoạn phát hành
> hay không?

### Động cơ

Điểm trung bình có thể thiếu ổn định ở phim có quá ít lượt bình chọn. Các
nhóm ngôn ngữ cũng có thể tập trung ở những giai đoạn phát hành khác nhau.
Phân tích này giúp đánh giá sự khác biệt điểm số trong mẫu công bằng hơn,
thay vì chỉ so sánh trung bình thô giữa các ngôn ngữ.

### Biến sử dụng

- `id`: nhận diện phim và bảo đảm mỗi phim chỉ được tính một lần.
- `original_language`: nhóm ngôn ngữ gốc.
- `vote_average`: điểm đánh giá cần so sánh.
- `vote_count`: số lượt bình chọn và điều kiện lọc độ tin cậy.
- `release_date`: tạo năm và thập niên phát hành.

### Tập mẫu và quy tắc lọc đã thực hiện

- Bắt đầu từ `data/processed/movies.csv`, một dòng cho mỗi phim.
- Mẫu chính yêu cầu `vote_count >= 20`.
- Kiểm tra riêng phim có `vote_average = 0` nhưng vẫn có lượt bình chọn.
- Chỉ so sánh các ngôn ngữ có ít nhất 50 phim trong mẫu chính.
- Không tự động gộp các nhãn như `cn` và `Chinese` khi chưa xác minh ý nghĩa.
- Báo số phim trước và sau từng bước lọc.

### Phương pháp đã thực hiện

- Thống kê cỡ mẫu, trung bình, trung vị và IQR của `vote_average` theo ngôn
  ngữ; đồng thời mô tả phân bố `vote_count`.
- Dùng Kruskal–Wallis để kiểm tra khác biệt phân phối giữa nhiều nhóm khi
  các điều kiện phù hợp.
- Báo độ lớn chênh lệch và khoảng tin cậy bootstrap 95%, không chỉ dựa vào
  p-value.
- So sánh trong từng thập niên có đủ quan sát để kiểm tra ảnh hưởng của
  giai đoạn phát hành.
- Với mỗi cặp ngôn ngữ–thập niên đủ ít nhất 20 phim ở cả nhóm đang xét và
  English, tính chênh lệch trung vị và bootstrap CI 95%.
- Trình bày 9 CI gộp so với English ở mức khám phá vì chưa điều chỉnh cho
  multiple comparisons.

### Biểu đồ đã thực hiện

1. Boxplot hoặc violin plot `vote_average` theo ngôn ngữ, kèm cỡ mẫu.
2. Heatmap hoặc point plot trung vị `vote_average` theo ngôn ngữ và thập
   niên.
3. Forest plot chênh lệch trung vị so với English kèm CI 95%.

### Kiểm tra độ vững và giới hạn

- Lặp lại phân tích với `vote_count > 0`, `vote_count >= 20` và
  `vote_count >= 100`.
- Kiểm tra xu hướng có thay đổi giữa các thập niên hoặc khi bỏ nhóm hiếm.
- Kết quả chỉ mô tả liên hệ trong mẫu phim TMDB hiện có. Không kết luận
  ngôn ngữ làm cho phim được đánh giá cao hoặc thấp hơn.
- Khác biệt còn có thể liên quan đến thể loại, thị trường phát hành, nhóm
  khán giả và các yếu tố chưa được quan sát.
- `Chinese` và `cn` được giữ riêng vì dataset không đủ thông tin để xác
  nhận đây là hai ngôn ngữ hay hai cách mã hóa không nhất quán.

### Kết quả chính sau phân tích

- Mẫu chính còn 8.615 phim thuộc 10 nhãn ngôn ngữ. Kruskal–Wallis có
  p-value rất nhỏ nhưng epsilon² = 0,0476, cho thấy hiệu ứng tổng thể khiêm
  tốn; kiểm định không xác định mọi cặp ngôn ngữ khác nhau.
- Có 23 phép so sánh với English đủ cỡ mẫu trong 6 thập niên. Japanese có
  chênh lệch dương trong 5/5 thập niên đủ mẫu; Korean trong 3/3, nhưng các
  CI chưa điều chỉnh multiple comparisons nên chỉ mang tính khám phá.
- Kết quả nhạy với ngưỡng phiếu: Korean đổi từ -0,10 điểm ở mẫu
  `vote_count > 0` thành +0,70 ở mẫu `>= 20`. Ngưỡng `>= 20` chỉ giữ
  45,33% phim Korean so với 97,08% phim English, nên đây là thay đổi thành
  phần mẫu chứ không phải bằng chứng về nguyên nhân.

## Q6 — Số lượng thể loại và mức độ phổ biến

### Câu hỏi nghiên cứu

> Số lượng thể loại được gắn cho một phim có liên hệ với `popularity` trên
> TMDB hay không, và mối liên hệ này thay đổi thế nào giữa các giai đoạn
> phát hành?

### Động cơ

Phim được gắn nhiều thể loại có thể tiếp cận nhiều nhóm khán giả hơn, nhưng
số nhãn cũng có thể chỉ phản ánh mức độ đầy đủ của metadata. Phân tích giúp
mô tả mối liên hệ giữa độ đa dạng thể loại và mức độ được chú ý trong mẫu,
đồng thời kiểm tra xem mối liên hệ có ổn định qua thời gian hay không.

### Biến sử dụng

- `id`: nhận diện phim và tránh nhân đôi quan sát.
- `genres`: danh sách thể loại dùng để tạo `genre_count`.
- `popularity`: mức độ phổ biến được TMDB ghi nhận.
- `release_date`: tạo năm và thập niên phát hành.

### Tập mẫu và quy tắc lọc đã thực hiện

- Bắt đầu từ `data/processed/movies.csv`, một dòng cho mỗi phim.
- Giải mã `genres` từ chuỗi JSON và loại placeholder `Unspecified` khỏi
  danh sách thể loại hợp lệ.
- Tạo `genre_count`; báo riêng số phim không có thể loại hợp lệ.
- Kiểm tra `popularity` bị thiếu hoặc âm trước khi dùng `log1p` để vẽ.
- So sánh chính các nhóm 1, 2 và từ 3 thể loại trở lên; kiểm tra độ nhạy
  bằng cách tách thành 1/2/3/≥4.
- Báo số phim trước và sau từng bước lọc.

### Phương pháp đã thực hiện

- Thống kê cỡ mẫu, trung vị và IQR của `popularity` theo `genre_count`.
- Tính tương quan Spearman giữa số thể loại và `popularity`.
- Tính khoảng tin cậy bootstrap 95% cho trung vị hoặc chênh lệch trung vị.
- Phân tích theo từng thập niên có đủ quan sát; phân tích toàn mẫu đóng vai
  trò mô tả tổng quan.

### Biểu đồ đã thực hiện

1. Boxplot `log1p(popularity)` theo nhóm số lượng thể loại, kèm cỡ mẫu.
2. Point hoặc line plot trung vị `popularity` theo số thể loại và thập niên.
3. Bar chart số phim theo `genre_count` để thể hiện chênh lệch cỡ mẫu.

### Kiểm tra độ vững và giới hạn

- So sánh cách nhóm `1/2/>=3` với `1/2/3/>=4` nếu cỡ mẫu cho phép.
- So sánh kết quả trên dữ liệu gốc với kết quả winsorize để đánh giá ảnh
  hưởng của các giá trị cực trị; không mặc định xóa các phim này.
- Loại 1% phim có popularity cao nhất và bootstrap CI 95% cho Spearman để
  có robustness check thực sự thay đổi mẫu.
- `popularity` là ảnh chụp tại một thời điểm chưa xác định và tập dữ liệu
  đã được chọn từ các phim phổ biến, nên không đại diện cho toàn bộ phim.
- `genre_count` có thể phản ánh cách gắn nhãn hoặc độ đầy đủ metadata. Không
  kết luận rằng gắn thêm thể loại sẽ làm phim nổi tiếng hơn.

### Kết quả chính sau phân tích

- Mẫu Q6 còn 9.899 phim. Liên hệ tổng thể là dương nhưng rất yếu:
  Spearman rho = 0,0974 và epsilon² = 0,0110.
- Trung vị popularity của nhóm 1 và 2 thể loại gần như bằng nhau (16,782
  và 16,790); nhóm 3 là 18,491 còn nhóm ≥4 giảm nhẹ còn 18,296. Kết quả
  không cho thấy popularity tăng đều theo số thể loại.
- Theo thập niên đủ mẫu, rho thay đổi từ -0,0969 ở 1970s (p = 0,0945) đến
  0,2000 ở 2020s. Không xem giá trị âm ở 1970s là bằng chứng xác nhận liên
  hệ âm.
- Loại 99 phim trên P99 làm rho đổi từ 0,0974 xuống 0,0961; kết luận về
  liên hệ rất yếu không thay đổi.

## Phân biệt với Q1–Q4

- Q1 phân tích ngân sách, doanh thu và ROI gần đúng.
- Q2 thiết kế bài toán ML phân loại mức độ phổ biến.
- Q3 phân tích mức độ thiếu dữ liệu tài chính.
- Q4 phân tích mối liên hệ giữa thời lượng và điểm đánh giá.

Q5 tập trung vào ngôn ngữ và độ tin cậy của điểm đánh giá. Q6 tập trung vào
số nhãn thể loại và `popularity`. Vì vậy hai câu hỏi không trùng phạm vi với
Q1–Q4 hoặc với nhau.

## Trạng thái phê duyệt

- [ ] Nhóm chấp thuận Q5.
- [ ] Nhóm chấp thuận Q6.
- [x] Phân tích Q5 và Q6 đã được triển khai trong notebook.
- [x] Các điều chỉnh sau code review đã được ghi lại.
- [x] Notebook đã được chạy lại trên `movies.csv` và kiểm tra không có cell
  lỗi.

Q5 và Q6 đã được triển khai; trạng thái chấp thuận của nhóm vẫn để mở cho
đến khi các thành viên review kết quả và giới hạn. Notebook là nguồn chính
cho code, output và số liệu chi tiết; tài liệu này ghi lại phương án thực tế
đã dùng và các kết luận đã hiệu chỉnh sau review.
