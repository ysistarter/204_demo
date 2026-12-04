"""FastAPI surface for the book review service."""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from book_reviews.helpers import current_time
from book_reviews.model import load_model, predict_sentiment
from book_reviews.validation import InvalidReviewError, validate_review

app = FastAPI(title="Book Reviews")
_bundle = load_model()


class Review(BaseModel):
    text: str
    rating: int


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/current-time")
def read_current_time():
    return {"current_time": current_time().isoformat()}


@app.post("/predict")
def predict(review: Review):
    try:
        validate_review(review.model_dump())
    except InvalidReviewError as exc:
        raise HTTPException(status_code=422, detail=str(exc))
    return predict_sentiment(_bundle, review.text)
