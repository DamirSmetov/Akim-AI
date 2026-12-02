# SPDX-License-Identifier: Apache-2.0
"""ML layer: trains a text classifier on labelled Silver reports and produces the Gold layer.

Interface contract used by the rest of the team:
    train_classifier(silver)    -> (model, cv_accuracy)
    to_gold(silver, model)      -> DataFrame (+ ``category`` and ``confidence`` columns)
    predict_one(model, text)    -> (category, confidence)
    LOW_CONFIDENCE              -> below this value a human operator must review the report
"""
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import Pipeline, make_pipeline

LOW_CONFIDENCE = 0.5  # Do-No-Harm rule: uncertain predictions go to a human


def build_model() -> Pipeline:
    # Character n-grams cope well with Russian/Kazakh word forms and typos.
    return make_pipeline(
        TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), sublinear_tf=True),
        LogisticRegression(max_iter=1000),
    )


def train_classifier(silver: pd.DataFrame):
    """Train on the labelled subset; return the fitted model and cross-validated accuracy."""
    labelled = silver.dropna(subset=["label"])
    if labelled["label"].nunique() < 2:
        raise ValueError("Need at least two labelled categories to train the classifier")
    model = build_model()
    folds = min(3, int(labelled["label"].value_counts().min()))
    accuracy = float(cross_val_score(model, labelled["text"], labelled["label"], cv=folds).mean()) \
        if folds >= 2 else float("nan")
    model.fit(labelled["text"], labelled["label"])
    return model, accuracy


def to_gold(silver: pd.DataFrame, model) -> pd.DataFrame:
    """Classify every report and attach the model's confidence."""
    gold = silver.copy()
    proba = model.predict_proba(gold["text"])
    gold["category"] = model.classes_[proba.argmax(axis=1)]
    gold["confidence"] = proba.max(axis=1).round(2)
    return gold


def predict_one(model, text: str):
    proba = model.predict_proba([text])[0]
    return str(model.classes_[proba.argmax()]), float(proba.max())
