# Thiết kế Q6 cho Notebook 03 — retrospective TMDB popularity classification

**Issue:** [#13](https://github.com/ahtuan171/what-makes-movies-popular/issues/13)  
**Nguồn:** `data/processed/movies.csv` (9.961 phim; mỗi `id` một dòng)  
**Trạng thái:** thiết kế gốc của câu hỏi Q6 (trước đây là Q2). PR #29 triển khai giao thức tích hợp trong Notebook 03 và `src/q6_ml.py`. PR #20 và #28 đã xem kết quả Holdout 2018–2023, vì vậy kết quả tích hợp trên cohort này cần được đọc cùng lịch sử đó.

## 1. Câu hỏi, người dùng và thời điểm thông tin

**Câu hỏi:** Các đặc trưng mô tả phim trong dữ liệu TMDB hiện có có giúp *phân loại hồi cứu* những phim có `popularity` thuộc nhóm cao của snapshot này tốt hơn baseline hay không?

Đối tượng hưởng lợi trong bối cảnh bài tập là nhóm phân tích dữ liệu phim: so sánh mức liên hệ giữa các metadata và nhãn popularity để hiểu bộ dữ liệu, **không** dùng để cấp vốn, quyết định phát hành hoặc dự báo doanh thu. Tác vụ được đánh giá *sau khi snapshot đã tồn tại*; không có mốc thu thập popularity hoặc phiên bản metadata trước ngày phát hành. Các biến trong CSV là bản ghi hiện thời, không chắc là bản có sẵn trước phát hành.

**Giới hạn bắt buộc:** Đây không phải dự báo popularity tương lai, cũng không phải đánh giá triển khai thực tế trước khi phim ra mắt. Dataset đã tuyển chọn phim phổ biến và không đại diện tất cả phim.

## 2. Target: cố định định nghĩa và không chạm test

- `high_popularity = 1` khi `popularity >= threshold`, còn lại bằng 0.
- `threshold` = phân vị 75% của **toàn bộ development set** (phim phát hành trước 2018), tính **một lần** trước khi so sánh mô hình. Từ snapshot hiện tại: **24,036**.
- **Cố định** ngưỡng này trên toàn bộ validation folds và final test. Không học lại P75 trong từng fold, không lấy P75 của test. Như vậy positive class có cùng nghĩa qua các fold.
- Development: **6.543** phim, **1.636** positive (**25,00%**). Holdout 2018–2023: **3.418** phim, **1.351** positive (**39,53%**).
- Ngưỡng P75 chỉ là quy ước gắn nhãn cho nghiên cứu này. Không xem là định nghĩa chung về "phim nổi tiếng". Thử P70/P80 là **sensitivity analysis riêng**, không chọn ngưỡng nhằm tối đa hoá điểm test.

**Lưu ý phương pháp:** Việc định nghĩa ngưỡng từ toàn bộ development set trước CV có tham khảo phân phối target của cả giai đoạn sau trong development. Đây là định nghĩa nhãn được chốt trước đánh giá mô hình, chứ không phải quy trình forecast thuần thời gian thực. Vì thế điểm CV cần hiểu **có điều kiện trên target đã định nghĩa**. Để mô phỏng forecast hoàn toàn theo thời gian, cần chốt threshold từ một giai đoạn calibration ban đầu (trước mọi validation fold) và tính lại nhãn/cỡ mẫu; không được đánh đồng hai protocol.

## 3. Temporal split và CV

- **Final holdout:** năm phát hành `>= 2018`; không dùng để học target cutoff, mã hoá danh mục, impute, chọn feature, hyperparameter, probability threshold.
- **Expanding-window validation** trên development; gợi ý ba fold không chồng lấn giai đoạn validation:
  1. Train `release_year <= 2011`; validation 2012–2013.
  2. Train `release_year <= 2013`; validation 2014–2015.
  3. Train `release_year <= 2015`; validation 2016–2017.
- Kiểm tra n và tỷ lệ lớp ở từng fold trước khi dùng; fold thiếu một lớp phải được điều chỉnh/chứng minh, không bỏ qua im lặng. Trong từng fold fit imputation, encoding, scaling, category grouping **chỉ trên train của fold**. Áp dụng transform tới validation.
- Vì `popularity` là một snapshot không rõ ngày, temporal split ở đây là kiểm tra tính ổn định giữa *cohort phát hành*, **không** chứng minh khả năng dự báo tương lai.
- Ghi bảng prevalence theo năm/thập niên và so sánh development/holdout; thêm baseline **chỉ dùng `release_year`** để xem age/recency giải thích được bao nhiêu. Random split (nếu thực hiện) chỉ là phân tích độ nhạy, không thay holdout thời gian.

## 4. Feature availability, missingness và leakage

Bảng định hướng (số missing thực tế theo development/holdout in trong Notebook 02, mục 2.8):

| Feature | Tình trạng tại thời điểm giả định trước phát hành | Cách xử lý đề xuất |
|---|---|---|
| `genres`, `original_language` | Có thể biết sớm nhưng snapshot hiện tại không xác thực ngày ghi nhận | Giữ làm metadata mô tả; multi-hot genres, one-hot language; fit encoder trên train fold |
| `release_year`, `release_month` | Ngày phát hành thực tế biết sau khi lịch được chốt; có thể khác lịch dự kiến | Dùng cho **retrospective**; chạy ablation `release_year` |
| `budget` | Thiếu đáng kể; có thể không công khai trước phát hành | Candidate có điều kiện; `0/NaN` coi là missing; imputation + missing indicator; ablation bỏ `budget` |
| `runtime` | Bản final không nhất thiết có trước phát hành | Candidate có điều kiện; imputation + missing indicator; báo giới hạn |
| `production_companies` | Metadata có thể thay đổi; cardinality rất cao | Chỉ bật ở thử nghiệm mở rộng; nhóm nhãn hiếm và vocabulary fit trên **train fold** |
| `title`, `overview`, `tagline` | Có thể cập nhật và cần NLP | Không dùng baseline |
| `revenue`, `vote_average`, `vote_count` | Sau phát hành; leakage đối với use case dự báo sớm | **Không dùng** |
| `popularity`, `id` | Target và mã định danh | **Không dùng** |

Không xóa toàn bộ phim thiếu budget; tránh coi missingness là bằng chứng nhân quả. Để đánh giá shortcut, so sánh feature set có và không có `budget`, chỉ có `release_year`, và bộ metadata tối giản.

## 5. Giao thức Notebook 03

1. **Baseline:** `DummyClassifier(strategy="prior")` cùng folds; thêm baseline `release_year`-only.
2. **Hai model chính:** `LogisticRegression` và `RandomForestClassifier` (hoặc model khác có lý do rõ). Mọi preprocessing nằm trong `ColumnTransformer`/`Pipeline`; `handle_unknown="ignore"` / nhóm rare category fit train.
3. Chọn model/hyperparameter bằng temporal CV **chỉ development**; cùng nhãn và folds. Không chọn theo final holdout.
4. **Metrics:** Average Precision (AP, thường gọi PR-AUC trong báo cáo), ROC-AUC, F1, confusion matrix, positive prevalence và n mỗi lớp. Baseline prior có AP gắn với prevalence; không chỉ dựa vào accuracy. Probability threshold để dự đoán nhãn cứng được chọn từ out-of-fold/validation, không từ test.
5. Nếu xác suất được sử dụng ra quyết định, thêm Brier score/calibration. Sau khi chốt cấu hình, refit trên development và **đánh giá holdout đúng một lần**.
6. **Error analysis:** theo năm/thập niên phát hành, ngôn ngữ, nhóm thể loại, và tình trạng thiếu budget. Feature/permutation importance chỉ để mô tả tín hiệu dự đoán, không suy luận nhân quả.
7. **Robustness:** ablation budget/production companies/release year; P70/P80 là bài toán nhãn thay thế, báo riêng và không chọn theo holdout.

## 6. Tiêu chí kiểm tra bàn giao

- [ ] Notebook 02 chạy Restart & Run All trên `movies.csv` sinh bằng `python src/cleaning.py`; đối chiếu số mẫu, nhãn, bảng năm và missingness.
- [x] Q2 xác định rõ *retrospective classification*, cutoff development cố định, protocol temporal CV, tránh target/data leakage và kế hoạch evaluation.
- [ ] Nhóm phê duyệt thiết kế Q2.
- [ ] Notebook 03 triển khai, chạy model và đánh giá đầy đủ; không suy diễn từ Notebook 02 rằng Q2 đã hoàn thành.

**Quan trọng:** chênh lệch prevalence giữa development (25,00%) và holdout (39,53%) phản ánh thay đổi phân bố trong snapshot; nguồn gốc có thể là tuổi phim, lựa chọn mẫu hoặc cập nhật metadata, hiện chưa phân biệt được nguyên nhân.
