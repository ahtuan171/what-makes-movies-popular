"""Làm sạch dữ liệu TMDB và xuất bảng phim cùng bảng long.

Chạy từ thư mục repo: python src/cleaning.py
"""

import argparse  
import json  
from pathlib import Path  

import pandas as pd  


MULTI_COLUMNS = ("genres", "production_companies")
EXPECTED_MOVIES = 9961


def clean_movies(raw: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Trả về (bảng phim, bảng long), giữ nguyên dữ liệu đầu vào."""
    # Các chú thích kiểu như raw: pd.DataFrame và -> tuple[...] mô tả
    # kiểu đầu vào/đầu ra; chúng không tự kiểm tra dữ liệu.
    required = {
        "id", "title", "release_date", "genres", "original_language",
        "vote_average", "vote_count", "popularity", "overview", "budget",
        "production_companies", "revenue", "runtime", "tagline",
    }
    # difference() lấy các tên cột bắt buộc chưa có trong bảng đầu vào.
    missing = required.difference(raw.columns)
    if missing:
        raise ValueError(f"Thiếu cột bắt buộc: {sorted(missing)}")
    if raw["id"].isna().any():
        raise ValueError("ID phim không được thiếu.")

    # Chỉ bỏ dòng giống nhau ở mọi cột; copy() để không sửa bảng raw.
    long = raw.drop_duplicates().copy()
    for column in ("budget", "revenue", "runtime"):
        # eq(0) đánh dấu ô bằng 0; mask() thay các ô được đánh dấu bằng giá trị thiếu.
        long[column] = long[column].mask(long[column].eq(0))
        
    for column, placeholder in (("overview", "Not provided"), ("tagline", "No Tagline")):
        long[column] = long[column].replace(placeholder, pd.NA)
        
    for column in ("overview", "tagline"):
        long[column] = long[column].str.replace(
            r"[\r\n]+", " ", regex=True
        ).str.strip()
        
    long["release_date"] = pd.to_datetime(
        long["release_date"], format="%d-%m-%Y %H:%M", errors="raise"
    )

    # bỏ ID và hai cột đa nhãn (thể loại, hãng sản xuất).
    scalar_columns = [c for c in long.columns if c not in MULTI_COLUMNS and c != "id"]
    
    # Gom theo ID, đếm số giá trị khác nhau từng cột (kể cả giá trị thiếu).
    conflicts = long.groupby("id")[scalar_columns].nunique(dropna=False).gt(1)
    
    # any() lần đầu kiểm tra từng cột; lần thứ hai kiểm tra toàn bộ bảng.
    if conflicts.any().any():
        columns = conflicts.columns[conflicts.any()].tolist()
        raise ValueError(f"Các dòng cùng ID có thuộc tính mâu thuẫn: {columns}")

    movies = long.drop_duplicates("id").drop(columns=list(MULTI_COLUMNS)).set_index("id")
    for column in MULTI_COLUMNS:
        # agg() gom nhãn của từng phim thành một danh sách.
        # lambda là hàm ngắn: bỏ ô thiếu -> lấy nhãn duy nhất -> đổi thành list
        # -> sắp xếp để đầu ra ổn định. sort=False giữ thứ tự nhóm xuất hiện.
        movies[column] = long.groupby("id", sort=False)[column].agg(
            lambda values: sorted(values.dropna().unique().tolist())
        )
    movies = movies.reset_index()[raw.columns]
    long = long.reset_index(drop=True)
    if not movies["id"].is_unique or len(movies) != raw["id"].nunique():
        raise ValueError("Bảng phim không bảo toàn số ID duy nhất.")
    return movies, long


def export_tables(input_path: Path, output_dir: Path) -> dict:
    """Đọc CSV, kiểm tra 9.961 phim và xuất hai CSV cùng báo cáo cleaning_report.json."""
    raw = pd.read_csv(input_path)
    movies, long = clean_movies(raw)
    if len(movies) != EXPECTED_MOVIES:
        raise ValueError(f"Mong đợi {EXPECTED_MOVIES:,} phim, nhận được {len(movies):,}.")
    report = {
        "input_rows": len(raw),
        "exact_duplicates_removed": int(raw.duplicated().sum()),
        "long_rows": len(long),
        "movies": len(movies),
        "missing_by_column_movies": movies.isna().sum().to_dict(),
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
    # __doc__ lấy mô tả ở đầu tệp để hiển thị khi chạy với --help.
    # type=Path đổi đối số dòng lệnh thành đối tượng đường dẫn.
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=Path("data/raw/9616 UNIQUE IMDB.csv"))
    parser.add_argument("--output-dir", type=Path, default=Path("data/processed"))
    args = parser.parse_args()
    report = export_tables(args.input, args.output_dir)
    print(json.dumps(report, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
