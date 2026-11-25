# Báo cáo Đảm bảo Chất lượng Tiền xử lý Dữ liệu V2 (Cleaning V2 QA Report)

**Ngày thực hiện:** 2026-11-25  
**Nhánh công việc:** `fix/cleaning-consistency`  
**Mục đích:** Cải thiện tính nhất quán của pipeline làm sạch dữ liệu trong `src/cleaning.py` dựa trên các quyết định tiền xử lý từ `notebooks/01_collection_exploration.ipynb`, đồng thời bảo đảm kiểm định hồi quy (regression validation) không phá vỡ kết quả phân tích downstream của Q1–Q6.

---

## 1. Các vấn đề được nhận diện trong pipeline ban đầu (V1)

1. **Chưa chuẩn hóa phim chưa có lượt đánh giá (`unrated movies`):**
   - Trong dữ liệu TMDB, khi một phim có `vote_average == 0` và `vote_count == 0`, điểm 0 mang tính chất kỹ thuật (chưa có người đánh giá), không phản ánh chất lượng phim.
   - Notebook 01 đã xác định quy tắc chuyển `vote_average` về `NaN` khi `vote_count == 0`, nhưng `src/cleaning.py` phiên bản V1 vẫn giữ nguyên giá trị 0.0, khiến điểm đánh giá bị méo mó khi tính toán trung bình hoặc phân loại.
   - Có 2 trường hợp ngoại lệ đặc biệt có `vote_average == 0` nhưng `vote_count > 0` (ID: `854661` và `1040861`) cần được bảo toàn điểm 0 và cảnh báo.
2. **Xử lý nhãn placeholder trong các cột đa giá trị (`genres`, `production_companies`):**
   - Nhãn `'Unspecified'` (không phân biệt hoa thường) và chuỗi rỗng/chỉ chứa khoảng trắng xuất hiện trong dữ liệu thô (65 dòng ở genres và 938 dòng ở production_companies, tương ứng 62 và 558 phim).
   - V1 đưa trực tiếp `['Unspecified']` vào danh sách thể loại và hãng sản xuất dưới dạng chuỗi JSON `["Unspecified"]`, buộc các notebook downstream (Q2, Q4, Q6) phải tự lọc chắp vá.
   - Cần chuẩn hóa các nhãn này thành danh sách rỗng `[]` khi phim không còn nhãn hợp lệ nào khác, loại bỏ trùng lặp nhãn và sắp xếp theo thứ tự tất định.
3. **Chuẩn hóa khoảng trắng và dòng mới trước khi đối soát placeholder văn bản:**
   - Trong `overview` và `tagline`, các khoảng trắng thừa đầu/cuối hoặc ký tự ngắt dòng `\r\n` khiến việc đối soát chuỗi cố định `Not provided` và `No Tagline` có nguy cơ bỏ sót nếu văn bản bị bao bởi khoảng trắng hoặc định dạng lạ.
4. **Thiếu cơ chế xác thực dữ liệu (Data Validation) tự động:**
   - Pipeline cũ chỉ kiểm tra thiếu cột và ID trùng lặp, không xác thực miền giá trị số (ngân sách, doanh thu, thời lượng > 0; điểm đánh giá 0–10; popularity, vote count >= 0; tính hợp lệ của ngày phát hành; tính toàn vẹn của danh sách nhãn JSON).

---

## 2. Các cải tiến đã triển khai

1. **Chuẩn hóa đánh giá phim chưa có bình chọn:**
   - Áp dụng: `vote_average = NA` khi và chỉ khi `vote_average == 0` và `vote_count == 0`.
   - Giữ nguyên `vote_count = 0`.
   - Giữ nguyên `vote_average == 0` khi `vote_count > 0`, đồng thời ghi nhận cảnh báo danh sách ID khả nghi qua logger.
2. **Chuẩn hóa nhãn đa giá trị:**
   - Cắt tỉa khoảng trắng đầu/cuối của từng nhãn.
   - Chuyển đổi nhãn rỗng và nhãn case-insensitive `'unspecified'` thành missing value (`NA`) trước khi gom nhóm cấp phim.
   - Loại bỏ trùng lặp nhãn trong cùng một bộ phim, sắp xếp theo thứ tự từ điển (`sorted(unique())`) đảm bảo tính tất định.
   - Phim chỉ có placeholder sẽ có danh sách rỗng `[]` (62 phim thể loại, 558 phim hãng sản xuất).
   - Bảo toàn số dòng của bảng `movies_long.csv` (83.678 dòng) sau khi loại bỏ 61 dòng trùng lặp tuyệt đối.
3. **Chuẩn hóa văn bản (`overview`, `tagline`):**
   - Chuẩn hóa ký tự ngắt dòng `[\r\n]+` thành khoảng trắng đơn và `strip()` trước khi kiểm tra placeholder `'not provided'` và `'no tagline'`.
   - Chuỗi rỗng hoặc placeholder được đưa về `pd.NA`.
4. **Bảo toàn nhãn ngôn ngữ (`original_language`):**
   - Giữ nguyên 50 giá trị ngôn ngữ thô, không tự ý gộp `cn` vào `Chinese`, không chuẩn hóa `sh` hay gộp nhóm ngôn ngữ hiếm vào `Other`.
5. **Hàm xác thực toàn diện `validate_cleaning`:**
   - Xác thực đầy đủ 14 cột bắt buộc.
   - Kiểm tra `id` không thiếu, duy nhất, đủ đúng 9.961 phim.
   - Kiểm tra cùng tập `id` giữa `movies.csv` và `movies_long.csv`.
   - Kiểm tra `budget`, `revenue`, `runtime` khi có giá trị phải strictly positive (> 0).
   - Kiểm tra `vote_average` nằm trong [0, 10].
   - Kiểm tra `vote_count >= 0` và `popularity >= 0`.
   - Kiểm tra tính hợp lệ của trường `release_date`.
   - Kiểm tra các phần tử trong `genres` và `production_companies` là danh sách chuỗi hợp lệ, không chứa chuỗi rỗng, không trùng lặp và không chứa nhãn `Unspecified`.
6. **Mở rộng `cleaning_report.json`:**
   - Giữ nguyên các khóa cũ (`input_rows`, `exact_duplicates_removed`, `long_rows`, `movies`, `missing_by_column_movies`) để tương thích ngược.
   - Bổ sung: `unrated_movies_normalized` (212), `suspicious_zero_rating_movies` (2), `empty_genre_lists` (62), `empty_production_company_lists` (558), `normalized_multilabel_placeholders` (1.003 gồm 65 genres và 938 companies), `complete_financial_cases` (4.487), `validation_results` (toàn bộ kiểm tra đạt `true`).

---

## 3. Bảng đối chiếu chất lượng dữ liệu Trước / Sau (V1 vs V2)

| Chỉ số / Đặc trưng | Phiên bản V1 (Gốc) | Phiên bản V2 (Mới) | Thay đổi & Ý nghĩa |
|---|---:|---:|---|
| **Số dòng dữ liệu thô (raw rows)** | 83.739 | 83.739 | Giữ nguyên dữ liệu thô |
| **Số dòng trùng lặp tuyệt đối đã bỏ** | 61 | 61 | Bảo toàn quy tắc deduplication |
| **Số dòng bảng `movies_long.csv`** | 83.678 | 83.678 | Giữ nguyên số dòng bảng long |
| **Số phim duy nhất (`movies.csv`)** | 9.961 | 9.961 | Bảo toàn 100% ID phim |
| **Số cột dữ liệu** | 14 | 14 | Bảo toàn cấu trúc schema |
| **Missing `budget`** | 4.828 | 4.828 | Giữ nguyên (chuyển 0 thành NA) |
| **Missing `revenue`** | 4.537 | 4.537 | Giữ nguyên (chuyển 0 thành NA) |
| **Missing `runtime`** | 147 | 147 | Giữ nguyên (chuyển 0 thành NA) |
| **Complete financial cases (`budget` & `revenue` > 0)** | 4.487 | 4.487 | Giữ nguyên cỡ mẫu tài chính |
| **Missing `vote_average`** | 0 | **212** | Đã chuẩn hóa đúng quy tắc unrated |
| **Số phim `vote_average == 0` có `vote_count > 0`** | 2 | 2 | Bảo toàn điểm 0 thật (ID: 854661, 1040861) |
| **Missing `overview`** | 72 | 72 | Giữ nguyên (72 phim có `Not provided`) |
| **Missing `tagline`** | 2.721 | 2.721 | Giữ nguyên (2.721 phim có `No Tagline`) |
| **Phim chứa nhãn genre `Unspecified`** | 62 | **0** | Đã loại bỏ hoàn toàn khỏi danh sách nhãn |
| **Phim có danh sách `genres` rỗng `[]`** | 0 | **62** | Biểu thị chuẩn xác phim thiếu thể loại |
| **Phim chứa nhãn company `Unspecified`** | 558 | **0** | Đã loại bỏ hoàn toàn khỏi danh sách nhãn |
| **Phim có danh sách `production_companies` rỗng `[]`** | 0 | **558** | Biểu thị chuẩn xác phim thiếu hãng sản xuất |
| **Các cột không đổi giá trị (`budget`, `revenue`, `runtime`, `popularity`, `vote_count`, `release_date`, `original_language`, `title`)** | — | **100% khớp** | Đã kiểm định khớp tuyệt đối theo từng Movie ID |

---

## 4. Kết quả kiểm thử tự động và kiểm định hồi quy

### 4.1. Bộ unit test tự động (`tests/test_cleaning.py`)
Đã triển khai 13 bài unit test độc lập với dữ liệu tổng hợp (synthetic DataFrames) sử dụng `unittest`:
- `test_01_exact_duplicate_removal`: PASS.
- `test_02_multiple_rows_belonging_to_one_movie`: PASS.
- `test_03_preservation_of_valid_multilabel_metadata`: PASS.
- `test_04_zero_financial_values_converted_to_missing`: PASS.
- `test_05_unrated_movie_normalization`: PASS.
- `test_06_zero_rating_with_positive_vote_count_preserved`: PASS.
- `test_07_placeholder_only_genre_company_lists`: PASS.
- `test_08_mixed_valid_and_placeholder_labels`: PASS.
- `test_09_conflicting_scalar_attributes_within_an_id`: PASS.
- `test_10_missing_id_and_missing_required_columns`: PASS.
- `test_11_invalid_numeric_ranges_and_validation`: PASS.
- `test_12_deterministic_aggregation_and_json_serialization`: PASS.
- `test_13_text_placeholder_normalization`: PASS.

Kết quả thực thi: **13/13 test PASS** trong 0.123 giây.

### 4.2. Kiểm định hồi quy trên toàn bộ dữ liệu (Full-dataset Regression Test)
- Đã sao lưu bản xuất V1 gốc sang `/tmp/movies_v1` và tạo bản xuất V2 tại `/tmp/movies_v2`.
- Kiểm tra ghép nối từng dòng theo `id`:
  - 100% ID khớp thứ tự và giá trị.
  - Các cột vô hướng: `budget`, `revenue`, `runtime`, `popularity`, `vote_count`, `release_date`, `original_language`, `title` hoàn toàn đồng nhất giữa V1 và V2 (cả vị trí NA lẫn giá trị).
  - Khác biệt duy nhất ở `vote_average`: chính xác 212 phim có `vote_average == 0` và `vote_count == 0` chuyển sang `NaN`.
  - Khác biệt ở `genres` và `production_companies`: loại bỏ hoàn toàn chuỗi `Unspecified`, không làm thay đổi các nhãn hợp lệ khác.

---

## 5. Đánh giá tương thích Downstream (Q1 – Q6 & PR #20)

### Q1 — Ngân sách và Doanh thu (`notebooks/02_analysis_q3_q1.ipynb`)
- **Tình trạng:** **Hoàn toàn tương thích và không đổi.**
- **Căn cứ thực nghiệm:**
  - Cỡ mẫu complete cases: **4.487 phim** (không đổi).
  - Tương quan Pearson thang log10: **0,6407** (khớp xấp xỉ ~0,641).
  - Tương quan Spearman: **0,6748** (khớp xấp xỉ ~0,675).
  - Trong tập 4.487 phim này, không có phim nào mang nhãn genre `Unspecified` nên phân rã thể loại (`df.explode('genres_list')`) giữ nguyên đúng 12.361 cặp phim–thể loại.

### Q2 — Phân loại hồi cứu Popularity (`notebooks/02_analysis_Q2_Q4.ipynb` & PR #20)
- **Tình trạng:** **Hoàn toàn tương thích.**
- **Căn cứ thực nghiệm:**
  - Tập development (phát hành trước 2018): **6.543 phim** (không đổi).
  - Tập holdout (2018–2023): **3.418 phim** (không đổi).
  - Ngưỡng phân vị P75 development: **24,036** (không đổi).
  - Trong PR #20 (`notebooks/03_ml_question.ipynb`), hàm `parse_genres` đã chủ động kiểm tra `MISSING_GENRES` (chứa `"unspecified"`). Với V2, `genres` đã chuẩn hóa thành `[]`, `CountVectorizer` vẫn mã hóa thành công và an toàn tuyệt đối.

### Q3 — Thiếu dữ liệu tài chính (`notebooks/02_analysis_q3_q1.ipynb`)
- **Tình trạng:** **Hoàn toàn tương thích và không đổi.**
- **Căn cứ thực nghiệm:**
  - Cỡ mẫu đủ: **4.487 phim**; cỡ mẫu thiếu: **5.474 phim** (tổng 9.961 phim).
  - Các thống kê kiểm định Mann–Whitney và cơ cấu ngôn ngữ không thay đổi vì không dùng `vote_average`.

### Q4 — Thời lượng và Điểm đánh giá (`notebooks/02_analysis_Q2_Q4.ipynb`)
- **Tình trạng:** **Hoàn toàn tương thích.**
- **Căn cứ thực nghiệm:**
  - Mẫu phân tích Q4 yêu cầu phim có đủ `runtime > 0` và `vote_average` hợp lệ.
  - Cỡ mẫu thực nghiệm: **9.665 phim** (không đổi).
  - Tương quan Pearson: **0,2622**; tương quan Spearman: **0,3007** (khớp chính xác tuyệt đối).
  - Lý do: 212 phim unrated vốn đã bị lọc bỏ trong Notebook 02 do `vote_average == 0`. Khi chuyển thành `NaN`, mẫu lọc `dropna()` nhận diện tự nhiên và giữ đúng 9.665 phim.

### Q5 — Ngôn ngữ gốc và Điểm đánh giá (`notebooks/02_analysis_Q5_Q6.ipynb`)
- **Tình trạng:** **Hoàn toàn tương thích.**
- **Căn cứ thực nghiệm:**
  - Mẫu chính Q5 gồm các phim có `vote_count >= 20` thuộc 10 nhóm ngôn ngữ có từ 50 phim trở lên.
  - Cỡ mẫu thực nghiệm: **8.615 phim** (không đổi).
  - 212 phim unrated đều có `vote_count == 0` nên vốn đã không nằm trong mẫu `vote_count >= 20`.

### Q6 — Số lượng thể loại và Popularity (`notebooks/02_analysis_Q5_Q6.ipynb`)
- **Tình trạng:** **Hoàn toàn tương thích.**
- **Căn cứ thực nghiệm:**
  - Cỡ mẫu phân tích Q6 (phim có danh sách thể loại hợp lệ `len > 0`): **9.899 phim** (9.961 − 62 phim rỗng = đúng 9.899 phim).
  - Tương quan Spearman: **0,0974** (khớp chính xác tuyệt đối).

---

## 6. Lệnh tái lập dữ liệu làm sạch (Reproducibility)

Để tái lập dữ liệu đã làm sạch từ thư mục gốc của repository:

```bash
# Kích hoạt môi trường conda
conda activate movie_ds-env

# Chạy pipeline làm sạch chính thức
python src/cleaning.py --input "data/raw/9616 UNIQUE IMDB.csv" --output-dir "data/processed"

# Chạy bộ kiểm thử tự động
python -m unittest tests/test_cleaning.py
```

---

## 7. Các khuyến nghị tiếp theo cho nhóm

1. **Đồng bộ hóa PR #20 (`feat/q2-ml-review`):**
   - Sau khi PR này được hợp nhất vào `main`, rebase nhánh `feat/q2-ml-review` lên `main`.
   - Trong `src/q2_ml.py` hoặc `notebooks/03_ml_question.ipynb`, có thể giữ nguyên logic phòng thủ `MISSING_GENRES` mà không gặp bất kỳ xung đột nào.
2. **Notebook 01:**
   - Đánh dấu hoàn thành mục checklist đồng bộ `0 -> NaN`, `Unspecified` giữa notebook 01 và `src/cleaning.py`.
