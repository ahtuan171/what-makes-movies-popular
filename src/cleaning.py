"""Làm sạch dữ liệu TMDB và xuất bảng phim cùng bảng long.

Chạy từ thư mục repo: python src/cleaning.py
"""

import argparse
import json
import logging
from pathlib import Path
from typing import Any

import pandas as pd

MULTI_COLUMNS = ("genres", "production_companies")
EXPECTED_MOVIES = 9961
REQUIRED_COLUMNS = (
    "id", "title", "release_date", "genres", "original_language",
    "vote_average", "vote_count", "popularity", "overview", "budget",
    "production_companies", "revenue", "runtime", "tagline",
)

logger = logging.getLogger(__name__)


def clean_movies(raw: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Trả về (bảng phim, bảng long), giữ nguyên dữ liệu đầu vào.
    
    Thực hiện:
    - Kiểm tra cột bắt buộc và ID không được thiếu.
    - Loại bỏ dòng trùng lặp hoàn toàn.
    - Chuyển đổi budget, revenue, runtime = 0 thành giá trị thiếu (NaN).
    - Chuẩn hóa văn bản overview, tagline: chuẩn hóa khoảng trắng/dòng và chuyển placeholder về NA.
    - Phân tích cú pháp ngày phát hành (release_date).
    - Chuẩn hóa phim chưa có đánh giá: vote_average == 0 và vote_count == 0 -> vote_average = NA.
    - Cảnh báo các bản ghi có vote_average == 0 nhưng vote_count > 0.
    - Chuẩn hóa nhãn đa giá trị (genres, production_companies): cắt khoảng trắng thừa,
      chuyển nhãn rỗng và 'Unspecified' thành NA trước khi gộp.
    - Kiểm tra tính nhất quán của các thuộc tính vô hướng (scalar) theo từng phim ID.
    - Gộp thể loại và hãng sản xuất theo từng phim ID thành danh sách duy nhất, có thứ tự xác định.
    """
    # 1. Kiểm tra các cột bắt buộc
    missing = set(REQUIRED_COLUMNS).difference(raw.columns)
    if missing:
        raise ValueError(f"Thiếu cột bắt buộc: {sorted(missing)}")
    if raw["id"].isna().any():
        raise ValueError("ID phim không được thiếu.")

    # 2. Loại bỏ các dòng trùng lặp hoàn toàn
    long = raw.drop_duplicates().copy()

    # 3. Giá trị tài chính và thời lượng bằng 0 là giá trị thiếu
    for column in ("budget", "revenue", "runtime"):
        long[column] = long[column].mask(long[column].eq(0))

    # 4. Chuẩn hóa khoảng trắng và placeholder của overview, tagline
    for column, placeholder in (("overview", "not provided"), ("tagline", "no tagline")):
        # Chuẩn hóa khoảng trắng và dòng mới trước khi đối soát placeholder
        s = long[column].astype("string").str.replace(r"[\r\n]+", " ", regex=True).str.strip()
        is_missing = s.isna() | (s == "") | (s.str.lower() == placeholder)
        long[column] = s.mask(is_missing, pd.NA)

    # 5. Phân tích ngày phát hành
    long["release_date"] = pd.to_datetime(
        long["release_date"], format="%d-%m-%Y %H:%M", errors="raise"
    )

    # 6. Chuẩn hóa đánh giá chưa có (unrated)
    unrated_mask = long["vote_average"].eq(0) & long["vote_count"].eq(0)
    long.loc[unrated_mask, "vote_average"] = pd.NA

    # Cảnh báo các bản ghi điểm 0 nhưng có vote_count > 0
    suspicious_mask = long["vote_average"].eq(0) & long["vote_count"].gt(0)
    if suspicious_mask.any():
        suspicious_ids = long.loc[suspicious_mask, "id"].unique().tolist()
        logger.warning(
            f"Phát hiện {len(suspicious_ids)} phim có vote_average == 0 nhưng vote_count > 0: {suspicious_ids}"
        )

    # 7. Chuẩn hóa nhãn đa giá trị (genres, production_companies)
    # Loại bỏ khoảng trắng đầu/cuối, nhận diện chuỗi rỗng và 'Unspecified' làm placeholder missing
    for column in MULTI_COLUMNS:
        s = long[column].dropna().astype(str).str.strip()
        is_placeholder = (s == "") | (s.str.lower() == "unspecified")
        long[column] = s.mask(is_placeholder, pd.NA)

    # 8. Kiểm tra tính nhất quán của các thuộc tính vô hướng cùng ID
    scalar_columns = [c for c in long.columns if c not in MULTI_COLUMNS and c != "id"]
    conflicts = long.groupby("id")[scalar_columns].nunique(dropna=False).gt(1)
    if conflicts.any().any():
        columns = conflicts.columns[conflicts.any()].tolist()
        raise ValueError(f"Các dòng cùng ID có thuộc tính mâu thuẫn: {columns}")

    # 9. Gộp về cấp độ phim (movie-level table)
    movies = long.drop_duplicates("id").drop(columns=list(MULTI_COLUMNS)).set_index("id")
    for column in MULTI_COLUMNS:
        # Nhặt các nhãn không thiếu, duy nhất, và sắp xếp theo thứ tự chữ cái để đảm bảo tính tất định
        movies[column] = long.groupby("id", sort=False)[column].agg(
            lambda values: sorted(values.dropna().unique().tolist())
        )

    movies = movies.reset_index()[list(raw.columns)]
    long = long.reset_index(drop=True)

    if not movies["id"].is_unique or len(movies) != raw["id"].nunique():
        raise ValueError("Bảng phim không bảo toàn số ID duy nhất.")

    return movies, long


def validate_cleaning(
    movies: pd.DataFrame,
    long: pd.DataFrame,
    expected_movies: int | None = EXPECTED_MOVIES,
) -> dict[str, bool]:
    """Kiểm tra tính hợp lệ toàn diện của dữ liệu sau làm sạch."""
    results: dict[str, bool] = {}

    # 1. Cột bắt buộc
    missing_movies = set(REQUIRED_COLUMNS).difference(movies.columns)
    missing_long = set(REQUIRED_COLUMNS).difference(long.columns)
    if missing_movies or missing_long:
        raise ValueError(f"Thiếu cột bắt buộc: movies={missing_movies}, long={missing_long}")
    results["required_columns_present"] = True

    # 2. Movie ID không null và duy nhất
    if movies["id"].isna().any():
        raise ValueError("Bảng phim chứa ID bị thiếu (null).")
    if not movies["id"].is_unique:
        raise ValueError("Bảng phim chứa ID bị trùng lặp.")
    results["movie_ids_non_null_and_unique"] = True

    # 3. Khớp số lượng phim dự kiến (nếu được cấu hình)
    if expected_movies is not None:
        if len(movies) != expected_movies:
            raise ValueError(
                f"Số lượng phim ({len(movies):,}) không khớp với mong đợi ({expected_movies:,})."
            )
        results["expected_movies_count_matched"] = True

    # 4. Bảo toàn cùng tập ID giữa movies và long
    if set(movies["id"]) != set(long["id"]):
        raise ValueError("Tập ID giữa bảng movies và bảng long không trùng khớp.")
    results["movie_ids_match_between_tables"] = True

    # 5. Giá trị tài chính và thời lượng không âm và strictly positive khi có dữ liệu
    for col in ("budget", "revenue", "runtime"):
        val = movies[col].dropna()
        if (val <= 0).any():
            invalid_count = int((val <= 0).sum())
            raise ValueError(f"Cột {col} chứa {invalid_count} giá trị <= 0 không hợp lệ.")
    results["positive_finances_and_runtime"] = True

    # 6. vote_average nằm trong [0, 10]
    va = movies["vote_average"].dropna()
    if ((va < 0) | (va > 10)).any():
        raise ValueError("Cột vote_average chứa giá trị nằm ngoài khoảng [0, 10].")
    results["vote_average_in_range"] = True

    # 7. vote_count và popularity không âm
    if (movies["vote_count"].dropna() < 0).any():
        raise ValueError("Cột vote_count chứa giá trị âm.")
    if (movies["popularity"].dropna() < 0).any():
        raise ValueError("Cột popularity chứa giá trị âm.")
    results["vote_count_and_popularity_non_negative"] = True

    # 8. release_date hợp lệ
    if movies["release_date"].isna().any():
        raise ValueError("Cột release_date chứa giá trị thiếu hoặc không phân tích được.")
    results["release_dates_valid"] = True

    # 9. Kiểm tra các cột đa nhãn
    for col in MULTI_COLUMNS:
        for labels in movies[col]:
            if not isinstance(labels, list):
                raise ValueError(f"Cột {col} chứa giá trị không phải list: {type(labels)}")
            seen: set[str] = set()
            for label in labels:
                if not isinstance(label, str) or not label.strip():
                    raise ValueError(f"Cột {col} chứa nhãn rỗng hoặc không phải chuỗi: {repr(label)}")
                if label.strip().lower() == "unspecified":
                    raise ValueError(f"Cột {col} vẫn còn nhãn placeholder 'Unspecified': {repr(label)}")
                if label in seen:
                    raise ValueError(f"Cột {col} chứa nhãn trùng lặp trong cùng một phim: {repr(label)}")
                seen.add(label)
    results["multilabel_fields_valid"] = True

    return results


def export_tables(input_path: Path, output_dir: Path) -> dict[str, Any]:
    """Đọc CSV, làm sạch, xác thực và xuất hai CSV cùng cleaning_report.json mở rộng."""
    raw = pd.read_csv(input_path)
    exact_duplicates_count = int(raw.duplicated().sum())

    movies, long = clean_movies(raw)

    # Xác thực dữ liệu
    validation_results = validate_cleaning(movies, long, expected_movies=EXPECTED_MOVIES)

    # Thống kê chi tiết
    unrated_movies_count = int((movies["vote_average"].isna() & movies["vote_count"].eq(0)).sum())
    suspicious_zero_rating_count = int((movies["vote_average"].eq(0) & movies["vote_count"].gt(0)).sum())

    empty_genres_count = int(movies["genres"].map(lambda l: len(l) == 0).sum())
    empty_companies_count = int(movies["production_companies"].map(lambda l: len(l) == 0).sum())

    # Đếm số placeholder được chuẩn hóa trong bảng raw/long
    raw_dedup = raw.drop_duplicates()
    genre_placeholders = int(
        raw_dedup["genres"].dropna().astype(str).str.strip().str.lower().eq("unspecified").sum()
    )
    company_placeholders = int(
        raw_dedup["production_companies"].dropna().astype(str).str.strip().str.lower().eq("unspecified").sum()
    )

    complete_financial_cases = int((movies["budget"].notna() & movies["revenue"].notna()).sum())

    report: dict[str, Any] = {
        "input_rows": len(raw),
        "exact_duplicates_removed": exact_duplicates_count,
        "long_rows": len(long),
        "movies": len(movies),
        "missing_by_column_movies": movies.isna().sum().to_dict(),
        "unrated_movies_normalized": unrated_movies_count,
        "suspicious_zero_rating_movies": suspicious_zero_rating_count,
        "empty_genre_lists": empty_genres_count,
        "empty_production_company_lists": empty_companies_count,
        "normalized_multilabel_placeholders": {
            "genres": genre_placeholders,
            "production_companies": company_placeholders,
            "total": genre_placeholders + company_placeholders,
        },
        "complete_financial_cases": complete_financial_cases,
        "validation_results": validation_results,
    }

    output_dir.mkdir(parents=True, exist_ok=True)
    serializable = movies.copy()
    for column in MULTI_COLUMNS:
        serializable[column] = serializable[column].map(
            lambda values: json.dumps(values, ensure_ascii=False)
        )
    serializable.to_csv(output_dir / "movies.csv", index=False, date_format="%Y-%m-%d")
    long.to_csv(output_dir / "movies_long.csv", index=False, date_format="%Y-%m-%d")
    (output_dir / "cleaning_report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    return report


def main() -> None:
    """Chạy quy trình làm sạch từ dòng lệnh."""
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=Path("data/raw/9616 UNIQUE IMDB.csv"))
    parser.add_argument("--output-dir", type=Path, default=Path("data/processed"))
    args = parser.parse_args()
    report = export_tables(args.input, args.output_dir)
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
