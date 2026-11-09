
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

### Tập mẫu và quy tắc lọc

- Bắt đầu từ `data/processed/movies.csv`, một dòng cho mỗi phim.
- Loại phim không có lượt bình chọn (`vote_count = 0`).
- Kiểm tra riêng phim có `vote_average = 0` nhưng vẫn có lượt bình chọn.
- Chỉ so sánh các ngôn ngữ có đủ quan sát; ngưỡng dự kiến là `n >= 50`
  và sẽ được chốt sau khi xem phân bố thực tế.
- Không tự động gộp các nhãn như `cn` và `Chinese` khi chưa xác minh ý nghĩa.
- Báo số phim trước và sau từng bước lọc.

### Phương pháp phân tích

- Thống kê cỡ mẫu, trung bình, trung vị và IQR của `vote_average` theo ngôn
  ngữ; đồng thời mô tả phân bố `vote_count`.
- Dùng Kruskal–Wallis để kiểm tra khác biệt phân phối giữa nhiều nhóm khi
  các điều kiện phù hợp.
- Báo độ lớn chênh lệch và khoảng tin cậy bootstrap 95%, không chỉ dựa vào
  p-value.
- So sánh trong từng thập niên có đủ quan sát để kiểm tra ảnh hưởng của
  giai đoạn phát hành.

### Biểu đồ dự kiến

1. Boxplot hoặc violin plot `vote_average` theo ngôn ngữ, kèm cỡ mẫu.
2. Heatmap hoặc point plot trung vị `vote_average` theo ngôn ngữ và thập
   niên.
3. Nếu dữ liệu phù hợp, point/forest plot chênh lệch trung vị kèm CI 95%.

### Kiểm tra độ vững và giới hạn

- Lặp lại phân tích với `vote_count > 0`, `vote_count >= 20` và
  `vote_count >= 100`.
- Kiểm tra xu hướng có thay đổi giữa các thập niên hoặc khi bỏ nhóm hiếm.
- Kết quả chỉ mô tả liên hệ trong mẫu phim TMDB hiện có. Không kết luận
  ngôn ngữ làm cho phim được đánh giá cao hoặc thấp hơn.
- Khác biệt còn có thể liên quan đến thể loại, thị trường phát hành, nhóm
  khán giả và các yếu tố chưa được quan sát.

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

### Tập mẫu và quy tắc lọc

- Bắt đầu từ `data/processed/movies.csv`, một dòng cho mỗi phim.
- Giải mã `genres` từ chuỗi JSON và loại placeholder `Unspecified` khỏi
  danh sách thể loại hợp lệ.
- Tạo `genre_count`; báo riêng số phim không có thể loại hợp lệ.
- Kiểm tra `popularity` bị thiếu hoặc âm trước khi dùng `log1p` để vẽ.
- Dự kiến so sánh các nhóm 1, 2 và từ 3 thể loại trở lên; cách nhóm cuối
  cùng sẽ được chốt sau khi xem phân bố và cỡ mẫu.
- Báo số phim trước và sau từng bước lọc.

### Phương pháp phân tích

- Thống kê cỡ mẫu, trung vị và IQR của `popularity` theo `genre_count`.
- Tính tương quan Spearman giữa số thể loại và `popularity`.
- Tính khoảng tin cậy bootstrap 95% cho trung vị hoặc chênh lệch trung vị.
- Phân tích theo từng thập niên có đủ quan sát; phân tích toàn mẫu đóng vai
  trò mô tả tổng quan.

### Biểu đồ dự kiến

1. Boxplot `log1p(popularity)` theo nhóm số lượng thể loại, kèm cỡ mẫu.
2. Point hoặc line plot trung vị `popularity` theo số thể loại và thập niên.
3. Nếu cần, bar chart số phim theo `genre_count` để thể hiện chênh lệch cỡ
   mẫu.

### Kiểm tra độ vững và giới hạn

- So sánh cách nhóm `1/2/>=3` với `1/2/3/>=4` nếu cỡ mẫu cho phép.
- So sánh kết quả trên dữ liệu gốc với kết quả winsorize để đánh giá ảnh
  hưởng của các giá trị cực trị; không mặc định xóa các phim này.
- `popularity` là ảnh chụp tại một thời điểm chưa xác định và tập dữ liệu
  đã được chọn từ các phim phổ biến, nên không đại diện cho toàn bộ phim.
- `genre_count` có thể phản ánh cách gắn nhãn hoặc độ đầy đủ metadata. Không
  kết luận rằng gắn thêm thể loại sẽ làm phim nổi tiếng hơn.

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
- [ ] Các điều chỉnh sau thảo luận đã được ghi lại.

Chỉ bắt đầu phân tích sâu và viết kết luận sau khi nhóm chấp thuận hai câu
hỏi. Mọi kết quả sẽ được lấy từ notebook chạy lại trên `movies.csv`; tài
liệu này chưa đưa ra kết quả thực nghiệm.
