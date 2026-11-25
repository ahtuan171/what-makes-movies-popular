"""Module phục vụ cho câu hỏi Machine Learning Q2: Phân loại hồi cứu TMDB Popularity.

Cung cấp các hàm tiền xử lý dữ liệu, bóc tách đa nhãn genres,
xây dựng pipeline biến đổi, cross-validation theo thời gian và đánh giá mô hình.
"""

import json
from pathlib import Path
from typing import Any, Dict, List, Tuple

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    average_precision_score,
    brier_score_loss,
    confusion_matrix,
    f1_score,
    precision_recall_curve,
    roc_auc_score,
    roc_curve,
)
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

_MISSING_LABELS = {
    "",
    "unspecified",
    "unknown",
    "not provided",
    "none",
    "null",
    "nan",
    "na",
    "n/a",
}


def is_missing_multilabel(value: Any) -> bool:
    """Kiểm tra một chuỗi JSON/danh sách có thiếu hoặc chỉ chứa nhãn placeholder hay không."""
    if value is None:
        return True
    if isinstance(value, (list, tuple, set)):
        labels = value
    else:
        if pd.isna(value):
            return True
        raw = str(value).strip()
        if raw.casefold() in _MISSING_LABELS:
            return True
        try:
            labels = json.loads(raw)
        except (TypeError, ValueError):
            return raw.startswith(("[", "{"))
    if not isinstance(labels, (list, tuple, set)):
        return True
    for item in labels:
        name = item.get("name", "") if isinstance(item, dict) else item
        if isinstance(name, str) and name.strip().casefold() not in _MISSING_LABELS:
            return False
    return True


def parse_genre_labels(value: Any) -> List[str]:
    """Trích xuất danh sách các nhãn thể loại hợp lệ từ chuỗi JSON hoặc list."""
    if is_missing_multilabel(value):
        return []
    if isinstance(value, (list, tuple, set)):
        raw_list = value
    else:
        try:
            raw_list = json.loads(str(value))
        except (TypeError, ValueError):
            return []
    valid_genres = []
    for item in raw_list:
        name = item.get("name", "") if isinstance(item, dict) else str(item)
        cleaned = name.strip()
        if cleaned.casefold() not in _MISSING_LABELS:
            valid_genres.append(cleaned)
    return sorted(list(set(valid_genres)))


def load_and_prepare_dataset(
    csv_path: str | Path,
    split_year: int = 2018,
    quantile_cutoff: float = 0.75,
) -> Dict[str, Any]:
    """Đọc dữ liệu movies.csv, xử lý ngày tháng, tạo target cố định và chia temporal split."""
    df = pd.read_csv(csv_path)

    # 1. Chuẩn hóa target
    pop_numeric = pd.to_numeric(df["popularity"], errors="coerce")
    df["popularity_numeric"] = pop_numeric.replace([np.inf, -np.inf], np.nan)
    if df["popularity_numeric"].isna().any() or (df["popularity_numeric"] < 0).any():
        raise ValueError("Target popularity chứa giá trị không hợp lệ hoặc âm.")

    # 2. Xử lý thời gian
    release_dt = pd.to_datetime(df["release_date"], errors="coerce")
    if release_dt.isna().any():
        raise ValueError("release_date có giá trị bị thiếu hoặc sai định dạng.")
    df["release_year"] = release_dt.dt.year.astype(int)
    df["release_month"] = release_dt.dt.month.astype(int)

    # 3. Temporal Split
    train_mask = df["release_year"] < split_year
    dev_df = df.loc[train_mask].copy().reset_index(drop=True)
    holdout_df = df.loc[~train_mask].copy().reset_index(drop=True)

    # 4. Tính ngưỡng P75 duy nhất trên development set
    threshold = float(dev_df["popularity_numeric"].quantile(quantile_cutoff))
    dev_df["high_popularity"] = (dev_df["popularity_numeric"] >= threshold).astype(int)
    holdout_df["high_popularity"] = (holdout_df["popularity_numeric"] >= threshold).astype(int)

    # 5. Khám phá từ điển genres từ tập Development (tránh data leakage)
    all_dev_genres = set()
    for row in dev_df["genres"]:
        for g in parse_genre_labels(row):
            all_dev_genres.add(g)
    known_genres = sorted(list(all_dev_genres))

    # 6. Tạo ma trận multi-hot genres cho dev và holdout
    def encode_genres(frame: pd.DataFrame) -> pd.DataFrame:
        genre_data = []
        for val in frame["genres"]:
            g_list = set(parse_genre_labels(val))
            genre_data.append({f"genre_{g}": int(g in g_list) for g in known_genres})
        return pd.DataFrame(genre_data, index=frame.index)

    dev_genres_df = encode_genres(dev_df)
    holdout_genres_df = encode_genres(holdout_df)

    dev_full = pd.concat([dev_df, dev_genres_df], axis=1)
    holdout_full = pd.concat([holdout_df, holdout_genres_df], axis=1)

    genre_columns = [f"genre_{g}" for g in known_genres]

    return {
        "dev_df": dev_full,
        "holdout_df": holdout_full,
        "threshold": threshold,
        "genre_columns": genre_columns,
        "known_genres": known_genres,
    }


def build_preprocessor(genre_columns: List[str], include_budget: bool = True, include_year: bool = True) -> ColumnTransformer:
    """Xây dựng ColumnTransformer tiền xử lý chuẩn hóa và mã hóa đặc trưng."""
    numeric_features = ["runtime"]
    if include_budget:
        numeric_features.append("budget")
    if include_year:
        numeric_features.append("release_year")
    numeric_features.append("release_month")

    numeric_transformer = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median", add_indicator=True)),
            ("scaler", StandardScaler()),
        ]
    )

    categorical_features = ["original_language"]
    categorical_transformer = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="constant", fill_value="missing")),
            ("onehot", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
        ]
    )

    transformers = [
        ("num", numeric_transformer, numeric_features),
        ("cat", categorical_transformer, categorical_features),
        ("genres", "passthrough", genre_columns),
    ]

    return ColumnTransformer(transformers=transformers, remainder="drop")


def get_expanding_temporal_folds(
    df: pd.DataFrame,
    fold_windows: List[Tuple[int, int, int]] | None = None,
) -> List[Tuple[np.ndarray, np.ndarray]]:
    """Tạo các index splits cho expanding-window cross-validation theo năm phát hành."""
    if fold_windows is None:
        fold_windows = [
            (2011, 2012, 2013),
            (2013, 2014, 2015),
            (2015, 2016, 2017),
        ]
    folds = []
    for train_end, val_start, val_end in fold_windows:
        train_idx = df.index[df["release_year"] <= train_end].to_numpy()
        val_idx = df.index[df["release_year"].between(val_start, val_end)].to_numpy()
        folds.append((train_idx, val_idx))
    return folds


def run_temporal_cv(
    models: Dict[str, Any],
    dev_df: pd.DataFrame,
    genre_columns: List[str],
    folds: List[Tuple[np.ndarray, np.ndarray]],
) -> Tuple[pd.DataFrame, Dict[str, np.ndarray]]:
    """Chạy expanding-window temporal cross-validation trên tập Development cho nhiều mô hình."""
    y = dev_df["high_popularity"].to_numpy()
    results = []
    oof_predictions = {name: np.full(len(dev_df), np.nan) for name in models}

    for name, model_spec in models.items():
        fold_aps = []
        fold_rocs = []
        fold_f1s = []
        fold_accs = []
        fold_briers = []

        is_year_only = name == "Year-Only Logistic"

        for fold_idx, (train_idx, val_idx) in enumerate(folds):
            train_sub = dev_df.iloc[train_idx]
            val_sub = dev_df.iloc[val_idx]
            y_train = y[train_idx]
            y_val = y[val_idx]

            if is_year_only:
                pipe = Pipeline([
                    ("scaler", StandardScaler()),
                    ("clf", LogisticRegression(max_iter=1000, random_state=42))
                ])
                pipe.fit(train_sub[["release_year"]], y_train)
                val_probs = pipe.predict_proba(val_sub[["release_year"]])[:, 1]
            elif name == "Dummy Prior":
                clf = DummyClassifier(strategy="prior")
                clf.fit(train_sub, y_train)
                val_probs = clf.predict_proba(val_sub)[:, 1]
            else:
                preprocessor = build_preprocessor(genre_columns)
                pipe = Pipeline([
                    ("pre", preprocessor),
                    ("clf", model_spec),
                ])
                pipe.fit(train_sub, y_train)
                val_probs = pipe.predict_proba(val_sub)[:, 1]

            oof_predictions[name][val_idx] = val_probs

            val_preds = (val_probs >= 0.5).astype(int)
            ap = average_precision_score(y_val, val_probs)
            roc = roc_auc_score(y_val, val_probs) if len(np.unique(y_val)) > 1 else np.nan
            f1 = f1_score(y_val, val_preds, zero_division=0)
            acc = accuracy_score(y_val, val_preds)
            brier = brier_score_loss(y_val, val_probs)

            fold_aps.append(ap)
            fold_rocs.append(roc)
            fold_f1s.append(f1)
            fold_accs.append(acc)
            fold_briers.append(brier)

        results.append({
            "Mô hình": name,
            "Mean PR-AUC (AP)": np.mean(fold_aps),
            "Mean ROC-AUC": np.mean(fold_rocs),
            "Mean F1 (cutoff=0.5)": np.mean(fold_f1s),
            "Mean Accuracy": np.mean(fold_accs),
            "Mean Brier Score": np.mean(fold_briers),
        })

    summary_df = pd.DataFrame(results).sort_values(by="Mean PR-AUC (AP)", ascending=False).reset_index(drop=True)
    return summary_df, oof_predictions


def find_optimal_threshold(y_true: np.ndarray, y_probs: np.ndarray) -> Tuple[float, float]:
    """Tìm ngưỡng xác suất tối ưu hóa F1-score trên tập xác thực."""
    valid_mask = ~np.isnan(y_probs)
    y_t = y_true[valid_mask]
    y_p = y_probs[valid_mask]

    precisions, recalls, thresholds = precision_recall_curve(y_t, y_p)
    f1_scores = np.divide(
        2 * (precisions * recalls),
        (precisions + recalls),
        out=np.zeros_like(precisions),
        where=(precisions + recalls) > 0,
    )
    best_idx = np.argmax(f1_scores)
    best_threshold = float(thresholds[best_idx]) if best_idx < len(thresholds) else 0.5
    best_f1 = float(f1_scores[best_idx])
    return best_threshold, best_f1


def evaluate_final_holdout(
    model: Any,
    dev_df: pd.DataFrame,
    holdout_df: pd.DataFrame,
    genre_columns: List[str],
    optimal_threshold: float,
    model_name: str = "Random Forest",
) -> Dict[str, Any]:
    """Huấn luyện lại trên toàn bộ Development set và đánh giá đúng 1 lần trên Holdout (2018–2023)."""
    y_train = dev_df["high_popularity"].to_numpy()
    y_test = holdout_df["high_popularity"].to_numpy()

    preprocessor = build_preprocessor(genre_columns)
    pipeline = Pipeline([
        ("pre", preprocessor),
        ("clf", model),
    ])
    pipeline.fit(dev_df, y_train)

    test_probs = pipeline.predict_proba(holdout_df)[:, 1]
    test_preds_default = (test_probs >= 0.5).astype(int)
    test_preds_opt = (test_probs >= optimal_threshold).astype(int)

    pr_auc = average_precision_score(y_test, test_probs)
    roc_auc = roc_auc_score(y_test, test_probs)
    f1_default = f1_score(y_test, test_preds_default, zero_division=0)
    f1_opt = f1_score(y_test, test_preds_opt, zero_division=0)
    acc_default = accuracy_score(y_test, test_preds_default)
    acc_opt = accuracy_score(y_test, test_preds_opt)
    brier = brier_score_loss(y_test, test_probs)
    cm_opt = confusion_matrix(y_test, test_preds_opt)

    precision_curve, recall_curve, _ = precision_recall_curve(y_test, test_probs)
    fpr_curve, tpr_curve, _ = roc_curve(y_test, test_probs)

    return {
        "model_name": model_name,
        "pipeline": pipeline,
        "test_probs": test_probs,
        "test_preds_opt": test_preds_opt,
        "pr_auc": pr_auc,
        "roc_auc": roc_auc,
        "f1_default": f1_default,
        "f1_opt": f1_opt,
        "acc_default": acc_default,
        "acc_opt": acc_opt,
        "brier_score": brier,
        "confusion_matrix": cm_opt,
        "precision_curve": precision_curve,
        "recall_curve": recall_curve,
        "fpr_curve": fpr_curve,
        "tpr_curve": tpr_curve,
        "test_prevalence": float(np.mean(y_test)),
        "n_test": len(y_test),
    }


def run_ablation_study(
    dev_df: pd.DataFrame,
    holdout_df: pd.DataFrame,
    genre_columns: List[str],
    optimal_threshold: float,
) -> pd.DataFrame:
    """Thực hiện ablation study: so sánh hiệu năng khi bỏ budget, bỏ release_year, hoặc chỉ dùng metadata."""
    scenarios = [
        ("Mô hình đầy đủ (Full Features)", True, True),
        ("Không dùng Budget (No Budget)", False, True),
        ("Không dùng Release Year (No Year)", True, False),
        ("Metadata tối giản (No Budget & No Year)", False, False),
    ]

    y_train = dev_df["high_popularity"].to_numpy()
    y_test = holdout_df["high_popularity"].to_numpy()

    ablation_records = []
    for name, inc_budget, inc_year in scenarios:
        prep = build_preprocessor(genre_columns, include_budget=inc_budget, include_year=inc_year)
        pipe = Pipeline([
            ("pre", prep),
            ("clf", RandomForestClassifier(n_estimators=100, max_depth=8, random_state=42, n_jobs=-1)),
        ])
        pipe.fit(dev_df, y_train)
        probs = pipe.predict_proba(holdout_df)[:, 1]
        preds = (probs >= optimal_threshold).astype(int)

        ap = average_precision_score(y_test, probs)
        roc = roc_auc_score(y_test, probs)
        f1 = f1_score(y_test, preds, zero_division=0)
        acc = accuracy_score(y_test, preds)

        ablation_records.append({
            "Kịch bản (Scenario)": name,
            "PR-AUC (AP)": ap,
            "ROC-AUC": roc,
            "F1-Score": f1,
            "Accuracy": acc,
        })

    return pd.DataFrame(ablation_records)
