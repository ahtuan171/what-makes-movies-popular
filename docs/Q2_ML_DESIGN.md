# Thiết kế Q2 cho Notebook 03

**Issue:** [#13](https://github.com/ahtuan171/what-makes-movies-popular/issues/13)
**Nguồn dữ liệu:** `data/processed/movies.csv` (9.961 phim, một dòng mỗi `id`)
**Trạng thái:** phương án để nhóm review; chưa huấn luyện mô hình.

## Bài toán và nhãn

Phân loại phim có `popularity` cao trong snapshot TMDB hiện có. Nhãn bằng 1 khi `popularity` đạt ít nhất phân vị 75% của **train**; ngưỡng được giữ cố định khi đánh giá test. Với cách chia bên dưới, ngưỡng là **24,036**; train có **1.636/6.543 phim (25,00%)** và test có **1.351/3.418 phim (39,53%)** thuộc lớp cao. Ngưỡng mang tính tương đối với tập phim này, không phải chuẩn phổ biến của toàn bộ phim.

Không có ngày TMDB đo `popularity`. Vì vậy kết quả chỉ mô tả khả năng nhận diện nhãn của một snapshot từ các thuộc tính ứng viên; chưa thể khẳng định dự báo popularity thực tế trước phát hành.

## Đặc trưng và rò rỉ thông tin

| Đặc trưng ứng viên | Quyết định và điều kiện |
|:--|:--|
| `genres`, `original_language` | Dùng nếu đã biết ở thời điểm dự báo; giải mã thể loại đa nhãn và fit bộ mã hóa trên train. |
| `budget`, `runtime`, `production_companies` | Chỉ dùng sau khi xác minh dữ liệu có sẵn trước hoặc quanh phát hành; xử lý missing trong pipeline. |
| Năm/tháng từ `release_date` | Có thể dùng mốc phát hành dự kiến; ngày thực tế có thể thay đổi. |
| `revenue`, `vote_average`, `vote_count` | Loại vì thường hình thành sau phát hành. |
| `popularity`, `id` | Loại khỏi feature: lần lượt là target và mã định danh. |
| `title`, `overview`, `tagline` | Chưa dùng cho baseline; cần kiểm tra thời điểm công bố và phương pháp xử lý văn bản. |

## Chia dữ liệu và đánh giá

- **Train:** phim phát hành trước 2018 (6.543); **test:** phim từ 2018 đến 2023 (3.418). Trong train, dùng validation theo thứ tự thời gian. Ở mỗi fold, học ngưỡng nhãn và mọi bước preprocessing từ phần train của fold. Test chỉ dùng một lần sau khi chốt thiết kế.
- **Baseline:** `DummyClassifier(strategy="prior")`; xác suất dự báo bằng tỷ lệ lớp trong train. So sánh mô hình ứng viên trên cùng split.
- **Metrics:** PR-AUC ưu tiên cho lớp cao; báo thêm ROC-AUC, F1, confusion matrix, prevalence và cỡ mẫu mỗi lớp. Chọn ngưỡng dự báo trên validation, không dùng test.
- **Kiểm tra độ vững:** thử ngưỡng nhãn khác được chọn trong train, kiểm tra tác động của missing và so sánh kết quả khi bỏ các feature chưa chắc có sẵn trước phát hành.

**Giới hạn chính:** train/test chia theo năm phát hành nhưng target được đo ở một thời điểm không rõ. Mẫu chỉ gồm phim được đưa vào bộ dữ liệu TMDB này; tỷ lệ lớp cao ở test (39,53%) khác train (25,00%). Các chỉ số test không chứng minh khả năng dự báo trước phát hành trong thực tế.

Chi tiết kiểm tra target và bảng chia mẫu nằm trong `notebooks/02_analysis_Q2_Q4.ipynb`, mục 2.
