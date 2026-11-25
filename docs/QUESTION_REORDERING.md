# Kế hoạch & Báo cáo Tái cấu trúc Thứ tự Câu hỏi Nghiên cứu (Research Question Reordering & Structural Refactoring)

**Ngày thực hiện:** 2026-11-25  
**Nhánh công việc:** `refactor/research-question-order`  
**Mục tiêu:** Sắp xếp lại trình tự 6 câu hỏi nghiên cứu của đề tài theo trật tự logic khoa học và độ phức tạp phân tích tăng dần (từ kiểm toán mẫu, phân tích phân nhóm mô tả đến mô hình hóa và học máy).

---

## 1. Động lực thay đổi thứ tự câu hỏi nghiên cứu

Ban đầu, việc đánh số câu hỏi (Q1–Q6) được gán theo thứ tự phân công công việc nội bộ của 3 thành viên:
- Q1 & Q3: Bùi Đặng Khả Tuân (Ngân sách–Doanh thu và Thiếu dữ liệu tài chính)
- Q2 & Q4: Phạm Anh Tuấn (Thiết kế học máy Popularity và Thời lượng–Điểm đánh giá)
- Q5 & Q6: Nguyễn Thế Anh (Ngôn ngữ–Điểm đánh giá và Số lượng thể loại–Popularity)

Thứ tự ban đầu dẫn đến sự đứt gãy về mặt logic phân tích:
1. **Q3 (Thiếu dữ liệu tài chính) là tiền đề phương pháp luận của Q1 (Ngân sách & Doanh thu):** Việc kiểm toán thiên lệch chọn mẫu khi lọc complete cases ($N = 4.487$) cần phải được thực hiện trước khi phân tích mối quan hệ giữa ngân sách và doanh thu phòng vé. Đặt Q3 sau Q1 khiến người đọc tiếp cận kết quả phân tích tài chính trước khi hiểu rõ giới hạn và độ bao phủ của mẫu.
2. **Học máy (Q2 cũ) xuất hiện quá sớm:** Machine Learning là kỹ thuật mô hình hóa phức tạp nhất, kế thừa các đặc trưng khám phá được từ các biến phân loại và định lượng (thể loại, ngôn ngữ, thời lượng, thời điểm phát hành). Đặt ML ở vị trí câu hỏi thứ 2 làm đảo lộn cấu trúc diễn tiến từ EDA / Thống kê mô tả đến Học máy.
3. **Tiêu chuẩn học thuật:** Chuẩn hóa thứ tự giúp báo cáo đồ án và cấu trúc notebook mạch lạc, chặt chẽ, dẫn dắt tự nhiên từ các câu hỏi đơn biến / hai biến đến đa biến và mô hình hóa dự báo.

---

## 2. Bảng ánh xạ đầy đủ (Complete Question Mapping)

| Câu hỏi cũ | Câu hỏi mới | Chủ đề nghiên cứu (Research Topic) | Người phụ trách | Bản chất phân tích |
|:---:|:---:|---|---|:---:|
| **Q3** | **Q1** | Thiếu dữ liệu tài chính và thiên lệch chọn mẫu (*Financial Missingness & Selection Bias*) | Bùi Đặng Khả Tuân | Non-ML · Kiểm toán mẫu |
| **Q6** | **Q2** | Số lượng thể loại và mức độ phổ biến (*Genre Count & Popularity*) | Nguyễn Thế Anh | Non-ML · Phân tích tương quan |
| **Q5** | **Q3** | Ngôn ngữ gốc và điểm đánh giá (*Original Language & Rating*) | Nguyễn Thế Anh | Non-ML · Phân tầng & Bootstrap |
| **Q4** | **Q4** | Thời lượng và điểm đánh giá (*Runtime & Rating*) | Phạm Anh Tuấn | Non-ML · Hồi quy mô tả |
| **Q1** | **Q5** | Ngân sách, Doanh thu và Tỷ suất ROI xấp xỉ (*Budget, Revenue & Approximate ROI*) | Bùi Đặng Khả Tuân | Non-ML · Phân tích complete cases |
| **Q2** | **Q6** | Học máy: Phân loại hồi cứu độ phổ biến (*ML – Popularity Classification*) | Phạm Anh Tuấn | Machine Learning · Supervised |

**Trình tự nghiên cứu chuẩn hóa cuối cùng:**
1. **Q1:** Financial Missingness & Selection Bias (Bùi Đặng Khả Tuân)
2. **Q2:** Genre Count & Popularity (Nguyễn Thế Anh)
3. **Q3:** Original Language & Rating (Nguyễn Thế Anh)
4. **Q4:** Runtime & Rating (Phạm Anh Tuấn)
5. **Q5:** Budget, Revenue & Approximate ROI (Bùi Đặng Khả Tuân)
6. **Q6:** Machine Learning – Popularity Classification (Phạm Anh Tuấn)

*Toàn bộ mục tiêu nghiên cứu gốc, phương pháp luận và trách nhiệm của từng thành viên được bảo toàn nguyên vẹn 100%.*

---

## 3. Giải thích về độ phức tạp phân tích tăng dần (Increasing Analytical Complexity)

- **Q1 (Nền tảng mẫu):** Kiểm tra độ bao phủ missingness của các biến tài chính trên toàn bộ 9.961 phim. Làm rõ mẫu complete-case ($N = 4.487$) bị lệch mạnh về phim tiếng Anh (từ 72,29% lên 90,97%) và thời kỳ phát hành gần đây, cảnh báo nguy cơ selection bias trước khi dùng dữ liệu tài chính.
- **Q2 (Phân tích phân loại rời rạc cơ bản):** Khảo sát mối liên hệ giữa số nhãn thể loại (`genre_count`) và độ nổi tiếng (`popularity`). Phân tích tương quan phi tham số Spearman (rho = 0,0974) và so sánh giữa các nhóm thể loại trong cùng thập niên.
- **Q3 (So sánh nhóm có kiểm soát điều kiện):** Khảo sát khác biệt điểm đánh giá (`vote_average`) giữa 10 nhóm ngôn ngữ gốc. Kiểm soát biến gây nhiễu bằng phân tầng thập niên phát hành và kiểm tra độ nhạy với ngưỡng số lượt bình chọn (`vote_count >= 20`).
- **Q4 (Mô hình hóa hồi quy điều chỉnh đồng thời):** Khảo sát mối liên hệ giữa thời lượng (`runtime`) và điểm đánh giá. Không chỉ phân tích phân tầng theo thể loại, thập niên và số phiếu mà còn áp dụng mô hình hồi quy OLS đa biến điều chỉnh đồng thời các yếu tố và kiểm tra quan hệ phi tuyến bậc hai.
- **Q5 (Phân tích chuyên sâu tập complete-case):** Kế thừa tập $N = 4.487$ từ Q1, đi sâu vào bài toán kinh tế điện ảnh: tương quan log-scale Pearson/Spearman, approximate ROI theo thể loại và thời kỳ, mô hình hồi quy đa biến và kiểm tra độ nhạy cắt tỉa ngoại lai.
- **Q6 (Mô hình hóa dự báo học máy):** Đỉnh cao của chuỗi phân tích, tổng hợp các đặc trưng phi tài chính (thể loại đa nhãn, ngôn ngữ, thời lượng, thời gian phát hành) để xây dựng pipeline phân loại hồi cứu phim có độ phổ biến cao (`popularity >= P75`), tuân thủ nghiêm ngặt time-based split và chống rò rỉ thông tin.

---

## 4. Cấu trúc tổ chức Notebook chuẩn hóa

```text
notebooks/
├── 00_environment_smoke_test.ipynb       # Kiểm thử môi trường và phiên bản thư viện
├── 01_collection_exploration.ipynb       # Thu thập, khám phá dữ liệu (EDA) và kiểm toán
├── 02_analysis.ipynb                     # TỔNG HỢP 5 CÂU HỎI NON-ML (Q1 đến Q5)
├── 03_ml_question.ipynb                  # CÂU HỎI HỌC MÁY Q6 (Popularity Classification)
├── 02_analysis_q3_q1.ipynb               # [Lưu trữ tham chiếu gốc] của thành viên Khả Tuân
├── 02_analysis_Q2_Q4.ipynb               # [Lưu trữ tham chiếu gốc] của thành viên Anh Tuấn
└── 02_analysis_Q5_Q6.ipynb               # [Lưu trữ tham chiếu gốc] của thành viên Thế Anh
```

### 4.1. Cấu trúc chi tiết của `notebooks/02_analysis.ipynb` (96 cells)
- **Phần 0: Thiết lập môi trường và cấu hình trực quan hóa** (Cells 0–2): Nhập các thư viện chuẩn (`numpy`, `pandas`, `scipy`, `matplotlib`, `seaborn`) và cấu hình font/style.
- **Phần 1: Tải và kiểm tra tính toàn vẹn của dữ liệu làm sạch** (Cells 3–4): Tải `data/processed/movies.csv` và kiểm tra 9.961 ID duy nhất.
- **Phần 2: Câu hỏi 1 (Q1 — trước đây là Q3)** (Cells 5–16): Thiếu dữ liệu tài chính & thiên lệch chọn mẫu.
- **Phần 3: Câu hỏi 2 (Q2 — trước đây là Q6)** (Cells 17–31): Số lượng thể loại & độ phổ biến.
- **Phần 4: Câu hỏi 3 (Q3 — trước đây là Q5)** (Cells 32–50): Ngôn ngữ gốc & điểm đánh giá.
- **Phần 5: Câu hỏi 4 (Q4 — giữ nguyên Q4)** (Cells 51–80): Thời lượng & điểm đánh giá.
- **Phần 6: Câu hỏi 5 (Q5 — trước đây là Q1)** (Cells 81–94): Ngân sách, Doanh thu & Approximate ROI (kế thừa `df_fin` từ Q1).
- **Phần 7: Tổng kết chung và Hướng phát triển** (Cell 95): Đánh giá tổng hợp và giới hạn nghiên cứu.

---

## 5. Bảo toàn phụ thuộc Q1 → Q5 (Dependency Preservation)

Một yêu cầu kỹ thuật tối quan trọng trong việc tái cấu trúc là bảo toàn tính liên tục giữa **Q1 mới (Q3 cũ)** và **Q5 mới (Q1 cũ)**:
- **Biến phụ thuộc:** Trong Q1 mới, mã nguồn tạo ra các cột trên `df_movies`:
  - `has_valid_budget = df_movies['budget'].notna() & (df_movies['budget'] > 0)`
  - `has_valid_revenue = df_movies['revenue'].notna() & (df_movies['revenue'] > 0)`
  - `is_complete_case = has_valid_budget & has_valid_revenue`
- **Kế thừa ở Q5 mới:** Trong cell đầu tiên của Q5 mới (cell 82 của `02_analysis.ipynb`), mã nguồn thực thi:
  ```python
  df_fin = df_movies[df_movies['is_complete_case']].copy()
  ```
- **Kiểm tra va chạm biến trung gian (Collision Audit):**
  - Đã quét toàn bộ mã nguồn của các phần nằm giữa (Q2, Q3, Q4 - từ cell 17 đến 80):
  - Q2 và Q3 (`02_analysis_Q5_Q6.ipynb`) sử dụng biến `movies` và `q5`, `q6`; không tác động đến `df_movies`, `df_fin`, `is_complete_case`.
  - Q4 (`02_analysis_Q2_Q4.ipynb`) tải dữ liệu vào biến `df` và tạo `df_q4`; không ghi đè `df_movies`, `df_fin`.
  - **Kết luận:** Mối liên kết `df_movies['is_complete_case']` -> `df_fin` từ Q1 sang Q5 được bảo toàn nguyên vẹn 100%, không bị ô nhiễm hay ghi đè bởi các câu hỏi trung gian.

---

## 6. Kiểm định bảo toàn mã nguồn (Code Cell Preservation Validation)

Đã đối chiếu hàm băm SHA-256 mã nguồn của từng code cell giữa các notebook gốc và notebook tích hợp `02_analysis.ipynb`, `03_ml_question.ipynb`:

| Câu hỏi | Vị trí gốc | Vị trí mới | Số code cell gốc | Số code cell mới | Số cell nguyên vẹn | Số cell sửa đổi | Số cell bị thiếu |
|---|---|---|:---:|:---:|:---:|:---:|:---:|
| **Q1 (cũ: Q3)** | `q3_q1` [5:17] | `02_analysis` [5:17] | 5 | 5 | 5 | **0** | **0** |
| **Q2 (cũ: Q6)** | `Q5_Q6` [19:34] | `02_analysis` [17:32] | 7 | 7 | 7 | **0** | **0** |
| **Q3 (cũ: Q5)** | `Q5_Q6` [0:19] | `02_analysis` [32:51] | 10 | 10 | 10 | **0** | **0** |
| **Q4 (cũ: Q4)** | `Q2_Q4` [2:32] | `02_analysis` [51:81] | 15 | 15 | 15 | **0** | **0** |
| **Q5 (cũ: Q1)** | `q3_q1` [17:31] | `02_analysis` [81:95] | 6 | 6 | 6 | **0** | **0** |
| **Q6 (cũ: Q2)** | `Q2_Q4` [32:44] | `03_ml_question` [0:12] | 6 | 6 | 6 | **0** | **0** |
| **Tổng cộng** | | | **49** | **49** | **49** | **0** | **0** |

*Toàn bộ 49/49 code cells được bảo toàn nguyên văn 100%, không có bất kỳ sửa đổi code nào, giữ nguyên toàn bộ output và đồ thị đã sinh.*

---

## 7. Các điểm không nhất quán còn lưu giữ (Legacy Variables & Pending Tasks)

Tuân thủ nghiêm ngặt nguyên tắc **Structural Refactoring Only**, các điểm sau được chủ động giữ nguyên nhằm tránh rủi ro vỡ code và sẽ được xử lý trong đợt review chuyên sâu từng câu hỏi:
1. **Tên biến nội bộ:**
   - Trong Q2 mới: Các biến mang tiền tố `q6` (ví dụ `q6`, `q6_summary`, `rho_q6`, `largest_q6`).
   - Trong Q3 mới: Các biến mang tiền tố `q5` (ví dụ `q5`, `q5_group`, `cells`).
   - Trong Q4 mới: Các biến `df_q4`, `sample_q4`.
   - Trong Q6 mới: Biến `df_q2`, `q2_design`.
2. **Import và tiền xử lý cục bộ:** Mỗi phần câu hỏi vẫn giữ cell import và định nghĩa helper function riêng (`parse_genres`, `bootstrap_median_ci`, v.v.).
3. **Các notebook tham chiếu:** 3 tệp notebook riêng lẻ ban đầu (`02_analysis_q3_q1.ipynb`, `02_analysis_Q2_Q4.ipynb`, `02_analysis_Q5_Q6.ipynb`) được giữ lại nguyên vẹn trong thư mục `notebooks/` để các thành viên đối chiếu độc lập.

---

## 8. Tác động đối với PR #20 và Cleaning V2 (PR #21)

- **Với PR #21 (Cleaning V2):** PR #21 đã được merge vào `main` trước khi tạo nhánh `refactor/research-question-order`. Nhánh tái cấu trúc thừa hưởng toàn bộ cải tiến của pipeline làm sạch V2.
- **Với PR #20 (`feat/q2-ml-review`):**
  - PR #20 đang thực hiện triển khai huấn luyện mô hình cho câu hỏi ML (Q2 cũ, nay là Q6).
  - Tệp `notebooks/03_ml_question.ipynb` trong PR tái cấu trúc này hiện chỉ chứa phần **Thiết kế nghiên cứu ML (ML Research Design)** được chuyển từ `02_analysis_Q2_Q4.ipynb`.
  - Khi PR tái cấu trúc này được merge vào `main`, nhánh `feat/q2-ml-review` chỉ cần rebase lên `main` và cập nhật tiêu đề/đánh số từ Q2 thành Q6 mà không gặp bất kỳ xung đột logic mô hình nào.

