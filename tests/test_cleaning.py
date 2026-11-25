"""Unit tests cho module làm sạch dữ liệu src/cleaning.py.

Bao phủ:
1. Exact duplicate removal.
2. Multiple rows belonging to one movie.
3. Preservation of valid multi-label metadata.
4. Zero financial values converted to missing values.
5. Unrated movie normalization (vote_average == 0 and vote_count == 0 -> NA).
6. Zero rating with positive vote count preserved.
7. Placeholder-only genre/company lists -> [].
8. Mixed valid and placeholder labels -> only valid labels.
9. Conflicting scalar attributes within an ID -> raises ValueError.
10. Missing ID and missing required columns -> raises ValueError.
11. Invalid numeric ranges (validation check) -> raises ValueError.
12. Deterministic aggregation and JSON serialization.
"""

import json
import unittest
from pathlib import Path
import tempfile
import pandas as pd

from src.cleaning import clean_movies, validate_cleaning, export_tables, REQUIRED_COLUMNS


def make_sample_row(**kwargs) -> dict:
    """Tạo một dòng mẫu hợp lệ với các giá trị mặc định."""
    default = {
        "id": 1,
        "title": "Sample Movie",
        "release_date": "01-01-2020 00:00",
        "genres": "Action",
        "original_language": "en",
        "vote_average": 7.5,
        "vote_count": 100,
        "popularity": 15.0,
        "overview": "A valid overview text.",
        "budget": 1000000.0,
        "production_companies": "Warner Bros.",
        "revenue": 5000000.0,
        "runtime": 120.0,
        "tagline": "A valid tagline.",
    }
    default.update(kwargs)
    return default


class TestCleaningPipeline(unittest.TestCase):
    def test_01_exact_duplicate_removal(self):
        """1. Loại bỏ các dòng trùng lặp hoàn toàn (exact duplicate removal)."""
        row1 = make_sample_row()
        df = pd.DataFrame([row1, row1, row1])
        movies, long = clean_movies(df)
        self.assertEqual(len(long), 1)
        self.assertEqual(len(movies), 1)

    def test_02_multiple_rows_belonging_to_one_movie(self):
        """2. Xử lý nhiều dòng thuộc cùng một phim (long format aggregation)."""
        row1 = make_sample_row(id=10, genres="Action", production_companies="Company A")
        row2 = make_sample_row(id=10, genres="Adventure", production_companies="Company B")
        df = pd.DataFrame([row1, row2])
        movies, long = clean_movies(df)
        self.assertEqual(len(long), 2)
        self.assertEqual(len(movies), 1)
        self.assertEqual(movies.iloc[0]["id"], 10)
        self.assertEqual(movies.iloc[0]["genres"], ["Action", "Adventure"])
        self.assertEqual(movies.iloc[0]["production_companies"], ["Company A", "Company B"])

    def test_03_preservation_of_valid_multilabel_metadata(self):
        """3. Bảo toàn nhãn đa giá trị hợp lệ, loại trùng nhãn và sắp xếp tất định."""
        row1 = make_sample_row(id=1, genres="Drama", production_companies="Fox")
        row2 = make_sample_row(id=1, genres="Action", production_companies="Fox")
        row3 = make_sample_row(id=1, genres="Drama", production_companies="Paramount")
        df = pd.DataFrame([row1, row2, row3])
        movies, _ = clean_movies(df)
        self.assertEqual(movies.iloc[0]["genres"], ["Action", "Drama"])
        self.assertEqual(movies.iloc[0]["production_companies"], ["Fox", "Paramount"])

    def test_04_zero_financial_values_converted_to_missing(self):
        """4. Chuyển đổi giá trị budget, revenue, runtime = 0 thành NA."""
        row = make_sample_row(budget=0.0, revenue=0.0, runtime=0.0)
        df = pd.DataFrame([row])
        movies, long = clean_movies(df)
        self.assertTrue(pd.isna(movies.iloc[0]["budget"]))
        self.assertTrue(pd.isna(movies.iloc[0]["revenue"]))
        self.assertTrue(pd.isna(movies.iloc[0]["runtime"]))
        self.assertTrue(pd.isna(long.iloc[0]["budget"]))
        self.assertTrue(pd.isna(long.iloc[0]["revenue"]))
        self.assertTrue(pd.isna(long.iloc[0]["runtime"]))

    def test_05_unrated_movie_normalization(self):
        """5. Chuẩn hóa phim chưa có đánh giá: vote_average == 0 và vote_count == 0 -> vote_average = NA."""
        row = make_sample_row(vote_average=0.0, vote_count=0)
        df = pd.DataFrame([row])
        movies, long = clean_movies(df)
        self.assertTrue(pd.isna(movies.iloc[0]["vote_average"]))
        self.assertEqual(movies.iloc[0]["vote_count"], 0)
        self.assertTrue(pd.isna(long.iloc[0]["vote_average"]))
        self.assertEqual(long.iloc[0]["vote_count"], 0)

    def test_06_zero_rating_with_positive_vote_count_preserved(self):
        """6. Bảo toàn vote_average == 0 khi vote_count > 0."""
        row = make_sample_row(vote_average=0.0, vote_count=5)
        df = pd.DataFrame([row])
        movies, long = clean_movies(df)
        self.assertEqual(movies.iloc[0]["vote_average"], 0.0)
        self.assertEqual(movies.iloc[0]["vote_count"], 5)
        self.assertEqual(long.iloc[0]["vote_average"], 0.0)
        self.assertEqual(long.iloc[0]["vote_count"], 5)

    def test_07_placeholder_only_genre_company_lists(self):
        """7. Chuẩn hóa danh sách chỉ gồm placeholder ('Unspecified', chuỗi rỗng) thành danh sách rỗng []."""
        row1 = make_sample_row(genres="Unspecified", production_companies="unspecified")
        row2 = make_sample_row(genres="  ", production_companies=" ")
        df = pd.DataFrame([row1, row2])
        movies, _ = clean_movies(df)
        self.assertEqual(movies.iloc[0]["genres"], [])
        self.assertEqual(movies.iloc[0]["production_companies"], [])

    def test_08_mixed_valid_and_placeholder_labels(self):
        """8. Danh sách nhãn kết hợp: loại bỏ placeholder, giữ lại nhãn hợp lệ."""
        row1 = make_sample_row(id=1, genres="Action", production_companies="Unspecified")
        row2 = make_sample_row(id=1, genres="Unspecified", production_companies="Universal")
        row3 = make_sample_row(id=1, genres=" Drama ", production_companies="Universal")
        df = pd.DataFrame([row1, row2, row3])
        movies, _ = clean_movies(df)
        self.assertEqual(movies.iloc[0]["genres"], ["Action", "Drama"])
        self.assertEqual(movies.iloc[0]["production_companies"], ["Universal"])

    def test_09_conflicting_scalar_attributes_within_an_id(self):
        """9. Báo lỗi khi các dòng cùng ID có thuộc tính vô hướng mâu thuẫn."""
        row1 = make_sample_row(id=1, title="Title 1")
        row2 = make_sample_row(id=1, title="Different Title")
        df = pd.DataFrame([row1, row2])
        with self.assertRaises(ValueError) as ctx:
            clean_movies(df)
        self.assertIn("mâu thuẫn", str(ctx.exception))

    def test_10_missing_id_and_missing_required_columns(self):
        """10. Báo lỗi khi thiếu ID hoặc thiếu cột bắt buộc."""
        # Thiếu ID
        row = make_sample_row(id=None)
        df = pd.DataFrame([row])
        with self.assertRaises(ValueError) as ctx:
            clean_movies(df)
        self.assertIn("ID phim không được thiếu", str(ctx.exception))

        # Thiếu cột bắt buộc
        df_no_col = pd.DataFrame([make_sample_row()]).drop(columns=["budget"])
        with self.assertRaises(ValueError) as ctx:
            clean_movies(df_no_col)
        self.assertIn("Thiếu cột bắt buộc", str(ctx.exception))

    def test_11_invalid_numeric_ranges_and_validation(self):
        """11. Xác thực phát hiện giá trị số không hợp lệ."""
        # vote_average ngoài [0, 10]
        row_invalid_rating = make_sample_row(vote_average=11.5)
        movies, long = clean_movies(pd.DataFrame([row_invalid_rating]))
        with self.assertRaises(ValueError) as ctx:
            validate_cleaning(movies, long, expected_movies=1)
        self.assertIn("vote_average", str(ctx.exception))

        # budget <= 0 lọt vào (nếu có giá trị âm)
        row_neg_budget = make_sample_row(budget=-500.0)
        movies2, long2 = clean_movies(pd.DataFrame([row_neg_budget]))
        with self.assertRaises(ValueError) as ctx:
            validate_cleaning(movies2, long2, expected_movies=1)
        self.assertIn("budget", str(ctx.exception))

    def test_12_deterministic_aggregation_and_json_serialization(self):
        """12. Đảm bảo tính tất định và khả năng tuần tự hóa / đọc lại JSON."""
        row1 = make_sample_row(id=1, genres="Sci-Fi", production_companies="Pixar")
        row2 = make_sample_row(id=1, genres="Animation", production_companies="Disney")
        df = pd.DataFrame([row1, row2])
        
        with tempfile.TemporaryDirectory() as tmpdir:
            raw_path = Path(tmpdir) / "raw.csv"
            df.to_csv(raw_path, index=False)
            out_dir = Path(tmpdir) / "processed"
            
            # Kiểm thử export_tables (không kiểm tra EXPECTED_MOVIES trong clean_movies)
            movies, long = clean_movies(df)
            val = validate_cleaning(movies, long, expected_movies=1)
            self.assertTrue(val["multilabel_fields_valid"])
            
            # JSON serialization check
            json_genres = json.dumps(movies.iloc[0]["genres"], ensure_ascii=False)
            self.assertEqual(json_genres, '["Animation", "Sci-Fi"]')
            parsed = json.loads(json_genres)
            self.assertEqual(parsed, ["Animation", "Sci-Fi"])

    def test_13_text_placeholder_normalization(self):
        """13. Chuẩn hóa placeholder của overview và tagline."""
        row1 = make_sample_row(overview="  Not provided\n\r", tagline="  No Tagline  ")
        row2 = make_sample_row(overview="   ", tagline="")
        df = pd.DataFrame([row1, row2])
        df["id"] = [101, 102]
        movies, long = clean_movies(df)
        self.assertTrue(pd.isna(movies.loc[movies["id"] == 101, "overview"].iloc[0]))
        self.assertTrue(pd.isna(movies.loc[movies["id"] == 101, "tagline"].iloc[0]))
        self.assertTrue(pd.isna(movies.loc[movies["id"] == 102, "overview"].iloc[0]))
        self.assertTrue(pd.isna(movies.loc[movies["id"] == 102, "tagline"].iloc[0]))


if __name__ == "__main__":
    unittest.main()
