# Q2 Machine Learning Implementation Plan

> Tài liệu lịch sử của PR #28, khi câu hỏi ML còn mang tên Q2. Giao thức hiện hành ở PR #29 dùng `src/q6_ml.py`, chọn cấu hình và ngưỡng trên Development, chấm ablation trên temporal CV. Xem [QA Q6](../../Q6_FINAL_QA.md) để chạy và kiểm chứng phiên bản tích hợp.

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Triển khai hoàn chỉnh bài toán Machine Learning Q2 (phân loại hồi cứu phim có độ phổ biến cao trong TMDB) vào tệp `notebooks/03_ml_question.ipynb` theo đúng thiết kế khoa học trong `docs/Q2_ML_DESIGN.md`.

**Architecture:** Xây dựng module tái sử dụng `src/q2_ml.py` đóng gói logic xử lý đa nhãn (multi-label genres), imputation và pipeline transformer chống data leakage. Sử dụng expanding-window temporal cross-validation trên tập Development (< 2018) để đánh giá baselines (`DummyClassifier`, `release_year-only`), tune `LogisticRegression` và `RandomForestClassifier`. Đánh giá duy nhất một lần trên Holdout (2018–2023) với các metrics PR-AUC (Average Precision), ROC-AUC, F1, Confusion Matrix và thực hiện Ablation/Error Analysis. Tích hợp toàn bộ vào `notebooks/03_ml_question.ipynb` với đầy đủ output thực thi và trực quan hóa.

**Tech Stack:** Python 3.15, scikit-learn 1.9.1, pandas 3.0.6, numpy 2.5.4, matplotlib 3.11.2, seaborn 0.13.2, JupyterLab / nbconvert.

**Spec:** `docs/Q2_ML_DESIGN.md`, `notebooks/02_analysis_Q2_Q4.ipynb` (Section II), `CSC17104_2026_Final_Project.pdf`.

## Global Constraints

- Môi trường: Conda environment `movie_ds-env` (hoặc Python 3.15 với các thư viện đã cài trong project).
- Dữ liệu nguồn: `data/processed/movies.csv` (9.961 dòng duy nhất).
- Tuyệt đối không commit dữ liệu raw, processed hoặc các tệp trong `tests/` (đặc biệt là tệp untracked `tests/test_q5_decade_contrasts.py`).
- Target: `high_popularity` với ngưỡng $P_{75} = 24.036$ tính DUY NHẤT trên tập Development (< 2018), giữ cố định cho mọi fold validation và holdout test.
- Chống Data Leakage: Nghiêm cấm sử dụng `revenue`, `vote_average`, `vote_count`, `popularity`, `id` làm đặc trưng đầu vào.
- Phân chia dữ liệu: Temporal split: Development (phim trước 2018, $n = 6.543$), Holdout (phim 2018–2023, $n = 3.418$).
- Metric ưu tiên: Average Precision (PR-AUC), ROC-AUC, F1-score và Confusion Matrix.

## Review Focus

1. Ngưỡng P75 và nhãn: Đảm bảo threshold = 24.036 được fit trên train và không có bất kỳ rò rỉ nào từ holdout.
2. Xử lý đa nhãn `genres`: Giải mã chuỗi JSON an toàn, bẫy các nhãn placeholder (`["Unspecified"]`, `["Unknown"]`), mã hóa Multi-hot không làm nhân bản số dòng phim.
3. Preprocessing fit: Toàn bộ imputation và encoding phải được fit trong Pipeline/ColumnTransformer chỉ trên train folds, áp dụng biến đổi sang validation/holdout.
4. Baseline benchmark: Mô hình ML phải chứng minh vượt qua cả `DummyClassifier(strategy="prior")` và baseline chỉ dùng `release_year`.
5. Độc lập tập Holdout: Holdout chỉ được score đúng 1 lần sau khi đã chốt mô hình và ngưỡng quyết định từ validation.

---

### Task 1: Module `src/q2_ml.py` - Core Data Parsing, Feature Extraction & Leakage Prevention

**Files:**
- Create: `src/q2_ml.py`
- Test: `tests/test_q2_ml.py` (tạm thời để verify, không commit vào git)

**Interfaces:**
- Produces:
  - `parse_multilabel_genres(df: pd.DataFrame) -> tuple[pd.DataFrame, list[str]]`
  - `prepare_q2_data(csv_path: str) -> tuple[pd.DataFrame, pd.DataFrame, float]`
  - `build_preprocessor(genre_cols: list[str]) -> ColumnTransformer`

- [ ] **Step 1: Viết test cho hàm parse_multilabel và data preparation**
- [ ] **Step 2: Chạy test để xác nhận FAIL**
- [ ] **Step 3: Cài đặt logic trong `src/q2_ml.py`**
- [ ] **Step 4: Chạy test xác nhận PASS**
- [ ] **Step 5: Commit `src/q2_ml.py`**

---

### Task 2: Temporal Split, Baseline Models & Expanding-window Cross-Validation

**Files:**
- Modify: `src/q2_ml.py`
- Test: kiểm tra expanding temporal CV

**Interfaces:**
- Produces:
  - `get_temporal_folds(train_df: pd.DataFrame) -> list[tuple[np.ndarray, np.ndarray]]`
  - `run_temporal_cv(models: dict, X_dev, y_dev, folds) -> pd.DataFrame`

- [ ] **Step 1: Viết hàm chia 3 expanding temporal folds (<=2011->2012-13; <=2013->2014-15; <=2015->2016-17)**
- [ ] **Step 2: Cài đặt hàm đánh giá CV cho DummyClassifier, Linear Year-only, Logistic Regression và Random Forest**
- [ ] **Step 3: Chạy thử nghiệm và xác nhận kết quả CV**
- [ ] **Step 4: Commit `src/q2_ml.py`**

---

### Task 3: Holdout Evaluation, Threshold Tuning & Metrics

**Files:**
- Modify: `src/q2_ml.py`

**Interfaces:**
- Produces:
  - `evaluate_holdout(best_model, X_train, y_train, X_test, y_test, threshold) -> dict`
  - `compute_ablation_results(...) -> pd.DataFrame`

- [ ] **Step 1: Cài đặt logic chọn probability threshold tối ưu F1 từ validation**
- [ ] **Step 2: Đánh giá holdout: PR-AUC, ROC-AUC, F1, Accuracy, Brier score, Confusion matrix**
- [ ] **Step 3: Cài đặt hàm chạy ablation study (có/không có budget, có/không có release year)**
- [ ] **Step 4: Commit `src/q2_ml.py`**

---

### Task 4: Triển khai hoàn chỉnh `notebooks/03_ml_question.ipynb`

**Files:**
- Modify: `notebooks/03_ml_question.ipynb`

- [ ] **Step 1: Viết cấu trúc notebook chuẩn gồm 6 phần:**
  - Phần 1: Giới thiệu câu hỏi Q2, động cơ nghiên cứu, bài toán phân loại hồi cứu, đối tượng sử dụng và các giới hạn.
  - Phần 2: Khám phá biến mục tiêu `popularity`, phân phối lệch phải, phân vị $P_{75}$ và định nghĩa nhãn.
  - Phần 3: Phân tích chống Data Leakage, lựa chọn đặc trưng và xây dựng Preprocessing Pipeline.
  - Phần 4: Phân chia Temporal Split và Expanding-window Cross-Validation trên Development set; so sánh Baselines với Logistic Regression và Random Forest.
  - Phần 5: Đánh giá chính thức trên Holdout Test Set (2018–2023), vẽ biểu đồ PR Curve, ROC Curve, Confusion Matrix và Permutation Feature Importance.
  - Phần 6: Phân tích sai số (Error Analysis), Ablation Study, Sensitivity Analysis ($P_{70}/P_{80}$), kết luận và giới hạn.
- [ ] **Step 2: Chạy thực thi notebook hoàn chỉnh từ đầu đến cuối**
- [ ] **Step 3: Kiểm tra các cell output và biểu đồ hiển thị chính xác**
- [ ] **Step 4: Commit `notebooks/03_ml_question.ipynb`**

---

### Task 5: Cập nhật tài liệu (`LLM_USAGE.md`, `README.md`) & Hoàn tất

**Files:**
- Modify: `LLM_USAGE.md`
- Modify: `README.md`

- [ ] **Step 1: Cập nhật `LLM_USAGE.md` ghi nhận việc sử dụng AI hỗ trợ triển khai Notebook 03**
- [ ] **Step 2: Cập nhật `README.md` cập nhật trạng thái hoàn thành Q2**
- [ ] **Step 3: Kiểm tra `git status` đảm bảo không có tệp thừa/untracked trong `tests/` bị commit**
- [ ] **Step 4: Commit tài liệu hoàn tất**
- [ ] **Step 5: Trình bày và phân tích chi tiết kết quả đã triển khai cho người dùng**
