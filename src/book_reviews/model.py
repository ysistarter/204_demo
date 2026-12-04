"""Train, save, load and run the review sentiment model."""

from pathlib import Path

import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

MODEL_PATH = Path(__file__).resolve().parents[2] / "models" / "sentiment.joblib"

TRAINING_TEXTS = [
    "great book fast delivery",
    "terrible writing broken spine",
    "awesome story love it",
    "worst experience bad printing",
    "beautiful prose highly recommend",
    "boring plot wasted my money",
]
TRAINING_LABELS = [1, 0, 1, 0, 1, 0]  # 1 = positive, 0 = negative


def train_and_save_model() -> None:
    vectorizer = TfidfVectorizer()
    features = vectorizer.fit_transform(TRAINING_TEXTS)
    classifier = LogisticRegression().fit(features, TRAINING_LABELS)
    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump({"vectorizer": vectorizer, "model": classifier}, MODEL_PATH)


def load_model() -> dict:
    return joblib.load(MODEL_PATH)


def predict_sentiment(bundle: dict, text: str) -> dict:
    features = bundle["vectorizer"].transform([text])
    confidence = float(bundle["model"].predict_proba(features)[0][1])
    sentiment = "positive" if confidence >= 0.5 else "negative"
    return {"sentiment": sentiment, "confidence": confidence}
