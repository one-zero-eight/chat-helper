import functools
from pathlib import Path

import joblib
from sklearn.pipeline import Pipeline

SPAM_THRESHOLD = 0.95
_MODEL_PATH = Path(__file__).with_name("spam_model.joblib")


@functools.cache
def _model() -> Pipeline:
    return joblib.load(_MODEL_PATH)


def spam_probability(text: str) -> float:
    return float(_model().predict_proba([text])[0, 1])


def is_spam(text: str) -> bool:
    return spam_probability(text) >= SPAM_THRESHOLD
