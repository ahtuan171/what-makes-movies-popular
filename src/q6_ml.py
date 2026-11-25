"""Tiền xử lý và chọn ngưỡng cho phân loại hồi cứu Q6."""

import json
import numpy as np
from sklearn.base import clone
from sklearn.compose import ColumnTransformer
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import FunctionTransformer, OneHotEncoder, StandardScaler
from sklearn.metrics import precision_recall_curve

MISSING_GENRES = {"", "unspecified", "unknown", "not provided", "nan", "none", "null", "na", "n/a"}
YEAR_FEATURES = ["release_year"]
CORE_FEATURES = ["release_year", "release_month", "genres", "original_language", "runtime"]
FEATURES_WITH_BUDGET = [*CORE_FEATURES, "budget"]
FEATURES_WITHOUT_YEAR = [column for column in FEATURES_WITH_BUDGET if column != "release_year"]


def parse_genres(raw):
    """Giải mã danh sách JSON sinh từ cleaning.py theo từng phim."""
    genres = json.loads(raw)
    if not isinstance(genres, list) or not all(isinstance(label, str) for label in genres):
        raise ValueError("Cleaning V2 genres phải là JSON list chứa chuỗi.")
    labels = sorted({label.strip() for label in genres if label.strip().casefold() not in MISSING_GENRES})
    return labels or ["(Thiếu thể loại)"]


def fill_genre_json(values):
    return values.fillna("[]")


def fill_language(values):
    return values.fillna("(Thiếu ngôn ngữ)")


def positive_numbers(values):
    return values.where(np.isfinite(values) & values.gt(0))


def numeric_steps():
    return [
        ("impute", SimpleImputer(strategy="median", add_indicator=True, keep_empty_features=True)),
        ("scale", StandardScaler()),
    ]


def model_pipeline(features, model):
    """Tạo một pipeline mới với đúng các cột được phép cho cấu hình."""
    if features == YEAR_FEATURES:
        prep = ColumnTransformer([("year", Pipeline(numeric_steps()), YEAR_FEATURES)])
        return Pipeline([("prep", prep), ("model", model)])

    genre_encoder = Pipeline([
        ("fill", FunctionTransformer(fill_genre_json)),
        ("multi_hot", CountVectorizer(analyzer=parse_genres, binary=True)),
    ])
    language_encoder = Pipeline([
        ("fill", FunctionTransformer(fill_language)),
        ("one_hot", OneHotEncoder(handle_unknown="ignore")),
    ])
    positive = FunctionTransformer(positive_numbers)
    transformers = [
        ("month", OneHotEncoder(handle_unknown="ignore"), ["release_month"]),
        ("genres", genre_encoder, "genres"),
        ("language", language_encoder, ["original_language"]),
        ("runtime", Pipeline([("positive", positive), *numeric_steps()]), ["runtime"]),
    ]
    if "release_year" in features:
        transformers.append(("year", Pipeline(numeric_steps()), YEAR_FEATURES))
    if "budget" in features:
        budget_steps = [("positive", positive), ("log", FunctionTransformer(np.log1p))]
        transformers.append(("budget", Pipeline([*budget_steps, *numeric_steps()]), ["budget"]))

    return Pipeline([("prep", ColumnTransformer(transformers)), ("model", model)])

def validation_f1_threshold(pipeline, features, dev, y_dev, folds):
    """Dùng dự đoán ngoài train cho đúng ba cửa sổ validation."""
    validation_scores = []
    validation_labels = []
    for train_idx, valid_idx in folds:
        fitted = clone(pipeline).fit(dev.iloc[train_idx][features], y_dev.iloc[train_idx])
        validation_scores.extend(fitted.predict_proba(dev.iloc[valid_idx][features])[:, 1])
        validation_labels.extend(y_dev.iloc[valid_idx])

    precision, recall, thresholds = precision_recall_curve(validation_labels, validation_scores)
    precision, recall = precision[:-1], recall[:-1]
    denominator = precision + recall
    f1 = np.divide(2 * precision * recall, denominator, out=np.zeros_like(precision), where=denominator > 0)
    return float(thresholds[f1 == f1.max()][-1]), thresholds, precision, recall, f1
