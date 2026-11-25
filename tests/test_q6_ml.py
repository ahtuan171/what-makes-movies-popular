import unittest

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression

from src.q6_ml import (
    FEATURES_WITH_BUDGET,
    model_pipeline,
    parse_genres,
    validation_f1_threshold,
)


class Q6PipelineTests(unittest.TestCase):
    def test_genres(self):
        self.assertEqual(parse_genres('[" Action ", "unknown", "Action"]'), ["Action"])
        self.assertEqual(parse_genres("[]"), ["(Thiếu thể loại)"])
        with self.assertRaises(ValueError):
            parse_genres('["Action", 42]')

    def test_fold_vocabulary_and_missing_budget(self):
        train = pd.DataFrame({
            "release_year": [2010, 2011], "release_month": [1, 2],
            "genres": ['["Action"]', None], "original_language": ["English", "English"],
            "runtime": [90, 110], "budget": [np.nan, 1e6],
        })
        future = train.assign(genres='["Future"]', release_month=3, budget=np.nan)
        pipeline = model_pipeline(FEATURES_WITH_BUDGET, LogisticRegression()).fit(train, [0, 1])
        prep = pipeline.named_steps["prep"]
        vocabulary = prep.named_transformers_["genres"].named_steps["multi_hot"].vocabulary_
        self.assertNotIn("Future", vocabulary)
        self.assertEqual(pipeline.predict_proba(future).shape, (2, 2))

    def test_threshold_excludes_rows_outside_validation(self):
        dev = pd.DataFrame({"release_year": [2000, 2001, 2012, 2013, 2017]})
        y = pd.Series([0, 1, 0, 1, 0])
        features = ["release_year"]
        pipeline = model_pipeline(features, LogisticRegression())
        folds = [(np.array([0, 1]), np.array([2, 3]))]
        cutoff, thresholds, precision, recall, f1 = validation_f1_threshold(
            pipeline, features, dev, y, folds
        )
        changed_y = y.copy()
        changed_y.iloc[-1] = 1
        changed = validation_f1_threshold(pipeline, features, dev, changed_y, folds)
        self.assertEqual(cutoff, changed[0])
        self.assertEqual(len(thresholds), len(precision))
        self.assertEqual(len(thresholds), len(recall))
        self.assertEqual(cutoff, thresholds[f1 == f1.max()][-1])
